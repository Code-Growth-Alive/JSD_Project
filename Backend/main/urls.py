from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from client.views import home

urlpatterns = [
    # path('admin_django/', admin.site.urls),
    path('admin_django/', admin.site.urls),
    path('', include('client.urls')),
    path('user/', include('user.urls')),
    path('', home, name='home'),
    path('admin/', include('dashboard.urls')),
    path('summernote/', include('django_summernote.urls')),
    path('recrutement/', include('recrutement.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)