# forms.py
from django import forms
from .models import JobOffer, JobSubmission

class JobOfferForm(forms.ModelForm):
    class Meta:
        model = JobOffer
        fields = '__all__'

class JobSubmissionForm(forms.ModelForm):
    class Meta:
        model = JobSubmission
        fields = '__all__'
