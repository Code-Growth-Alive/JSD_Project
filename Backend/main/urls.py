from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from blog.views import home, admin_view, admin_blog_view, admin_articles_categories, edit_article, delete_article, create_article, admin_article, search_articles

urlpatterns = [
    # path('admin_django/', admin.site.urls),
    path('admin_django/', admin.site.urls),
    path('blog/', include('blog.urls')),
    path('user/', include('user.urls')),
    path('', home, name='home'),
    path('admin/', admin_view, name='admin'),
    path('admin/blog/', admin_blog_view, name='admin_blog'),
    path('admin/articles_categories/<str:category>/', admin_articles_categories, name='admin_articles_categories'),
    path('admin/edit_article/<int:id>', edit_article, name='edit_article'),
    path('admin/delete_article/<int:id>/', delete_article, name='delete_article'),
    path('admin/create_article/', create_article, name='create_article'),
    path('admin/article/<int:id>/', admin_article, name='admin_article'),
    path('admin/search_articles/', search_articles, name='search_articles'),
    
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)