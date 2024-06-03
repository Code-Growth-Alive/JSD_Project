from django.contrib import admin
from django.urls import path, include
from blog.views import home, admin_view, admin_blog_view, admin_articles_categories

urlpatterns = [
    # path('admin_django/', admin.site.urls),
    path('admin_django/', admin.site.urls),
    path('blog/', include('blog.urls')),
    path('user/', include('user.urls')),
    path('', home, name='home'),
    path('admin/', admin_view, name='admin'),
    path('admin/blog/', admin_blog_view, name='admin_blog'),
    path('admin/articles_categories/', admin_articles_categories, name='admin_articles_categories'),
]
