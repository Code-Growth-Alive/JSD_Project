import os
import mimetypes

from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Article, Comment, ArticleImage, Partenaire, Projet, ProjetImage, Donation
from .forms import ArticleForm, ProjetForm, PartenaireForm
from recrutement.models import JobOffer, JobSubmission
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseRedirect, JsonResponse, HttpResponse, Http404
from django.utils.html import strip_tags

categories = set(Article.objects.values_list('categories', flat=True))
categories = sorted(categories)

# Create your views here.
@login_required
def admin_view(request):
    articles = Article.objects.order_by('-created_at')[:10]
    comments = Comment.objects.all()
    bailleurs = Partenaire.objects.all()[:10]
    bailleurs_number = Partenaire.objects.all().count()
    
    projects_number = Projet.objects.all().count()
    articles_number = Article.objects.all().count()
    candidatures = JobSubmission.objects.all().count()
    
    projets = Projet.objects.order_by('-created_at')[:10]
    offres = JobOffer.objects.all()[:10]
    donations = Donation.objects.order_by('-created_at')[:10]
    
    context = {
        'articles': articles,
        'comments': comments,
        'bailleurs': bailleurs,
        'projects_number': projects_number,
        'articles_number': articles_number,
        'bailleurs_number': bailleurs_number,
        'candidatures': candidatures,
        'categories': categories,
        'projets': projets,
        'offres': offres,
        'donations': donations,
        
    }
    
    return render(request, 'admin/home.html', context)

@login_required
def edit_article(request, id):
    title = 'Edit'
    article = get_object_or_404(Article, pk=id)
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        
        if form.is_valid():
            article = form.save(commit=False)
            cleaned_content = strip_tags(form.cleaned_data['content'])
            article.content = form.cleaned_data['content']
            article.save()
            
            thumbnails = request.FILES.getlist('thumbnails')
            if thumbnails:
                # Optionally, clear existing images
                ArticleImage.objects.filter(article=article).delete()
                for thumbnail in thumbnails:
                    ArticleImage.objects.create(article=article, image=thumbnail)
            
            return redirect('admin_blog')
    
    else:
        form = ArticleForm(instance=article)
    
    return render(request, 'admin/create_article.html', {'title': title, 'form': form, 'article': article})

"""def edit_article(request, id):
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
"""

@login_required
def delete_article(request, id):
    article = get_object_or_404(Article, id=id)

    article.delete()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_blog')

@login_required
def archiver_article(request, id):
    article = get_object_or_404(Article, id=id)

    article.archiver()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)
    
@login_required
def terminer_article(request, id):
    article = get_object_or_404(Article, id=id)

    article.terminer()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)
    
@login_required
def brouillon_article(request, id):
    article = get_object_or_404(Article, id=id)

    article.brouillon()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)

def activer_comment(request, id):
    comment = get_object_or_404(Comment, id=id)

    comment.activer()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)
    
def desactiver_comment(request, id):
    comment = get_object_or_404(Comment, id=id)

    comment.desactiver()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)

@login_required
def create_article(request):
    title = 'Create'
    submitted = False
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        
        if form.is_valid():
            article = form.save(commit=False)
            cleaned_content = strip_tags(form.cleaned_data['content'])
            article.content = form.cleaned_data['content']
            article.save()
            
            thumbnails = request.FILES.getlist('thumbnails')
            for thumbnail in thumbnails:
                ArticleImage.objects.create(article=article, image=thumbnail)
            
            submitted = True
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('admin_blog')
    
    else:
        form = ArticleForm()
    
    return render(request, 'admin/create_article.html', {'title': title, 'form': form, 'submitted': submitted})

"""def create_article(request):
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
    return render(request, 'admin/create_article.html', {'title': title, 'sumitted': submitted})"""

@login_required
def admin_articles_categories(request, category):
    articles = Article.objects.filter(categories=category)
    popular_articles = Article.objects.order_by('-views')[:3]
    
    title = 'Articles'
    
    paginator = Paginator(articles, 10)  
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
        'categories': categories,
        'popular_articles': popular_articles,
    }
    return render(request, 'admin/blog.html', context)

@login_required
def share_article():
    pass

@login_required
def admin_blog_view(request):
    title = 'Articles'
    articles_list = Article.objects.all()
    popular_articles = Article.objects.order_by('-views')[:3]
    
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

@login_required
def admin_article(request, id):
    title = 'Article'
    article = Article.objects.get(id=id)
    comments = article.comments.all()
    popular_articles = Article.objects.order_by('-views')[:3]
    
    
    context = {
        'article': article,
        'comments': comments,
        'title': title,
        'popular_articles': popular_articles,
        'categories': categories,
    }
    return render(request, 'admin/blog.html', context)

@login_required
def html_to_text(html):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'lxml')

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

## starting with projets

def admin_projets(request):
    title = 'Projets'
    projets = Projet.objects.all()
    
    paginator = Paginator(projets, 10)  
    page = request.GET.get('page')
    
    try:
        projets = paginator.page(page)
    except PageNotAnInteger:
        projets = paginator.page(1)
    except EmptyPage:
        projets = paginator.page(paginator.num_pages)

    context = {
        'projets': projets,
        'title': title,
    }

    return render(request, 'admin/projets.html', context)

def admin_projet(request, id):
    title = 'Projet'
    projet = Projet.objects.get(id=id)
    bailleurs = Partenaire.objects.filter(projet=projet)
    
    context = {
        'projet': projet,
        'title': title,
        'bailleurs':bailleurs,
    }
    return render(request, 'admin/projets.html', context)

def delete_projet(request, id):
    projet = get_object_or_404(Projet, id=id)

    projet.delete()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_projets')
    
