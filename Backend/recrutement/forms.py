# forms.py
from django import forms
from .models import JobOffer, JobSubmission

class QuestionForm(forms.Form):
    question = forms.CharField(label='Question', max_length=255)
    response = forms.CharField(label='Réponse', max_length=255)
    type = forms.ChoiceField(label='Type', choices=[('choix_unique', 'Choix unique'), ('choix_multiple', 'Choix multiple'), ('reponse_courte', 'Réponse courte'), ('reponse_longue', 'Réponse longue')])
    choices = forms.CharField(label='Choix', max_length=255, required=False)
    
    class Meta:
        widgets = {
            'question': forms.TextInput(attrs={'class': 'form-control'}),
            'response': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-control'}),
            'choices': forms.TextInput(attrs={'class': 'form-control'}),
        }

class JobOfferForm(forms.ModelForm):
    questions = forms.CharField(widget=forms.HiddenInput(), required=False)  # Hidden input for storing JSON data

    class Meta:
        model = JobOffer
        fields = ['poste', 'description', 'criteres', 'document', 'deadline']
        widgets = {
            'poste': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}),
            'criteres': forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}),
            'deadline': forms.DateInput(attrs={'class': 'form-control', 'type':"date"}),
            'document': forms.FileInput(attrs={'type':"file", 'class':"dropify", 'data-allowed-file-extensions':"pdf", 'name':"document"}),
        }
        
        labels = {
            'poste': 'Titre',
            'description': 'Description',
            'criteres': 'Critères',
            'document': 'Document',
            'deadline': 'Date limite',
        }
        
"""class JobSubmissionForm(forms.ModelForm):
    answers = forms.CharField(widget=forms.HiddenInput(), required=False)  # Hidden input for storing JSON data

    class Meta:
        model = JobSubmission
        fields = ['cv', 'poste', 'description', 'criteres', 'document', 'deadline']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control'}),
            'poste': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}),
            'criteres': forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}),
            'deadline': forms.DateInput(attrs={'class': 'form-control'}),
            'document': forms.FileInput(attrs={'type':"file", 'class':"dropify", 'data-allowed-file-extensions':"pdf", 'name':"document"}),
        }
"""