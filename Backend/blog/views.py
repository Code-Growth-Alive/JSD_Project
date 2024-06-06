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
    

# ---------------- admin -------------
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
        'categories': categories,
    }
    
    return render(request, 'admin/home.html', context)

def edit_article(request, id):
    title = 'Edit Article'
    article = get_object_or_404(Article, pk=id)

    if request.method == 'POST':
        new_title = request.POST.get('title')
        new_content = html_to_text(request.POST['content'])
        new_categories = request.POST.get('categories')
        new_thumbnail = request.FILES.get('thumbnail')
        new_document = request.FILES.get('document')
        

        article.title = new_title
        article.content = new_content
        article.categories = new_categories
        if new_thumbnail:
            article.thumbnail = new_thumbnail
        if new_document:
            article.document = new_document
        

        article.save()
        return redirect('admin_article', id)  
    
    return render(request, 'admin/create_article.html', {'article': article, 'title': title})


def delete_article(request, id):
    article = get_object_or_404(Article, id=id)
    
    # Delete the thumbnail if it exists
    if article.thumbnail:
        article.thumbnail.delete(save=False)
    
    article.delete()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_blog')

def create_article(request):
    title = 'Create'
    submitted = False
    if request.method == 'POST':
        title_p = request.POST['title']
        content = html_to_text(request.POST['content'])
        categories = request.POST['categories']
        thumbnail = request.FILES.get('thumbnail', None)
        document = request.FILES.get('document', None)
        Article.objects.create(title=title_p, content=content, categories=categories, thumbnail=thumbnail, document=document)
        submitted = True
        next_url = request.GET.get('next', None)
        if next_url:
            return HttpResponseRedirect(next_url)
        else:
            return redirect('admin_blog')
    return render(request, 'admin/create_article.html', {'title': title, 'sumitted': submitted})

def admin_articles_categories(request, category):
    articles = Article.objects.filter(categories=category)
    popular_articles = Article.objects.order_by('-views')[:3]
    title = 'Articles'
    context = {
        'articles': articles,
        'title': title,
        'categories': categories,
        'popular_articles': popular_articles,
    }
    return render(request, 'admin/blog.html', context)

def share_article():
    pass

def admin_blog_view(request):
    title = 'Articles'
    articles_list = Article.objects.all()
    popular_articles = Article.objects.order_by('-views')[:3]
    categories = Article.objects.values_list('categories', flat=True).distinct()

    
    paginator = Paginator(articles_list, 10)  
    page = request.GET.get('page')
    
    try:
        articles = paginator.page(page)
    except PageNotAnInteger:
        articles = paginator.page(1)
    except EmptyPage:
        articles = paginator.page(paginator.num_pages)

    context = {
        'articles': articles,
        'title': title,
        'popular_articles': popular_articles,
        'categories': categories,
    }

    return render(request, 'admin/blog.html', context)

def admin_article(request, id):
    title = 'Article'
    article = Article.objects.get(id=id)
    comments = article.comments.all()
    article.add_view()
    popular_articles = Article.objects.order_by('-views')[:3]
    categories = Article.objects.values_list('categories', flat=True).distinct()
    context = {
        'article': article,
        'comments': comments,
        'title': title,
        'popular_articles': popular_articles,
        'categories': categories,
    }
    return render(request, 'admin/blog.html', context)

    
def html_to_text(html):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'lxml')

    # Extract plain text
    text = soup.get_text(separator='\n')
    return text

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