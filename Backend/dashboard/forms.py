from django import forms
from django_summernote.widgets import SummernoteWidget, SummernoteInplaceWidget
from .models import Article, Comment

class ArticleForm(forms.ModelForm):
    thumbnails = forms.FileField(widget=forms.ClearableFileInput(attrs={'multiple': True}), required=False)
    
    class Meta:
        model = Article
        fields = ['title', 'content', 'categories', 'thumbnails', 'document']
        widgets = { 
            'content': SummernoteWidget(),
        }