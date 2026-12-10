from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Platform, Game, Post, Comment, NewsletterSubscriber


def index(request):
    """Главная страница"""
    posts = Post.objects.all()[:3]  # 3 последние новости под слайдером
    latest_news = Post.objects.all()[:3]  # Блок LATEST NEWS
    trending_posts = Post.objects.filter(is_trending=True)[:4]  # Блок TRENDING
    featured_game = Game.objects.filter(is_featured=True).first()  # Игра внизу главной
    promo_game = Game.objects.filter(promo_price__isnull=False).first()  # Блок SUPER OFFER

    context = {
        'posts': posts,
        'latest_news': latest_news,
        'trending_posts': trending_posts,
        'featured_game': featured_game,
        'promo_game': promo_game,
    }
    return render(request, 'index.html', context)


def games(request):
    """Каталог всех игр"""
    all_games = Game.objects.all()
    categories = Category.objects.all()
    platforms = Platform.objects.all()

    context = {
        'games': all_games,
        'categories': categories,
        'platforms': platforms,
    }
    return render(request, 'games.html', context)


def game(request, slug):
    """Страница одной конкретной игры"""
    current_game = get_object_or_404(Game, slug=slug)
    return render(request, 'game-single.html', {'game': current_game})


def review(request):
    """Страница обзоров (игры с оценками)"""
    reviewed_games = Game.objects.all().order_by('-release_date')
    return render(request, 'review.html', {'games': reviewed_games})


def blog(request):
    """Страница блога / новостей"""
    posts = Post.objects.all()
    trending_posts = Post.objects.filter(is_trending=True)[:4]
    categories = Category.objects.all()
    latest_comments = Comment.objects.all()[:4]
    promo_game = Game.objects.filter(promo_price__isnull=False).first()

    context = {
        'posts': posts,
        'trending_posts': trending_posts,
        'categories': categories,
        'latest_comments': latest_comments,
        'promo_game': promo_game,
    }
    return render(request, 'blog.html', context)


def post_detail(request, slug):
    """Страница отдельной статьи (пока использует шаблон blog.html или создайте post-single.html)"""
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog.html', {'post': post})


def contact(request):
    """Страница контактов"""
    return render(request, 'contact.html')


def category_detail(request, slug):
    """Фильтрация игр и статей по выбранной категории"""
    category = get_object_or_404(Category, slug=slug)
    games_in_category = category.games.all()
    posts_in_category = category.posts.all()

    context = {
        'category': category,
        'games': games_in_category,
        'posts': posts_in_category,
    }
    return render(request, 'games.html', context)


def platform_detail(request, slug):
    """Фильтрация игр по выбранной платформе"""
    platform = get_object_or_404(Platform, slug=slug)
    games_on_platform = platform.games.all()

    context = {
        'platform': platform,
        'games': games_on_platform,
    }
    return render(request, 'games.html', context)


def subscribe(request):
    """Обработка формы подписки на рассылку"""
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            NewsletterSubscriber.objects.get_or_create(email=email)
    return redirect(request.META.get('HTTP_REFERER', 'main:index'))
