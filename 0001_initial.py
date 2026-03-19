from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='ParseTask',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255, verbose_name='Название задачи')),
                ('source_type', models.CharField(choices=[('hn', 'Hacker News')], default='hn', max_length=50, verbose_name='Тип источника')),
                ('source_url', models.URLField(verbose_name='URL источника')),
                ('pages_to_parse', models.PositiveIntegerField(default=1, verbose_name='Глубина обхода (страниц)')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активна')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Создана')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Обновлена')),
                ('last_run_at', models.DateTimeField(blank=True, null=True, verbose_name='Последний запуск')),
            ],
            options={
                'verbose_name': 'Задача парсинга',
                'verbose_name_plural': 'Задачи парсинга',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Article',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=500, verbose_name='Заголовок')),
                ('link', models.URLField(unique=True, verbose_name='Ссылка')),
                ('source', models.CharField(default='Hacker News', max_length=100, verbose_name='Источник')),
                ('page', models.PositiveIntegerField(default=1, verbose_name='Страница')),
                ('parsed_at', models.DateTimeField(default=django.utils.timezone.now, verbose_name='Дата парсинга')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Создано')),
                ('parse_task', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='articles', to='parser_app.parsetask', verbose_name='Задача парсинга')),
            ],
            options={
                'verbose_name': 'Статья',
                'verbose_name_plural': 'Статьи',
                'ordering': ['-parsed_at'],
            },
        ),
        migrations.AddIndex(
            model_name='article',
            index=models.Index(fields=['parsed_at'], name='parser_app__parsed__1559fc_idx'),
        ),
        migrations.AddIndex(
            model_name='article',
            index=models.Index(fields=['page'], name='parser_app__page__0fdb97_idx'),
        ),
        migrations.AddIndex(
            model_name='article',
            index=models.Index(fields=['source'], name='parser_app__source__100921_idx'),
        ),
    ]
