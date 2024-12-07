from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, FileExtensionValidator
from django_countries.fields import CountryField
from django.utils.translation import gettext_lazy as _
from random import randrange
from django.utils import timezone

class JobOffer(models.Model):
    code = models.CharField(
        max_length=10, 
        default='JSD-000'
    )
    dateEmission = models.DateField(auto_now_add=True)
    poste = models.CharField(max_length=100)
    description = models.TextField()
    criteres = models.TextField()
    document = models.FileField(upload_to='job_documents/', max_length=255, blank=True, null=True)
    questions = models.TextField()
    deadline = models.DateField(null=True, blank=True)
    archive = models.BooleanField(default=False)
    categorie = models.CharField(max_length=100, choices=[
            ('Volontaire', 'Volontaire'),
            ('Emploi', 'Emploi'),
            ('Offre', 'Offre')
        ],
        default='Emploi')
    
    def __str__(self):
        return f'{self.poste} - {self.code}'
    
    def archived(self):
        self.archive = True
        
    def save(self, *args, **kwargs):
        if not self.code:
            while True:
                # Générer un code temporaire basé sur username ou un code par défaut
                temp_code = f'JSD-{randrange(0, 10000)}'

                # Vérifier si le code est déjà utilisé dans la base de données
                if not JobOffer.objects.filter(code=temp_code).exists():
                    self.code = temp_code
                    break
                
        super().save(*args, **kwargs)
    
    
class JobSubmission(models.Model):
    jobOffer = models.ForeignKey(JobOffer, related_name='candidatures', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    prenom = models.CharField(max_length=255, blank=True, null=True)
    nom = models.CharField(max_length=255)
    postnom = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField()
    adresse = models.TextField(blank=True, null=True)
    dateNaissance = models.DateField(null=True)
    pays = CountryField(blank_label=_('(Pays de naissance)'), null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    document = models.FileField(upload_to='job_submissions/', blank=True, null=True, validators=[FileExtensionValidator(['pdf', 'doc', 'docx'])])
    answer = models.TextField(null=True)
    status = models.CharField(
        max_length=50,
        choices=[
            ('En attente', 'En attente'),
            ('Accepté', 'Accepté'),
            ('Refusé', 'Refusé')
        ],
        default='En attente'
    )
    
    def __str__(self):
        return f'{self.nom} {self.prenom} - {self.jobOffer.poste}'
    
    def name(self):
        return f'{self.nom} {self.prenom}'
    
    class Meta:
        ordering = ('-date',)

    