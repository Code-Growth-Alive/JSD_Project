from django import forms
from .models import Article, ArticleImage, Partenaire, Projet
from django_summernote.widgets import SummernoteWidget

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'categories', 'document', 'short']
        widgets = { 
            'content': SummernoteWidget(),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'categories': forms.Select(attrs={'class': 'form-control'}),
            'document': forms.FileInput(attrs={'type':"file", 'class':"dropify", 'data-allowed-file-extensions':"pdf", 'name':"document"}),
            'short': forms.Textarea(attrs={'class': 'form-control', 'maxlength': '290', 'rows': '4'}),
        }

    def clean_short(self):
        short = self.cleaned_data.get('short', '')
        if len(short) > 290:
            raise forms.ValidationError("Le champ 'aperçu' ne peut pas dépasser 290 caractères.")
        return short

class ProjetForm(forms.ModelForm):
    class Meta:
        model = Projet
        fields = ['nom', 'description', 'publication', 'bailleurs', 'short']
        widgets = {
            'description': SummernoteWidget(),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'publication': forms.Select(attrs={'class': 'form-control'}),
            'bailleurs': forms.CheckboxSelectMultiple(attrs={'class':"multiselect", 'multiple':"multiple"}),
            'short': forms.Textarea(attrs={'class': 'form-control', 'maxlength': '290', 'rows': '4'}),
        }
        
    def __init__(self, *args, **kwargs):
        super(ProjetForm, self).__init__(*args, **kwargs)
        self.fields['publication'].queryset = Article.objects.filter(categories='Rapport')
        
class PartenaireForm(forms.ModelForm):
    class Meta:
        model = Partenaire
        fields = ['nom', 'lien', 'logo']
        widgets = {
            'lien': forms.TextInput(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'logo': forms.FileInput(attrs={'type':"file", 'class':"dropify", 'data-allowed-file-extensions':"jpg jpeg png", 'name':"logo"}),
        }