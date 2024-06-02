from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Article, Comment
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect

def home(request):
    return render(request, 'main/admin.html')

@login_required
def admin_view(request):
    
    articles = Article.objects.all()
    comments = Comment.objects.all()
    likes = 0
    for article in articles:
        likes += article.likes
        
    comments_number = Comment.objects.all().count()
    articles_number = Article.objects.all().count()
    
    context = {
        'articles': articles,
        'comments': comments,
        'likes': likes,
        'comments_number': comments_number,
        'articles_number': articles_number,
    }
    
    return render(request, 'main/admin.html', context)

def articles(request):
    articles = Article.objects.all()
    return render(request, 'main/articles.html', {'articles': articles})

def article(request, id):
    article = Article.objects.get(id=id)
    comments = article.comments.all()
    article.add_view()
    context = {
        'article': article,
        'comments': comments,
    }
    return render(request, 'main/article.html', context)

def add_comment(request, id):
    article = Article.objects.get(id=id)
    if request.method == 'POST':
        name = request.POST['name']
        content = request.POST['content']
        Comment.objects.create(name=name, content=content, post=article)
    return render(request, 'main/article.html', {'article': article})

def like_article(request, id):
    article = Article.objects.get(id=id)
    article.likes += 1
    article.save()
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect(reverse('article', kwargs={'id': id}))   
    
def edit_article(request, id):
    article = Article.objects.get(id=id)
    if request.method == 'POST':
        article.title = request.POST['title']
        article.content = request.POST['content']
        article.categories = request.POST['categories']
        article.save()
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect(reverse('article', kwargs={'id': id}))

def delete_article(request, id):
    article = Article.objects.get(id=id)
    article.delete()
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('articles')

def create_article(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        categories = request.POST['categories']
        thumbnail = request.FILES['thumbnail']
        document = request.FILES['document']
        Article.objects.create(title=title, content=content, categories=categories, thumbnail=thumbnail, document=document)
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('articles')

def popular_articles(request):
    articles = Article.objects.order_by('-views')[:3]
    return render(request, 'main/articles.html', {'articles': articles})

def share_article():
    pass