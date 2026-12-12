#modeltranslation , i18n

from modeltranslation.translator import register , TranslationOptions
from .models import *


@register(Category)
class CategoryTranslationOption(TranslationOptions):
    fields = ['name','slug']

@register(Platform)
class PlatformTranslationOption(TranslationOptions):
    fields = ['name', 'slug']

@register(Game)
class GameTranslationOption(TranslationOptions):
    fields = ['title', 'slug', 'gameplay', 'conclusion', 'categories', 'platforms', 'author', 'testimonial_text', '  testimonial_author' ]

@register(Post)
class PostTranslationOption(TranslationOptions):
    fields = ['title', 'slug', 'content', 'author', 'is_trending', 'verbose_name', 'verbose_name_plural', 'ordering']

@register(Comment)
class CommentTranslationOption(TranslationOptions):
    fields = ['post', 'author_name', 'text', 'verbose_name', 'verbose_name_plural']