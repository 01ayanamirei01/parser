from django.contrib import admin, messages

from parser_app.models import Article, ParseTask
from parser_app.services.parser import ParserFactory


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'page', 'parsed_at', 'parse_task')
    list_filter = ('source', 'page', 'parsed_at')
    search_fields = ('title', 'link')
    autocomplete_fields = ('parse_task',)


@admin.action(description='Запустить парсинг для выбранных задач')
def run_selected_tasks(modeladmin, request, queryset):
    total_saved = 0
    for task in queryset.filter(is_active=True):
        try:
            parser = ParserFactory.create(task)
            total_saved += parser.parse()
        except Exception as exc:
            messages.error(request, f'Ошибка при выполнении задачи "{task}": {exc}')

    messages.success(request, f'Парсинг завершён. Сохранено новых объектов: {total_saved}')


@admin.register(ParseTask)
class ParseTaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'source_type', 'source_url', 'pages_to_parse', 'is_active', 'last_run_at')
    list_filter = ('source_type', 'is_active', 'last_run_at')
    search_fields = ('name', 'source_url')
    actions = [run_selected_tasks]
