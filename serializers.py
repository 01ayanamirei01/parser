from rest_framework import serializers

from parser_app.models import Article, ParseTask


class ArticleSerializer(serializers.ModelSerializer):
    parse_task_name = serializers.CharField(source='parse_task.name', read_only=True)

    class Meta:
        model = Article
        fields = [
            'id',
            'title',
            'link',
            'source',
            'page',
            'parsed_at',
            'created_at',
            'parse_task',
            'parse_task_name',
        ]


class ParseTaskSerializer(serializers.ModelSerializer):
    articles_count = serializers.IntegerField(source='articles.count', read_only=True)

    class Meta:
        model = ParseTask
        fields = [
            'id',
            'name',
            'source_type',
            'source_url',
            'pages_to_parse',
            'is_active',
            'created_at',
            'updated_at',
            'last_run_at',
            'articles_count',
        ]
