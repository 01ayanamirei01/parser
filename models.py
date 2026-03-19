from django.db import models
from django.utils import timezone


class ParseTask(models.Model):
    SOURCE_CHOICES = [
        ('hn', 'Hacker News'),
    ]

    name = models.CharField(max_length=255, verbose_name='Название задачи')
    source_type = models.CharField(
        max_length=50,
        choices=SOURCE_CHOICES,
        default='hn',
        verbose_name='Тип источника',
    )
    source_url = models.URLField(verbose_name='URL источника')
    pages_to_parse = models.PositiveIntegerField(default=1, verbose_name='Глубина обхода (страниц)')
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создана')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлена')
    last_run_at = models.DateTimeField(null=True, blank=True, verbose_name='Последний запуск')

    class Meta:
        verbose_name = 'Задача парсинга'
        verbose_name_plural = 'Задачи парсинга'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.get_source_type_display()})'


class Article(models.Model):
    parse_task = models.ForeignKey(
        ParseTask,
        on_delete=models.CASCADE,
        related_name='articles',
        verbose_name='Задача парсинга',
    )
    title = models.CharField(max_length=500, verbose_name='Заголовок')
    link = models.URLField(unique=True, verbose_name='Ссылка')
    source = models.CharField(max_length=100, default='Hacker News', verbose_name='Источник')
    page = models.PositiveIntegerField(default=1, verbose_name='Страница')
    parsed_at = models.DateTimeField(default=timezone.now, verbose_name='Дата парсинга')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-parsed_at']
        indexes = [
            models.Index(fields=['parsed_at']),
            models.Index(fields=['page']),
            models.Index(fields=['source']),
        ]

    def __str__(self):
        return self.title
