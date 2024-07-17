from django.db import models

class JobOffer(models.Model):
    code = models.CharField(max_length=50, unique=True)
    dateEmission = models.DateField(auto_now_add=True)
    poste = models.CharField(max_length=100)
    description = models.TextField()
    criteres = models.TextField()
    document = models.FileField(upload_to='job_documents/', max_length=255, blank=True, null=True)
    questions = models.JSONField()
    archive = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.poste} - {self.code}'
    
    def archived(self):
        self.archive = True
    
    
class JobSubmission(models.Model):
    jobOffer = models.ForeignKey(JobOffer,related_name='candidatures', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    finish = models.BooleanField(default=True)
    cv = models.FileField(upload_to='job_submissions/', max_length=255)
    answer = models.JSONField()
    status = models.CharField(max_length=50, choices=[('attente', 'En attente'), ('accepte', 'Accepté'), ('refuse', 'Refusé')], default='En attente')
    
    def __str__(self):
        return f'{self.nom} {self.prenom} - {self.jobOffer.poste}'
    
    def name(self):
        return f'{self.nom} {self.prenom}'
    