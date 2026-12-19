from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from rest_framework.generics import CreateAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveAPIView
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import CategoryTable, Comment, Blog
from .serializers import CategorySerializer, BlogSerializer, UserBlogSerializer, CommentSerializer
from .permissions import IsStaffOrReadOnly, IsOwnerOrReadOnly

# Create your views here.
# Category Table concrete view for GET
class CategoryListCV(ListAPIView):
    queryset = CategoryTable.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]

# Category Table concrete view for POST
class CategoryCreateCV(CreateAPIView):
    queryset = CategoryTable.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]

# Category Table concrete view for PUT/PATCH
class CategoryUpdateCV(UpdateAPIView):
    queryset = CategoryTable.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]

# Category Table concrete view for DELETE
class CategoryDeleteCV(DestroyAPIView):
    queryset = CategoryTable.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]

# Comment concrete view for GET
class CommentListCV(ListAPIView):
    queryset = Comment.objects.filter(blog__status='p').select_related('user', 'blog')
    serializer_class =  CommentSerializer
    permission_classes = [AllowAny]

# Comment concrete view for POST
class CommentCreateCV(CreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

# Comment concrete view for PUT
class CommentUpdateCV(UpdateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

# Comment concrete view for DELETE
class CommentDeleteCV(DestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

# Blog concrete view for GET
class BlogPageListCV(ListAPIView):
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'content', 'category__name', 'user__username']
    ordering_fields = ['published_date', 'title']

    def get_queryset(self):
        qs = Blog.objects.select_related('user', 'category').order_by('-published_date', '-pk')
        category = self.request.query_params.get('category')
        if category:
            qs = qs.filter(category__name__iexact=category)
        user = self.request.user
        if self.request.query_params.get('mine') == '1':
            return qs.filter(user=user) if user.is_authenticated else qs.none()
        if user.is_staff:
            return qs
        if user.is_authenticated:
            return qs.filter(Q(status='p') | Q(user=user))
        return qs.filter(status='p')

    serializer_class = UserBlogSerializer
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        serializer = super().get_serializer_class()

        if self.request.user.is_staff:
            return BlogSerializer
        return serializer 

# Blog concrete view for POST
class BlogPageCreateCV(CreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = UserBlogSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly] 

    def get_serializer_class(self):
        serializer = super().get_serializer_class()

        if self.request.user.is_staff:
            return BlogSerializer
        return serializer  

# Blog concrete view for PUT   
class BlogPageUpdateCV(UpdateAPIView):
    queryset = Blog.objects.all()
    serializer_class = UserBlogSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly] 

    def get_serializer_class(self):
        serializer = super().get_serializer_class()

        if self.request.user.is_staff:
            return BlogSerializer
        return serializer  

# Blog concrete view for DELETE  
class BlogPageDeleteCV(DestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = UserBlogSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly] 

    def get_serializer_class(self):
        serializer = super().get_serializer_class()

        if self.request.user.is_staff:
            return BlogSerializer
        return serializer  

class BlogDetailCV(RetrieveAPIView):
    serializer_class = UserBlogSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Blog.objects.select_related('user', 'category')
        user = self.request.user
        if user.is_staff:
            return qs
        if user.is_authenticated:
            return qs.filter(Q(status='p') | Q(user=user))
        return qs.filter(status='p')


from django.db import transaction
from rest_framework.views import APIView
from .models import Likes

class ArticleLikeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        article = get_object_or_404(Blog, pk=pk, status='p')
        return Response({'liked': article.likes.filter(user=request.user, likes=True).exists(), 'count': article.likes.filter(likes=True).values('user_id').distinct().count()})

    @transaction.atomic
    def put(self, request, pk):
        article = get_object_or_404(Blog.objects.select_for_update(), pk=pk, status='p')
        liked = request.data.get('liked')
        if not isinstance(liked, bool):
            return Response({'liked': 'A boolean is required.'}, status=400)
        article.likes.filter(user=request.user).delete()
        if liked:
            Likes.objects.create(blog=article, user=request.user, likes=True)
        return self.get(request, pk)
