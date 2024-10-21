from django import forms
from .models import *  

class UserForm(forms.ModelForm):
    class Meta:
        model = Equipe
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'thumbnail', 'titre', 'description']
        
        labels = {
            'username': 'Nom d\'utilisateur',
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'email': 'Email',
            'phone': 'Téléphone',
            'thumbnail': 'Photo de profil',
            'titre': 'Titre',
            'description': 'Description',
        }
        
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'type': 'text'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'type': 'text'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'type': 'text'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'type': 'email'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'type': 'tel'}),
            'thumbnail': forms.FileInput(attrs={'class': 'form-control', 'type': 'file'}),
            'titre': forms.TextInput(attrs={'class': 'form-control', 'type': 'text'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class TestimonyForm(forms.ModelForm):
    class Meta:
        model = Testimony
        fields = ['anonymous', 'content']
        
        labels = {
            'anonymous': 'Nom',
            'content': 'Témoignage',   
        }
        
        widgets = {
            'anonymous': forms.TextInput(attrs={'class': 'form-control', 'type': 'text'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
