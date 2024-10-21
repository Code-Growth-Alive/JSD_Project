from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    thumbnail = models.ImageField(upload_to='thumbnails_profil/', default='thumbnails_profil/default.jpg')
    status = models.CharField(max_length=255, choices=[('Simple', 'Simple'), ('Admin', 'Admin')], default='Simple')
    phone = models.CharField(max_length=16, default='+000 000 000 000')
    titre = models.CharField(max_length=255, default='Pas de titre')
    description = models.TextField(default='Pas de description')
    
class Testimony(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='testimonies', null=True, blank=True)
    anonymous = models.CharField(max_length=255, default='Anonyme')
    content = models.TextField()
    validate = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.anonymous or self.user.username
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Témoignage'
        verbose_name_plural = 'Témoignages'
        
class Equipe(User):
    
    password = None
    class Meta:
        proxy = True
        verbose_name = "Membre de l'équipe"
        verbose_name_plural = 'Equipe'