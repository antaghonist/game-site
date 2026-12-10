
from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    # Главные страницы
    path('', views.index, name='index'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('games/', views.games, name='games'),
    path('review/', views.review, name='review'),

    # Страница отдельной игры
    path('games/<slug:slug>/', views.game, name='game_detail'),

    # Страница отдельной новости
    path('blog/<slug:slug>/', views.post_detail, name='post_detail'),

    # Категории и платформы
    path('category/<slug:slug>/', views.category_detail, name='category'),
    path('platform/<slug:slug>/', views.platform_detail, name='platform'),

    # Подписка
    path('subscribe/', views.subscribe, name='subscribe'),
]
