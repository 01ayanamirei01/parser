from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from parser_app.views import ArticleDetailView, ArticleViewSet, HomePageView, ParseTaskViewSet

router = DefaultRouter()
router.register('articles', ArticleViewSet, basename='article')
router.register('parse-tasks', ParseTaskViewSet, basename='parse-task')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomePageView.as_view(), name='home'),
    path('articles/<int:pk>/', ArticleDetailView.as_view(), name='article-detail'),
    path('api/', include(router.urls)),
]
