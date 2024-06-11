from .views import login_user, logout_user, update, change_password, forget_password
from django.urls import path, include

urlpatterns = [
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('update/', update, name='update'),
    path('change_password/', change_password, name='change_password'),
    path('forget_password/', forget_password, name='forget_password'),
]