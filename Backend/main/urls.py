from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin_django/', admin.site.urls),
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
    path('user/', include('user.urls')),
]
