from django.db import models
from django_countries.fields import CountryField
from django.core.validators import RegexValidator

class JobOffer(models.Model):
    code = models.CharField(max_length=50)
    dateEmission = models.DateField(auto_now_add=True)
    poste = models.CharField(max_length=100)
    description = models.TextField()
    criteres = models.TextField()
    document = models.FileField(upload_to='job_documents/', max_length=255, blank=True, null=True)
    questions = models.TextField()
    deadline = models.DateField(null=True, blank=True)
    archive = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.poste} - {self.code}'
    
    def archived(self):
        self.archive = True
    
    
class JobSubmission(models.Model):
    jobOffer = models.ForeignKey(JobOffer,related_name='candidatures', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    prenom = models.CharField(max_length=255, blank=True, null=True)
    nom = models.CharField(max_length=255)
    postnom = models.CharField(max_length=255, blank=True, null=True)
    dateNaissance = models.DateField()
    pays = CountryField()
    phone_number = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
            )
        ],
        blank=True,
        null=True
    )
    document = models.FileField(upload_to='job_submissions/')
    answer = models.TextField()
    status = models.CharField(max_length=50, choices=[('attente', 'En attente'), ('accepte', 'Accepté'), ('refuse', 'Refusé')], default='En attente')
    
    def __str__(self):
        return f'{self.nom} {self.prenom} - {self.jobOffer.poste}'
    
    def name(self):
        return f'{self.nom} {self.prenom}'
    
    def finish(self):
        self.finish = True