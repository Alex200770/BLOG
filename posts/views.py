from django.shortcuts import render, get_object_or_404, redirect
from .models import Post


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'posts/post_list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})


def home(request):
    return redirect('post_list')


def latest_post(request):
    post = Post.objects.order_by('-publish_date').first()

    if post is None:
        return redirect('post_list')

    return redirect('post_detail', pk=post.pk)