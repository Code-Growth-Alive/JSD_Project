from django.db import models
from django_countries.fields import CountryField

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
    pays = models.CharField(max_length=255, choices=)
    document = models.FileField(upload_to='job_submissions/')
    answer = models.TextField()
    status = models.CharField(max_length=50, choices=[('attente', 'En attente'), ('accepte', 'Accepté'), ('refuse', 'Refusé')], default='En attente')
    
    def __str__(self):
        return f'{self.nom} {self.prenom} - {self.jobOffer.poste}'
    
    def name(self):
        return f'{self.nom} {self.prenom}'
    
    def finish(self):
        self.finish = True