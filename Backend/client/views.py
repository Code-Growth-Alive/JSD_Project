from django.conf import settings

from django.shortcuts import render, redirect, get_object_or_404
from django import template
from django.utils.timesince import timesince
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.urls import reverse
from dashboard.models import Article, Comment, Projet, Partenaire, ArticleImage
from user.models import *
from recrutement.models import JobOffer, JobSubmission
from django.db.models import Q
from django.http import HttpResponseRedirect, JsonResponse

from datetime import datetime
from django.utils.timezone import make_aware

categories = set(Article.objects.filter(status='Terminée').values_list('categories', flat=True))
categories = sorted(categories)

footer_articles = Article.objects.filter(status='Terminée').order_by('-views')[:2]
recent_articles = Article.objects.filter(status='Terminée').order_by('-created_at')[:3]

register = template.Library()

today = make_aware(datetime.today()) if settings.USE_TZ else datetime.today()

@register.filter
def timeuntil(value):
    now = datetime.now()
    return timesince(now, value)

def home(request):
    offers = JobOffer.objects.filter(deadline__gte=today, archive=False).order_by('-dateEmission')[:3]
    projets = Projet.objects.order_by('-created_at')[:3]
    context = {
        'offers': offers,
        'projets': projets,
        'recent_articles': recent_articles,
        'categories': categories,
        'footer_articles': footer_articles,
    }
    return render(request, 'blog/home.html', context)

def articles(request):
    title = 'Articles'
    
    article_list = Article.objects.filter(status='Terminée')
    paginator = Paginator(article_list, 10)  # Show 10 articles per page.

    page_number = request.GET.get('page')
    articles = paginator.get_page(page_number)
    
    context = {
        'articles': articles,
        'categories': categories,
        'title': title,
        'recent_articles': recent_articles,
    }
    
    return render(request, 'blog/blog.html', context)

def articles_categories(request, category):
    title = 'Articles'
    article_list = Article.objects.filter(categories=category, status='Terminée')
    paginator = Paginator(article_list, 10)  # Show 10 articles per page.

    page_number = request.GET.get('page')
    articles = paginator.get_page(page_number)
    
    context = {
        'articles': articles,
        'title': title,
        'categories': categories,
        'recent_articles': recent_articles,
    }
    return render(request, 'blog/blog.html', context)

def article(request, id):
    article = Article.objects.get(id=id)
    comments = article.get_comments()
    article.add_view()
    context = {
        'article': article,
        'comments': comments,
        'categories': categories,
        'recent_articles': recent_articles,
    }
    return render(request, 'blog/blog.html', context)

def add_comment(request, id):
    if request.method == 'POST':
        article = get_object_or_404(Article, id=id)
        name = request.POST['name']
        content = request.POST['content']
        Comment.objects.create(name=name, content=content, post=article)
        
        next_url = request.GET.get('next', None)
        if next_url:
            return HttpResponseRedirect(next_url)
        else:
            return redirect(reverse('article', kwargs={'id': id}))
    else:
        return redirect(reverse('article', kwargs={'id': id}))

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

def concerne(request):
    context = {
        'categories': categories,
    }
    return render(request, 'blog/concerne.html', context)

def about(request):
    context = {
        'categories': categories,
    }
    return render(request, 'blog/about.html', context)

def contact(request):
    return render(request, 'blog/contact.html')

def privacy_policy(request):
    return render(request, 'blog/privacy_policy.html')

def error_404(request, exception):
    return render(request, 'blog/404.html', status=404)

def error_500(request):
    return render(request, 'blog/500.html', status=500)

def error_403(request, exception):
    return render(request, 'blog/403.html', status=403)

def projets(request):
    title = 'Projets'
    article_list = Projet.objects.all()
    paginator = Paginator(article_list, 10)  # Show 10 articles per page.

    page_number = request.GET.get('page')
    articles = paginator.get_page(page_number)
    
    context = {
        'projets': articles,
        'title': title,
        'categories': categories,
    }
    return render(request, 'blog/projets.html', context)

def projet(request, id):
    projet = Projet.objects.get(id=id)
    bailleurs = Projet.objects.get(id=id).bailleurs.all()
    context = {
        'projet': projet,
        'bailleurs': bailleurs,
        'categories': categories,
    }
    return render(request, 'blog/projets.html', context)

def team_client(request):
    users = User.objects.filter(status='Simple')
    title = 'Equipe'
    context = {
        'users': users,
        'categories': categories,
        'title': title,
    }
    return render(request, 'blog/equipe.html', context)

def testimonies(request):
    testimonies = Testimony.objects.filter(validate=True)[:10]
    title = 'Témoignages'
    context = {
        'testimonies': testimonies,
        'categories': categories,
        'title': title,
    }
    return render(request, 'blog/equipe.html', context)

def add_testimony(request):
    if request.method == 'POST':
        nom = request.POST.get('name')
        content = request.POST.get('content')
        if nom and content:
            Testimony.objects.create(anonymous=nom, content=content)
            return redirect(reverse('testimonies'))
        elif not nom:
            Testimony.objects.create(user=request.user, content=content)
            return redirect(reverse('testimonies'))
    else:
        return redirect(reverse('testimonies'))
    