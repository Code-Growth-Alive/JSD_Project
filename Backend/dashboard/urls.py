from django.urls import path, include
from .views import admin_view, admin_blog_view, admin_articles_categories, edit_article, delete_article, create_article, admin_article, search_articles

urlpatterns = [
    path('', admin_view, name='admin'),
    path('blog/', admin_blog_view, name='admin_blog'),
    path('articles_categories/<str:category>/', admin_articles_categories, name='admin_articles_categories'),
    path('edit_article/<int:id>', edit_article, name='edit_article'),
    path('delete_article/<int:id>/', delete_article, name='delete_article'),
    path('create_article/', create_article, name='create_article'),
    path('article/<int:id>/', admin_article, name='admin_article'),
    path('search/', search_articles, name='search_articles'),
]