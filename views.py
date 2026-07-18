from django.shortcuts import render
from .models import BlogPost

def blog_post_list(request):
    # Retrieve all blog posts, you can use only() to limit fields if needed
    blog_posts = BlogPost.objects.all()  # or BlogPost.objects.only('id', 'title', 'published_at') for optimization

    return render(request, 'blog/blog_post_list.html', {'blog_posts': blog_posts})
