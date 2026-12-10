"""Представления публикаций и категорий."""
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


def published_posts():
    """Выбрать доступные к текущему времени публикации."""
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    ).select_related('author', 'category', 'location')


def index(request):
    """Показать пять последних доступных публикаций."""
    return render(request, 'blog/index.html', {
        'post_list': published_posts()[:5],
    })


def post_detail(request, post_id):
    """Показать доступную публикацию по её первичному ключу."""
    post = get_object_or_404(published_posts(), pk=post_id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Показать публикации доступной категории."""
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': published_posts().filter(category=category),
    })
