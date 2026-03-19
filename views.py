from django.views.generic import DetailView, ListView
from rest_framework import viewsets

from parser_app.filters import ArticleFilter
from parser_app.models import Article, ParseTask
from parser_app.serializers import ArticleSerializer, ParseTaskSerializer


class HomePageView(ListView):
    model = Article
    template_name = 'parser_app/home.html'
    context_object_name = 'articles'
    queryset = Article.objects.select_related('parse_task').order_by('-parsed_at')[:10]


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'parser_app/article_detail.html'
    context_object_name = 'article'


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.select_related('parse_task').all()
    serializer_class = ArticleSerializer
    filterset_class = ArticleFilter
    search_fields = ['title', 'source']
    ordering_fields = ['parsed_at', 'page', 'created_at']
    ordering = ['-parsed_at']


class ParseTaskViewSet(viewsets.ModelViewSet):
    queryset = ParseTask.objects.all()
    serializer_class = ParseTaskSerializer
    filterset_fields = ['source_type', 'is_active']
    search_fields = ['name', 'source_url']
    ordering_fields = ['created_at', 'last_run_at']
    ordering = ['-created_at']
