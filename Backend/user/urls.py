from .views import login_user, logout_user, update, change_password, forget_password
from django.urls import path, include

urlpatterns = [
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('forget_password/', forget_password, name='forget_password'),
]