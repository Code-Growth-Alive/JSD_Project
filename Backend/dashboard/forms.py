from django import forms
from .models import Article, ArticleImage, Partenaire, Projet
from django_summernote.widgets import SummernoteWidget

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'categories', 'document']
        widgets = { 
            'content': SummernoteWidget(),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'categories': forms.Select(attrs={'class': 'form-control'}),
            'document': forms.FileInput(attrs={'type':"file", 'class':"dropify", 'data-allowed-file-extensions':"pdf", 'name':"document"}),
        }

class ProjetForm(forms.ModelForm):
    class Meta:
        model = Projet
        fields = ['nom', 'description', 'publication', 'bailleurs']
        widgets = {
            'description': SummernoteWidget(),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'publication': forms.Select(attrs={'class': 'form-control'}),
            'bailleurs': forms.CheckboxSelectMultiple(attrs={'class':"multiselect", 'multiple':"multiple"})
        }