def create_projet(request):
    title = 'Create'
    submitted = False
    
    if request.method == 'POST':
        form = ProjetForm(request.POST, request.FILES)
        
        if form.is_valid():
            projet = form.save(commit=False)
            projet.save()
            
            thumbnails = request.FILES.getlist('thumbnails')
            for thumbnail in thumbnails:
                ProjetImage.objects.create(projet=projet, image=thumbnail)
            
            submitted = True
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('admin_projets')
    
    else:
        form = ProjetForm()
    
    return render(request, 'admin/create.html', {'title': title, 'form': form, 'submitted': submitted})

def edit_projet(request, id):
    title = 'Edit'
    submitted = False
    projet = get_object_or_404(Projet, id=id)
    
    if request.method == 'POST':
        form = ProjetForm(request.POST, request.FILES, instance=projet)
        
        if form.is_valid():
            projet = form.save(commit=False)
            projet.save()
            
            thumbnails = request.FILES.getlist('thumbnails')
            for thumbnail in thumbnails:
                ProjetImage.objects.filter(projet=projet).delete()
                for thumbnail in thumbnails:
                    ProjetImage.objects.create(projet=projet, image=thumbnail)
            submitted = True
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('admin_projets')
    
    else:
        form = ProjetForm(instance=projet)
    
    return render(request, 'admin/create.html', {'title': title, 'form': form, 'submitted': submitted})

def add_projet(request, id, art):
    article = get_object_or_404(Article, id=id)
    projet = Projet.objects.get(id=art)
    article.add_projet(projet)
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('admin_article', id=id)
    
def get_reports(request):
    reports = Article.objects.filter(categories='Rapport')
    reports_data = list(reports.values())  
    return JsonResponse(reports_data, safe=False)

def delete_report(request, id):
    report = get_object_or_404(Article, id=id)
    report.delete()
    return redirect('home')

def add_bailleur(request):
    if request.method == 'POST':
        form = 'PartenaireForm(request.POST, request.FILES)'
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = 'PartenaireForm()'
    return render(request, 'add_bailleur.html', {'form': form})

def download_report(request, id):
    report = get_object_or_404(Article, id=id)
    if not report.document:
        raise Http404("Document not found")
    filepath = report.document.path
    filename = os.path.basename(filepath)
    mime_type, _ = mimetypes.guess_type(filepath)
    response = HttpResponse(open(filepath, 'rb'), content_type=mime_type)
    response['Content-Disposition'] = f"attachment; filename={filename}"
    return response

def delete_bailleur(request, id, bailleur_id):
    projet = get_object_or_404(Projet, id=id)
    bailleur = get_object_or_404(Partenaire, id=bailleur_id)
    projet.unlink_bailleur(bailleur)
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('projet' , id)

def newsletters(request):
    return render(request, 'admin/newsletter.html')

def create_donation(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        montant = request.POST.get('montant', None)

        if montant in [None, '']:
            montant = 0

        Donation.objects.create(nom=name, email=email, montant=montant)

        # If you want to return the PayPal button after creation
        return render(request, 'admin/success.html', {
            'name': name,
            'email': email,
            'montant': montant,
            'paypal_button': True
        })
        
def view_donations(request):
    title = 'Donations'
    donations = Donation.objects.all()
    return render(request, 'admin/donations.html', {'donations': donations, 'title': title})

def view_donation(request, id):
    title = 'Donation'
    donation = get_object_or_404(Donation, id=id)
    return render(request, 'admin/donations.html', {'donation': donation, 'title':title})

def validate_donation(request, id):
    donation = get_object_or_404(Donation, id=id)
    donation.valide = True
    donation.save()
    return redirect('donation', id=id)

def unvalidate_donation(request, id):
    donation = get_object_or_404(Donation, id=id)
    donation.valide = False
    donation.save()
    return redirect('donation', id=id)

def valide_donations(request):
    title = 'Donations'
    donations = Donation.objects.filter(valide=True)
    return render(request, 'admin/donations.html', {'donations': donations, 'title': title})

def unvalide_donations(request):
    title = 'Donations'
    donations = Donation.objects.filter(valide=False)
    return render(request, 'admin/donations.html', {'donations': donations, 'title': title})

def create_partenaire(request):
    title = 'Create'
    submitted = False
    
    if request.method == 'POST':
        form = PartenaireForm(request.POST, request.FILES)
        
        if form.is_valid():
            partenaire = form.save(commit=False)
            partenaire.save()
            
            submitted = True
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('home')
    
    else:
        form = PartenaireForm()
    
    return render(request, 'admin/bailleurs.html', {'title': title, 'form': form, 'submitted': submitted})

def edit_partenaire(request, id):
    title = 'Edit'
    submitted = False
    partenaire = get_object_or_404(Partenaire, id=id)
    
    if request.method == 'POST':
        form = PartenaireForm(request.POST, request.FILES, instance=partenaire)
        
        if form.is_valid():
            partenaire = form.save(commit=False)
            partenaire.save()
            
            submitted = True
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('home')
    
    else:
        form = PartenaireForm(instance=partenaire)
    
    return render(request, 'admin/bailleurs.html', {'title': title, 'form': form, 'submitted': submitted})

def partenaires(request):
    title = 'Bailleurs'
    bailleurs = Partenaire.objects.all()
    
    return render(request, 'admin/bailleurs.html', {'title': title, 'bailleurs': bailleurs})

def delete_partenaire(request, id):
    title = 'Delete'
    bailleur = get_object_or_404(Partenaire, id=id)
    bailleur.delete()
    
    next_url = request.GET.get('next', None)
    if next_url:
        return HttpResponseRedirect(next_url)
    else:
        return redirect('bailleurs')
    
    