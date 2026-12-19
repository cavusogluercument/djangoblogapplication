from django.test import TestCase

# Create your tests here.


from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Blog, CategoryTable


class BlogDiscoveryTests(APITestCase):
    def setUp(self):
        self.author = User.objects.create_user(username='author', password='test-password-123')
        self.other = User.objects.create_user(username='reader', password='test-password-123')
        self.category = CategoryTable.objects.create(name='Engineering')
        self.public = Blog.objects.create(user=self.author, title='Public robotics', status='p', category=self.category)
        self.draft = Blog.objects.create(user=self.author, title='Private draft', status='d')

    def test_anonymous_list_hides_draft(self):
        response = self.client.get('/blog/blogListCV/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Public robotics')
        self.assertNotContains(response, 'Private draft')

    def test_draft_detail_is_private(self):
        url = f'/blog/posts/{self.draft.pk}/'
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_authenticate(self.author)
        self.assertEqual(self.client.get(url).status_code, 200)

    def test_search_and_category(self):
        response = self.client.get('/blog/blogListCV/', {'search': 'robotics', 'category': 'Engineering'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Public robotics')
        self.assertNotContains(response, 'Private draft')

    def test_other_user_cannot_delete_post(self):
        self.client.force_authenticate(self.other)
        response = self.client.delete(f'/blog/blogDeleteCV/{self.public.pk}/')
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Blog.objects.filter(pk=self.public.pk).exists())

    def test_like_is_idempotent(self):
        self.client.force_authenticate(self.other)
        url = f'/blog/posts/{self.public.pk}/like/'
        for _ in range(2):
            response = self.client.put(url, {'liked': True}, format='json')
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data['count'], 1)
        response = self.client.put(url, {'liked': False}, format='json')
        self.assertEqual(response.data['count'], 0)

    def test_cannot_like_draft(self):
        self.client.force_authenticate(self.other)
        response = self.client.put(f'/blog/posts/{self.draft.pk}/like/', {'liked': True}, format='json')
        self.assertEqual(response.status_code, 404)
