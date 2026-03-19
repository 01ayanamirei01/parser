import django_filters

from parser_app.models import Article


class ArticleFilter(django_filters.FilterSet):
    parsed_at_after = django_filters.DateFilter(field_name='parsed_at', lookup_expr='date__gte')
    parsed_at_before = django_filters.DateFilter(field_name='parsed_at', lookup_expr='date__lte')

    class Meta:
        model = Article
        fields = ['source', 'page', 'parse_task']
