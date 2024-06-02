from django.urls import path, include
from blog.views import *

urlpatterns = [
    path('', home, name='home'),
    path('articles/', articles, name='articles'),
    path('article/<int:id>/', article, name='article'),
    path('article/<int:id>/like/', like_article, name='like_article'),
    path('article/<int:id>/comment/', add_comment, name='add_comment'),
    path('article/<int:id>/edit/', edit_article, name='edit_article'),
    path('article/<int:id>/delete/', delete_article, name='delete_article'),
    path('article/create', create_article, name='create_article'),
    
]
