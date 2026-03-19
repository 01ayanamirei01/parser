from django.core.management.base import BaseCommand

from parser_app.models import ParseTask
from parser_app.services.parser import ParserFactory


class Command(BaseCommand):
    help = 'Запускает парсинг для всех активных задач'

    def handle(self, *args, **options):
        tasks = ParseTask.objects.filter(is_active=True)

        if not tasks.exists():
            self.stdout.write(self.style.WARNING('Нет активных задач для парсинга'))
            return

        total_saved = 0

        for task in tasks:
            self.stdout.write(f'Запуск задачи: {task}')
            try:
                parser = ParserFactory.create(task)
                saved = parser.parse()
                total_saved += saved
                self.stdout.write(self.style.SUCCESS(f'Сохранено новых записей: {saved}'))
            except Exception as exc:
                self.stdout.write(self.style.ERROR(f'Ошибка: {exc}'))

        self.stdout.write(self.style.SUCCESS(f'Готово. Всего сохранено новых записей: {total_saved}'))
