from django.urls import path, include
from blog.views import *

urlpatterns = [
    path('articles/', articles, name='articles'),
    path('article/<int:id>/', article, name='article'),
    path('article/<int:id>/like/', like_article, name='like_article'),
    path('article/<int:id>/comment/', add_comment, name='add_comment'),
    path('maintenance/', maintenance, name='maintenance'),
    path('search', search_articles, name='search_articles')
]
