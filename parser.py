import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from django.db import transaction
from django.utils import timezone

from parser_app.models import Article, ParseTask


class BaseParser:
    timeout = 10
    sleep_seconds = 1

    def __init__(self, task: ParseTask):
        self.task = task

    def fetch_page(self, url: str) -> str:
        response = requests.get(
            url,
            timeout=self.timeout,
            headers={
                'User-Agent': 'Mozilla/5.0 (compatible; DjangoParser/1.0; +https://example.com)'
            },
        )
        response.raise_for_status()
        return response.text

    def parse(self):
        raise NotImplementedError


class HackerNewsParser(BaseParser):
    source_name = 'Hacker News'

    def parse_page(self, html: str, page_number: int):
        soup = BeautifulSoup(html, 'html.parser')
        rows = soup.select('tr.athing')

        parsed_objects = []
        for row in rows:
            link_tag = row.select_one('.titleline a')
            if not link_tag:
                continue

            title = link_tag.get_text(strip=True)
            href = link_tag.get('href', '').strip()
            if not href:
                continue

            full_link = urljoin('https://news.ycombinator.com/', href)
            parsed_objects.append(
                {
                    'title': title,
                    'link': full_link,
                    'source': self.source_name,
                    'page': page_number,
                }
            )

        return parsed_objects

    @transaction.atomic
    def save_items(self, items):
        saved = 0
        for item in items:
            _, created = Article.objects.get_or_create(
                link=item['link'],
                defaults={
                    'parse_task': self.task,
                    'title': item['title'],
                    'source': item['source'],
                    'page': item['page'],
                    'parsed_at': timezone.now(),
                },
            )
            if created:
                saved += 1
        return saved

    def parse(self):
        total_saved = 0
        current_url = self.task.source_url

        for page_number in range(1, self.task.pages_to_parse + 1):
            try:
                html = self.fetch_page(current_url)
            except requests.RequestException as exc:
                raise RuntimeError(f'Ошибка загрузки страницы {current_url}: {exc}') from exc

            items = self.parse_page(html, page_number)
            total_saved += self.save_items(items)

            soup = BeautifulSoup(html, 'html.parser')
            next_link = soup.select_one('a.morelink')
            if not next_link:
                break

            current_url = urljoin(current_url, next_link.get('href'))
            time.sleep(self.sleep_seconds)

        self.task.last_run_at = timezone.now()
        self.task.save(update_fields=['last_run_at'])
        return total_saved


class ParserFactory:
    parsers = {
        'hn': HackerNewsParser,
    }

    @classmethod
    def create(cls, task: ParseTask):
        parser_class = cls.parsers.get(task.source_type)
        if parser_class is None:
            raise ValueError(f'Неизвестный тип источника: {task.source_type}')
        return parser_class(task)
