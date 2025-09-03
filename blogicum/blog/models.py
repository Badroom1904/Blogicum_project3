from django.db import models
# Импортируем встроенную модель пользователя
from django.contrib.auth import get_user_model


class Category(models.Model):
    """
    Модель для представления тематической категории публикаций.

    """
    title = models.CharField(max_length=256, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    slug = models.SlugField(unique=True, verbose_name='Идентификатор',
                            help_text='Идентификатор страницы для URL; ' \
                            'разрешены символы латиницы, цифры, дефис' \
                            ' и подчёркивание.')
    is_published = models.BooleanField(default=True,
                                       verbose_name='Опубликовано',
                                       help_text='Снимите галочку, ' \
                                       'чтобы скрыть публикацию.')
    created_at = models.DateTimeField(auto_now_add=True,
                                      verbose_name='Добавлено')

    class Meta:
        """Метаданные модели Category."""
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'


class Location(models.Model):
    """
    Модель для представления географического местоположения публикации.

    Attributes:
        name (CharField): Название места или локации.
        is_published (BooleanField): Флаг публикации местоположения.
        created_at (DateTimeField): Дата и время создания местоположения.
    """
    name = models.CharField(max_length=256, verbose_name='Место')
    is_published = models.BooleanField(default=True,
                                       verbose_name='Опубликовано')
    created_at = models.DateTimeField(auto_now_add=True,
                                      verbose_name='Добавлено')

    class Meta:
        """Метаданные модели Location."""
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'


User = get_user_model()


class Post(models.Model):
    """
    Модель для представления публикации (поста) в блоге.

    Attributes:
        title (CharField): Заголовок публикации.
        text (TextField): Основной текст публикации.
        pub_date (DateTimeField): Дата и время публикации.
        author (ForeignKey): Ссылка на автора публикации.
        category (ForeignKey): Ссылка на категорию публикации.
        location (ForeignKey): Ссылка на местоположение публикации.
        is_published (BooleanField): Флаг публикации поста.
        created_at (DateTimeField): Дата и время создания поста.
    """
    title = models.CharField(max_length=256, verbose_name='Заголовок')
    text = models.TextField(verbose_name='Текст')
    pub_date = models.DateTimeField(verbose_name='Добавлено',
                                    help_text='Если установить дату и время ' \
                                    'в будущем' \
                                    ' — можно делать отложенные публикации.')
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Категория'
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Местоположение'
    )
    is_published = models.BooleanField(default=True,
                                       verbose_name='Опубликовано')
    created_at = models.DateTimeField(auto_now_add=True,
                                      verbose_name='Добавлено')

    class Meta:
        """Метаданные модели Post."""
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
