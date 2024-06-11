from django import forms
from .models import Article, ArticleImage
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

