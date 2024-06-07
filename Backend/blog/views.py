from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.urls import reverse
from .models import Article, Comment
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseRedirect, JsonResponse

categories = Article.objects.values_list('categories', flat=True).distinct()
footer_articles = Article.objects.order_by('-views')[:2]

def home(request):
    recent_articles = Article.objects.order_by('-created_at')[:3]
    context = {
        'recent_articles': recent_articles,
        'categories': categories,
        'footer_articles': footer_articles,
    }
    return render(request, 'blog/home.html', context)

def articles(request):
    articles = Article.objects.all()
    return render(request, 'blog/articles.html', {'articles': articles})

def article(request, id):
    article = Article.objects.get(id=id)
    comments = article.comments.all()
    article.add_view()
    context = {
        'article': article,
        'comments': comments,
    }
    return render(request, 'blog/article.html', context)

def add_comment(request, id):
    article = Article.objects.get(id=id)
    if request.method == 'POST':
        name = request.POST['name']
        content = request.POST['content']
        Comment.objects.create(name=name, content=content, post=article)
    return render(request, 'blog/article.html', {'article': article})

def like_article(request, id):
    article = Article.objects.get(id=id)
    article.likes += 1
    article.save()
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect(reverse('article', kwargs={'id': id}))   

def maintenance(request):
    return render(request, 'blog/maintenance.html')
    
def search_articles(request):
    query = request.GET.get('q', '')
    if query:
        articles = Article.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )[:3]
        articles = list(articles.values())
    else:
        articles = ''
    return JsonResponse({'articles': articles})