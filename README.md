# Django Parser Project

Учебный проект: веб-приложение для сбора и анализа данных с использованием Django и DRF.

## Выбранный источник
Парсинг новостей с Hacker News.

Сохраняются:
- заголовок
- ссылка
- дата парсинга
- источник
- номер страницы, с которой получена запись

## Возможности
- Django models для `ParseTask` и `Article`
- отдельный сервис-парсер на `requests + BeautifulSoup`
- запуск парсинга через management command:
  ```bash
  python manage.py runparser
  ```
- запуск парсинга выбранных задач через админку
- REST API на DRF:
  - `/api/articles/`
  - `/api/parse-tasks/`
- фильтрация через `django-filter`
- простые шаблоны:
  - главная страница со списком последних 10 новостей
  - детальная страница новости

## Установка
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Использование
1. Зайдите в админку `/admin/`
2. Создайте задачу парсинга `ParseTask`
3. Запустите:
   - либо командой `python manage.py runparser`
   - либо через action в админке

## Примеры API
- Список статей:
  `/api/articles/`
- Фильтр по задаче:
  `/api/articles/?parse_task=1`
- Фильтр по дате парсинга:
  `/api/articles/?parsed_at_after=2026-01-01`
- Фильтр по странице:
  `/api/articles/?page=1`

## Структура
- `parser_app/models.py` — модели
- `parser_app/services/parser.py` — класс-парсер
- `parser_app/admin.py` — админка и action
- `parser_app/serializers.py` — DRF serializers
- `parser_app/views.py` — API и Django views
- `parser_app/management/commands/runparser.py` — management command

## Примечание
Проект настроен как учебный шаблон. Для реального продакшена желательно добавить:
- Celery + Redis для периодического запуска
- retries/backoff
- логирование
- тесты
