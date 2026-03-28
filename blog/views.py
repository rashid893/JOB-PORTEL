from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from core.models import BlogPost, BlogCategory


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True).select_related('author', 'category')
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    paginator = Paginator(posts, 9)
    page = paginator.get_page(request.GET.get('page'))
    categories = BlogCategory.objects.all()
    return render(request, 'blog/blog_list.html', {'posts': page, 'categories': categories})


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    post.views += 1
    post.save(update_fields=['views'])
    related = BlogPost.objects.filter(is_published=True, category=post.category).exclude(pk=post.pk)[:3]
    return render(request, 'blog/blog_detail.html', {'post': post, 'related': related})
