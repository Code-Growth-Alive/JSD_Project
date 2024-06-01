from django.contrib import admin
from django.urls import path, include
from blog.views import home, admin_view

urlpatterns = [
    # path('admin_django/', admin.site.urls),
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
    path('user/', include('user.urls')),
    path('', home, name='home'),
    path('admin_view/', admin_view, name='admin_view'),
]
