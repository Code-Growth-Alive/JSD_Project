from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django_countries.fields import CountryField
from django.utils.translation import gettext_lazy as _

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
    jobOffer = models.ForeignKey(JobOffer, related_name='candidatures', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    prenom = models.CharField(max_length=255, blank=True, null=True)
    nom = models.CharField(max_length=255)
    postnom = models.CharField(max_length=255, blank=True, null=True)
    dateNaissance = models.DateField(null=True)
    pays = CountryField(blank_label=_('(Pays de naissance)'), null=True)
    phone_number = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message=_("Le numéro de téléphone doit être de type: '+243000000000'. Jusqu'à 15 chiffres autorisés.")
            )
        ],
        blank=True,
        null=True
    )
    document = models.FileField(upload_to='job_submissions/', blank=True, null=True)
    answer = models.TextField(null=True)
    status = models.CharField(
        max_length=50,
        choices=[
            ('attente', 'En attente'),
            ('accepte', 'Accepté'),
            ('refuse', 'Refusé')
        ],
        default='attente'
    )
    
    def __str__(self):
        return f'{self.nom} {self.prenom} - {self.jobOffer.poste}'
    
    def name(self):
        return f'{self.nom} {self.prenom}'

    def save(self, *args, **kwargs):
        # Validate the model fields before saving
        if not self.nom or not self.dateNaissance or not self.pays:
            raise ValidationError("Nom, date de naissance, et pays sont requis.")
        
        if self.phone_number and not RegexValidator(
            regex=r'^\+?1?\d{9,15}$'
        )(self.phone_number):
            raise ValidationError("Numéro de téléphone invalide.")

        # Call the original save method
        super().save(*args, **kwargs)