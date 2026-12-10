"""Модели публикаций, категорий и местоположений."""
from django.conf import settings
from django.db import models


class PublishedModel(models.Model):
    """Общие признаки публикации и время создания записи."""

    is_published = models.BooleanField(
        'Опубликовано', default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.',
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        """Базовая модель не создаёт собственную таблицу."""

        abstract = True


class Category(PublishedModel):
    """Тематическая категория публикаций."""

    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    slug = models.SlugField(
        'Идентификатор', unique=True,
        help_text=('Идентификатор страницы для URL; разрешены символы '
                   'латиницы, цифры, дефис и подчёркивание.'),
    )

    class Meta:
        """Названия категории в административном интерфейсе."""

        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        """Вернуть название категории."""
        return self.title


class Location(PublishedModel):
    """Место, связанное с публикацией."""

    name = models.CharField('Название места', max_length=256)

    class Meta:
        """Названия местоположения в административном интерфейсе."""

        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        """Вернуть название места."""
        return self.name


class Post(PublishedModel):
    """Публикация пользователя."""

    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        help_text=('Если установить дату и время в будущем — '
                   'можно делать отложенные публикации.'),
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        verbose_name='Автор публикации', related_name='posts',
    )
    location = models.ForeignKey(
        Location, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Местоположение', related_name='posts',
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True,
        verbose_name='Категория', related_name='posts',
    )

    class Meta:
        """Названия и порядок публикаций."""

        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        ordering = ('-pub_date',)

    def __str__(self):
        """Вернуть заголовок публикации."""
        return self.title
