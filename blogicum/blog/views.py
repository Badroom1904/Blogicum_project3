from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Post, Category


def index(request):
    """Главная страница - 5 последних опубликованных постов"""
    posts = Post.objects.select_related('category').filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )[:5]

    return render(
        request,
        'blog/index.html',
        {'posts': posts}
    )


def post_detail(request, post_id):
    """Страница отдельной публикации"""
    post = get_object_or_404(
        Post.objects.select_related('category'),
        pk=post_id,
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )

    return render(
        request,
        'blog/detail.html',
        {'post': post}
    )


def category_posts(request, category_slug):
    # Проверяем, что категория опубликована
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )

    # Получаем опубликованные посты этой категории
    posts = Post.objects.filter(
        category=category,
        pub_date__lte=timezone.now(),
        is_published=True
    )

    return render(
        request,
        'blog/category.html',
        {
            'category': category,
            'posts': posts
        }
    )
