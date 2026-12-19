from django.urls import path, include
from .views import CategoryListCV, CategoryCreateCV, CategoryUpdateCV, CategoryDeleteCV
from .views import CommentListCV, CommentCreateCV, CommentUpdateCV, CommentDeleteCV
from .views import BlogPageListCV, BlogPageCreateCV, BlogPageUpdateCV, BlogPageDeleteCV

from .views import BlogDetailCV, ArticleLikeView

urlpatterns = [
    path('posts/<int:pk>/like/', ArticleLikeView.as_view(), name='article-like'),
    path('posts/<int:pk>/', BlogDetailCV.as_view(), name='blog-detail'),
    # Category Table
    path('categoryListCV/', CategoryListCV.as_view()),
    path('categoryCreateCV/', CategoryCreateCV.as_view()),
    path('categoryUpdateCV/<int:pk>/', CategoryUpdateCV.as_view()),
    path('categoryDeleteCV/<int:pk>/', CategoryDeleteCV.as_view()),

    # Comment
    path('commentListCV/', CommentListCV.as_view()),
    path('commentCreateCV/', CommentCreateCV.as_view()),
    path('commentUpdateCV/<int:pk>/', CommentUpdateCV.as_view()),
    path('commentDeleteCV/<int:pk>/', CommentDeleteCV.as_view()),

    # Blog
    path('blogListCV/', BlogPageListCV.as_view()),
    path('blogCreateCV/', BlogPageCreateCV.as_view()),
    path('blogUpdateCV/<int:pk>/', BlogPageUpdateCV.as_view()),
    path('blogDeleteCV/<int:pk>/', BlogPageDeleteCV.as_view())
]