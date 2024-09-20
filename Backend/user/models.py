from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    thumbnail = models.ImageField(upload_to='thumbnails_profil/', default='thumbnails_profil/default.jpg')
    status = models.CharField(max_length=255, choices=[('Simple', 'Simple'), ('Admin', 'Admin')], default='Simple')
    phone = models.CharField(max_length=16, default='+000 000 000 000')
    titre = models.CharField(max_length=255, default='Pas de titre')
    description = models.TextField(default='Pas de description')