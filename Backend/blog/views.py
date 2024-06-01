from django.shortcuts import render
from .models import Article, Comment
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'main/admin.html')

@login_required
def admin_view(request):
    
    articles = Article.objects.all()
    comments = Comment.objects.all()
    likes = 0
    for article in articles:
        likes += article.likes
    
    context = {
        'articles': articles,
        'comments': comments,
        'likes': likes
    }
    
    return render(request, 'main/admin.html', context)