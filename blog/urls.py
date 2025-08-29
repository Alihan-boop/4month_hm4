from django.urls import path
from .views import contact_view, PostListView, PostCreateView, PostUpdateView
urlpatterns = [
    path('contact/', contact_view, name='contact'),
    path('', PostListView.as_view(), name='post_list'),
    path('posts/new/', PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/edit/', PostUpdateView.as_view(), name='post_edit'),
]
