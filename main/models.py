from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    """Категории для игр и новостей (Racing, Shooters, Strategy, Online и т.д.)"""
    name = models.CharField(max_length=100, verbose_name="Название категории")
    slug = models.SlugField(unique=True, verbose_name="URL-метка")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Platform(models.Model):
    """Игровые платформы (PC, PlayStation, Xbox, Nintendo и т.д.)"""
    name = models.CharField(max_length=100, verbose_name="Название платформы")
    slug = models.SlugField(unique=True, verbose_name="URL-метка")

    class Meta:
        verbose_name = "Платформа"
        verbose_name_plural = "Платформы"

    def __str__(self):
        return self.name


class Game(models.Model):
    """Модель игры (для страниц /games1/ и /game1/)"""
    title = models.CharField(max_length=200, verbose_name="Название игры")
    slug = models.SlugField(unique=True, verbose_name="URL-метка")
    image = models.ImageField(upload_to='games/', verbose_name="Обложка")
    release_date = models.DateField(verbose_name="Дата выхода")
    
    # Текстовые блоки со страницы отдельной игры (game-single.html)
    gameplay = models.TextField(verbose_name="Описание геймплея")
    conclusion = models.TextField(verbose_name="Заключение")
    
    # Связи
    categories = models.ManyToManyField(Category, related_name='games', verbose_name="Жанры / Категории")
    platforms = models.ManyToManyField(Platform, related_name='games', verbose_name="Платформы")
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Автор статьи")
    
    # Оценки (блок RATINGS: Price, Graphics, Levels, Gameplay, Difficulty)
    price_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Оценка: Цена")
    graphics_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Оценка: Графика")
    levels_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Оценка: Уровни")
    gameplay_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Оценка: Геймплей")
    difficulty_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Оценка: Сложность")
    
    # Цитата (блок TESTIMONIALS)
    testimonial_text = models.TextField(blank=True, verbose_name="Текст отзыва/цитаты")
    testimonial_author = models.CharField(max_length=100, blank=True, verbose_name="Автор цитаты")

    # Флаги для вывода в особых блоках на главной
    is_featured = models.BooleanField(default=False, verbose_name="Рекомендуемая игра (внизу главной)")
    promo_price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, verbose_name="Спеццена (Super Offer)")

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"

    @property
    def overall_rating(self):
        """Автоматический подсчет среднего рейтинга (например, 4.5 / 5)"""
        ratings = [
            self.price_rating,
            self.graphics_rating,
            self.levels_rating,
            self.gameplay_rating,
            self.difficulty_rating
        ]
        return round(sum(ratings) / len(ratings), 1)

    def __str__(self):
        return self.title


class Post(models.Model):
    """Модель новостей и статей блога (для страниц /blog1/ и /index1/)"""
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    slug = models.SlugField(unique=True, verbose_name="URL-метка")
    image = models.ImageField(upload_to='blog/', verbose_name="Изображение")
    content = models.TextField(verbose_name="Текст статьи")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")
    
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', verbose_name="Категория")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    is_trending = models.BooleanField(default=False, verbose_name="В тренде (Trending)")

    class Meta:
        verbose_name = "Статья / Новость"
        verbose_name_plural = "Статьи и новости"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Comment(models.Model):
    """Комментарии к статьям (блок LATEST COMMENTS)"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Статья")
    author_name = models.CharField(max_length=100, verbose_name="Имя автора")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Аватар")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.author_name} -> {self.post.title}"


class NewsletterSubscriber(models.Model):
    """Подписчики на рассылку (форма SUBSCRIBE TO OUR NEWSLETTER в подвале)"""
    email = models.EmailField(unique=True, verbose_name="Email")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата подписки")

    class Meta:
        verbose_name = "Подписчик"
        verbose_name_plural = "Подписчики"

    def __str__(self):
        return self.email
