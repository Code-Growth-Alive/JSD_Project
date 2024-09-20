from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    
    status = models.CharField(max_length=255, choices=[('Simple', 'Simple'), ('Admin', 'Admin')], default='Simple')
    phone = models.CharField(max_length=16, default='+000 000 000 000')
    titre = models.CharField(max_length=255, default='Pas de titre')