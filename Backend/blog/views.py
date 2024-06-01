from django.shortcuts import render
from .models import Article, Comment

def home(request):
    return render(request, 'main/admin.html')

def admin_view(request):
    
    return render(request, 'main/admin.html')