
from django.urls import path
from .views import blog_post_list

urlpatterns = [
    path('', blog_post_list, name='blog_post_list'),  # This will be the root URL for the blog
]