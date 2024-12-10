import os
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.timezone import now
from uuid import uuid4
import re
from django.utils.translation import gettext_lazy as _


def string_to_slug(text):
  
  text = text.lower()
  text = re.sub(r"[^\w\-]+", "", text)  
  words = text.strip().split()
  slug = "-".join(words)

  return slug

def validate_file_size(file):
    max_size_kb = 1024  # Limite en KB (par exemple, 1 Mo)
    if file.size > max_size_kb * 1024:
        raise ValidationError(f"Le fichier ne peut pas dépasser {max_size_kb} Ko.")


def rename_file(instance, filename):
    ext = os.path.splitext(filename)[1]  
    new_filename = f"JSD-{uuid4().hex}{ext}"  
    upload_path = now().strftime('%Y/%m/%d')  
    return os.path.join(f"thumbnails/article/{upload_path}/", new_filename)

def rename_file_1(instance, filename):
    ext = os.path.splitext(filename)[1]  
    new_filename = f"JSD-{uuid4().hex}{ext}"  
    upload_path = now().strftime('%Y/%m/%d')  
    return os.path.join(f"thumbnails/projet/{upload_path}/", new_filename)

def rename_file_doc(instance, filename):
    ext = os.path.splitext(filename)[1]  
    new_filename = f"JSD-{uuid4().hex}{ext}"  
    upload_path = now().strftime('%Y/%m/%d')  
    return os.path.join(f"documents/article/{upload_path}/", new_filename)

def rename_file_doc_1(instance, filename):
    ext = os.path.splitext(filename)[1]  
    new_filename = f"JSD-{uuid4().hex}{ext}"  
    upload_path = now().strftime('%Y/%m/%d')  
    return os.path.join(f"documents/projet/{upload_path}/", new_filename)

class Article(models.Model):
    title = models.CharField(max_length=256)
    content = models.TextField()
    likes = models.IntegerField(default=0)
    document = models.FileField(blank=True, null=True, upload_to=rename_file_doc)
    categories = models.CharField(max_length=256, choices=[('Ressource', 'Ressource'), ('Enquête', 'Enquête'), ('Etude', 'Etude'), ('Rapport', 'Rapport'), ('Intervention', 'Intervention')], default='Intervention')
    created_at = models.DateTimeField(_('created_at'), auto_now_add=True)
    last_updated = models.DateTimeField(_('last_updated'), auto_now=True, null=True)
    views = models.IntegerField(default=0)
    
    short = models.CharField(max_length=400, default="Vous n'avez pas laissé une brève description.")
    
    status = models.CharField(max_length=256, choices=[('Brouillon', 'Brouillon'), ('Archivée', 'Archivée'), ('Terminée', 'Terminée')], default='Brouillon')
    
    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f"/{string_to_slug(self.title)}/"  

    def get_comment_count(self):
        return self.comments.count()

    def get_comments(self):
        return self.comments.filter(valide=True)

    def add_view(self):
        self.views += 1
        self.save()
        
    def archiver(self):
        self.status = 'Archivée'
        self.save()
        
    def terminer(self):
        self.status = 'Terminée'
        self.save()
        
    def brouillon(self):
        self.status = 'Brouillon'
        self.save()

    class Meta:
        ordering = ('-created_at',)
    
class ArticleImage(models.Model):
    article = models.ForeignKey(Article, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=rename_file)
        
class Comment(models.Model):
    post = models.ForeignKey(Article, related_name='comments', on_delete=models.CASCADE)
    content = models.TextField()
    name = models.CharField(max_length=300)
    valide = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.post.title} - {self.name}"
    
    def activer(self):
        self.valide = True
        self.save()
        
    def desactiver(self):
        self.valide = False
        self.save()

    class Meta:
        ordering = ('-created_at',)
        
from django.db import models
from django.utils.text import slugify

class Partenaire(models.Model):
    nom = models.CharField(max_length=256)
    lien = models.URLField(blank=True)
    logo = models.ImageField(upload_to='logos', default='thumbnails_profil/default.jpg')

    def __str__(self):
        return self.nom

    def get_absolute_url(self):
        return f"/{slugify(self.nom)}/"

# ==> ERROR

    def get_projets_count(self):
        return self.projet.count()
    
    def get_projets(self):
        return self.projet.all()

    class Meta:
        ordering = ('nom',)

class Projet(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    nom = models.CharField(max_length=256)
    description = models.TextField()
    bailleurs = models.ManyToManyField(Partenaire, related_name='projet', blank=True)
    publication = models.OneToOneField('Article', related_name='projet', on_delete=models.SET_NULL, null=True, blank=True)
    short = models.CharField(max_length=400, default="Vous n'avez pas laissé une brève description.")

    def __str__(self):
        return f'{self.nom} - {", ".join([bailleur.nom for bailleur in self.bailleurs.all()])}'

    def get_absolute_url(self):
        return f"/{slugify(self.nom)}/"

    def add_bailleur(self, bailleur):
        self.bailleurs.add(bailleur)

    def get_bailleurs_count(self):
        return self.bailleurs.count()
    
    def add_publication(self, art):
        if not self.publication:
            self.publication = art
            self.save()
            
    def unlink_bailleur(self, bailleur):
        self.bailleurs.remove(bailleur)

    class Meta:
        ordering = ('nom',)
    
class ProjetImage(models.Model):
    projet = models.ForeignKey(Projet, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=rename_file_1)
    
class Donation(models.Model):
    nom = models.CharField(max_length=256)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    montant = models.FloatField(default=0)
    valide = models.BooleanField(default=False)

    def __str__(self):
        return f"Donation: {self.nom} - {self.created_at}"
    
    class Meta:
        ordering = ('-created_at',)