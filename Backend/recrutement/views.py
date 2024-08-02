from django.conf import settings

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import JobOffer, JobSubmission
from .forms import JobOfferForm

from django.http import HttpResponseRedirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages
from django.core.mail import EmailMessage
import json

from datetime import datetime
from django.utils.timezone import make_aware

today = make_aware(datetime.today()) if settings.USE_TZ else datetime.today()

def job_offers(request):
    offers_list = JobOffer.objects.filter(categorie='Emploi').order_by('-dateEmission')  # Order by date descending
    paginator = Paginator(offers_list, 10)
    cat = 'Offre'
    
    page = request.GET.get('page')
    try:
        offers = paginator.page(page)
    except PageNotAnInteger:
        offers = paginator.page(1)
    except EmptyPage:
        offers = paginator.page(paginator.num_pages)
        
    title = 'Offres'
    context = {
        'offers': offers,
        'title': title,
        'cat': cat
    }
    return render(request, 'admin/job_offer.html', context)

def job_offer(request, id):
    offer = JobOffer.objects.get(id=id)
    quest = offer.questions
    questions = json.loads(quest)
    title = 'Offre'
    cat = 'Offre'
    candidatures = JobSubmission.objects.filter(jobOffer=offer)
    return render(request, 'admin/job_offer.html', {'offer': offer, 'title': title, 'cat': cat, 'candidatures': candidatures, 'questions': questions}) 

def archive_job_offer(request, id):
    offer = JobOffer.objects.get(id=id)
    offer.archived()
    offer.save()
    return redirect('admin_job_offer', id=id)

def job_submission_offer(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    submissions_list = JobSubmission.objects.filter(jobOffer=offer)
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 submissions per page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Candidatures'
    return render(request, 'admin/job_offer.html', {'submissions': submissions, 'title': title, 'offre': offer})

def job_submission_offer_accept(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    submissions_list = JobSubmission.objects.filter(jobOffer=offer).filter(status='Accepté')
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 submissions per page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Candidatures'
    return render(request, 'admin/job_offer.html', {'submissions': submissions, 'title': title, 'offre': offer})

def job_submission_offer_delete(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    submissions_list = JobSubmission.objects.filter(jobOffer=offer).filter(status='Refusé')
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 submissions per page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Candidatures'
    return render(request, 'admin/job_offer.html', {'submissions': submissions, 'title': title, 'offre': offer})

def job_submission_offer_attente(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    submissions_list = JobSubmission.objects.filter(jobOffer=offer).filter(status='En attente')
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 submissions per page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Candidatures'
    return render(request, 'admin/job_offer.html', {'submissions': submissions, 'title': title, 'offre': offer})

def job_submission(request, id):
    submission = get_object_or_404(JobSubmission, id=id)
    answer = json.loads(submission.answer)
    title = 'Candidature'
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title, 'answer': answer})

def accepter_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'Accepté'
    submission.save()
    answer = json.loads(submission.answer)
    title = f'Candidature'
    messages.success(request, 'La candidature a été acceptée')
    
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title, 'answer': answer})

def refuser_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'Refusé'
    submission.save()
    answer = json.loads(submission.answer)
    title = f'Candidature'
    messages.success(request, 'La candidature a été réfusée')
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title, 'answer': answer})

def mettre_en_attente_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'En attente'
    submission.save()
    answer = json.loads(submission.answer)
    title = f'Candidature'
    messages.success(request, 'La candidature a été mis en attente')
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title, 'answer': answer})

def job_offer_create(request):
    title = 'Create'
    cat = 'Offre'
    if request.method == 'POST':
        job_offer_form = JobOfferForm(request.POST, request.FILES)
        
        if job_offer_form.is_valid():
            # Récupérer les questions depuis le POST
            questions = request.POST.get('questions')
            job_offer = job_offer_form.save(commit=False)
            job_offer.questions = questions.replace('\\', '')
            job_offer.save()
            return redirect('admin_job_offers')
    else:
        job_offer_form = JobOfferForm()
        
    context = {
        'job_offer_form': job_offer_form,
        'title': title,
        'cat': cat,
    }
    return render(request, 'admin/job_offer_create.html', context)

def job_offer_update(request, id):
    title = 'Edit'
    cat = 'Offre'
    job_offer = get_object_or_404(JobOffer, id=id)
    questions = json.loads(job_offer.questions)
    if request.method == 'POST':
        form = JobOfferForm(request.POST, request.FILES, instance=job_offer)
        if form.is_valid():
            # Enregistrer les données de l'offre d'emploi
            updated_job_offer = form.save(commit=False)
            
            # Récupérer et mettre à jour les questions
            questions_json = request.POST.get('questions')
            updated_job_offer.questions = questions_json.replace('\\', '')
            
            updated_job_offer.save()
            return redirect('job_offer', id=updated_job_offer.id)
    else:
        form = JobOfferForm(instance=job_offer)
        
    context = {
        'form': form,
        'title': title,
        'job_offer': job_offer,
        'questions': questions,
        'cat': cat
    }
    
    return render(request, 'admin/job_offer_create.html', context)

def client_job_submission(request, id):
    title = 'Soumettre'
    job_offer = get_object_or_404(JobOffer, id=id)
    questions = json.loads(job_offer.questions)
    
    if request.method == 'POST':
        prenom = request.POST.get('prenom')
        nom = request.POST.get('nom')
        postnom = request.POST.get('postnom')
        email = request.POST.get('email')
        dateNaissance = request.POST.get('dateNaissance')
        pays = request.POST.get('pays')
        phone_number = request.POST.get('phone_number')
        adresse = request.POST.get('address')
        document = request.FILES.get('document', None)
        answers_json = request.POST.get('questions')
        answers = answers_json.replace('\\', '')
        
        sub = JobSubmission.objects.create(
            jobOffer=job_offer,
            prenom=prenom,
            nom=nom,
            postnom=postnom,
            email=email,
            dateNaissance=dateNaissance,
            pays=pays,
            phone_number=phone_number,
            document=document,
            answer=answers,
            adresse=adresse,
        )
        
        sub.save()
        
        subject = "Confirmation de réception de votre candidature"
        message = f"""
        <html>
        <head>
        </head>
        <body style="font-family: Arial, sans-serif; background-color: #f4f4f9; margin: 0; padding: 0; color: #333333;">
            <div style="width: 100%; padding: 20px; display: flex; justify-content: center;">
                <div style="background-color: #ffffff; border-radius: 10px; box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1); max-width: 600px; width: 100%; padding: 20px; margin: 20px; border: 1px solid #d3d3d3;">
                    <div style="font-size: 1.5em; color: #333333; text-align: center;">
                        🎉 Félicitation {prenom} 🎉
                    </div>
                    <div style="font-size: 1em; padding: 20px 0;">
                        <p style="margin: 10px 0;">Merci d'avoir soumis votre candidature pour le poste de <span style="color: #87CEEB;">{job_offer.poste}</span>. Nous avons bien reçu vos informations et nous les examinerons avec attention.</p>
                        <p style="margin: 10px 0;">Si votre profil correspond à nos attentes, nous vous contacterons dans les plus brefs délais.</p>
                        <p style="margin: 10px 0;">Vous pouvez suivre l'évolution de votre candidature en vous connectant à notre <span style="color: #000">newsletter</span> et ainsi recevoir toutes les informations.</p>
                        <p style="margin: 10px 0;">Cordialement,</p>
                        <p style="margin: 10px 0;">L'équipe de JSD Grands Lacs</p>
                    </div>
                    <div style="background-color: #3eb6ff; padding: 10px; border-top: 1px solid #dddddd; text-align: center; font-size: 0.9em; color: #000; border-radius: 0 0 10px 10px;">
                        <p style="margin: 5px 0;">Contactez-nous:</p>
                        <p style="margin: 5px 0;">Adresse: Bukavu, Sud-Kivu, RDC</p>
                        <p style="margin: 5px 0;">Téléphone: +243 991 539 692 ou +243 812 263 542</p>
                        <p style="margin: 5px 0;">Email: info@jsdgrandslacs.org</p>
                        <p style="margin: 5px 0;">Inscrivez-vous à notre <a href="https://www.jsdgrandslacs.org/newsletter" style="text-decoration: none; color: #000; background-color: #3eb6ff; padding: 4px">NEWSLETTER</a></p>
                    </div>
                </div>
            </div>
        </body>
        </html>

        """
        
        send_email(email, subject, message)
        
        messages.success(request, 'Votre candidature a été soumise avec succès.')
        return redirect(reverse('offre', args=[job_offer.id]))
    
    context = {
        'title': title,
        'offre': job_offer,
        'questions': questions,  # Convert questions to JSON string
    }
    return render(request, 'recrutement/submission.html', context)

def job_offer_delete(request, id):
    offer = JobOffer.objects.get(id=id)
    offer.delete()
    return redirect('job_offers')

def client_job_offers(request):

    offers_list = JobOffer.objects.filter(archive=False).filter(deadline__gte=today).filter(categorie='Emploi').order_by('deadline')
    paginator = Paginator(offers_list, 9)
    
    page = request.GET.get('page')
    try:
        offers = paginator.page(page)
    except PageNotAnInteger:
        offers = paginator.page(1)
    except EmptyPage:
        offers = paginator.page(paginator.num_pages)
        
    title = 'Offres'
    context = {
        'offers': offers,
        'title': title,
    }
    return render(request, 'recrutement/job_offer.html', context)

def client_job_offer(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    title = 'Offre'
    recent_offers = JobOffer.objects.filter(deadline__gte=today).exclude(id=id).order_by('deadline')[:3]
    context = {
        'offre': offer,
        'title': title,
        'recent_offers': recent_offers,
    }
    return render(request, 'recrutement/job_offer.html', context)

def job_offer_archive(request, id):
    offer = JobOffer.objects.get(id=id)
    offer.archived()
    offer.save()
    return redirect('admin_job_offer', id=id)

def send_email(email, subject, message):
    mail = EmailMessage(subject, message, from_email='newsletter@jsdgrandslacs.org', to=[email])
    mail.content_subtype = "html"  # Indique que le message est en HTML
    mail.send()
    
def volontaires(request):
    offers_list = JobOffer.objects.filter(categorie='Volontaire', archive=False).filter(deadline__gte=today).order_by('deadline')
    paginator = Paginator(offers_list, 9)
    
    page = request.GET.get('page')
    try:
        offers = paginator.page(page)
    except PageNotAnInteger:
        offers = paginator.page(1)
    except EmptyPage:
        offers = paginator.page(paginator.num_pages)
        
    title = 'Offres de Volontariat'
    context = {
        'offers': offers,
        'title': title,
    }
    return render(request, 'recrutement/volontaires.html', context)

def volontaire(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    title = 'Offre de Volontariat'
    recent_offers = JobOffer.objects.filter(categorie='Volontaire', deadline__gte=today).exclude(id=id).order_by('deadline')[:3]
    context = {
        'offre': offer,
        'title': title,
        'recent_offers': recent_offers,
    }
    return render(request, 'recrutement/volontaire.html', context)

def admin_volontaires(request):
    offers_list = JobOffer.objects.filter(categorie='Volontaire').order_by('-dateEmission')
    paginator = Paginator(offers_list, 10)
    cat = 'Volontaire'
    
    page = request.GET.get('page')
    try:
        offers = paginator.page(page)
    except PageNotAnInteger:
        offers = paginator.page(1)
    except EmptyPage:
        offers = paginator.page(paginator.num_pages)
        
    title = 'Offres'
    context = {
        'offers': offers,
        'title': title,
        'cat': cat
    }
    return render(request, 'admin/job_offer.html', context)

def admin_volontaire(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    cat = 'Volontaire'
    title = 'Offre'
    return render(request, 'admin/volontaire.html', {'offer': offer, 'title': title, 'cat': cat})

def volontaire_create(request):
    title = 'Create'
    cat = 'Volontaire'
    if request.method == 'POST':
        job_offer_form = JobOfferForm(request.POST, request.FILES)
        
        if job_offer_form.is_valid():
            job_offer = job_offer_form.save(commit=False)
            job_offer.categorie = 'Volontaire'
            questions = request.POST.get('questions')
            job_offer.questions = questions.replace('\\', '')
            job_offer.save()
            return redirect('admin_volontaires')
    else:
        job_offer_form = JobOfferForm()
        
    context = {
        'job_offer_form': job_offer_form,
        'title': title,
        'cat': cat
    }
    return render(request, 'admin/job_offer_create.html', context)

def volontaire_update(request, id):
    title = 'Edit'
    cat = 'Offre'
    job_offer = get_object_or_404(JobOffer, id=id)
    questions = json.loads(job_offer.questions)
    if request.method == 'POST':
        form = JobOfferForm(request.POST, request.FILES, instance=job_offer)
        if form.is_valid():
            # Enregistrer les données de l'offre d'emploi
            updated_job_offer = form.save(commit=False)
            questions_json = request.POST.get('questions')
            updated_job_offer.questions = questions_json.replace('\\', '')
            updated_job_offer.save()
            return redirect('admin_volontaire', id=updated_job_offer.id)
    else:
        form = JobOfferForm(instance=job_offer)
        
    context = {
        'form': form,
        'title': title,
        'job_offer': job_offer,
        'questions': questions,
        'cat': cat
    }
    
    return render(request, 'admin/job_offer_create.html', context)

def volontaires_submissions(request, id):
    offer = get_object_or_404(JobOffer, id=id, categorie='Volontaire')
    submissions_list = JobSubmission.objects.filter(jobOffer=offer)
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 soumissions par page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Soumissions pour l\'Offre de Volontariat'
    context = {
        'submissions': submissions,
        'title': title,
        'offer': offer,
    }
    return render(request, 'volontariat/volontaires_submissions.html', context)

def volontaires_submission(request, id):
    submission = get_object_or_404(JobSubmission, id=id)
    answer = json.loads(submission.answer)  # Si les réponses sont stockées en JSON
    
    title = 'Détails de la Soumission'
    context = {
        'submission': submission,
        'title': title,
        'answer': answer,
    }
    return render(request, 'volontariat/volontaires_submission_detail.html', context)

def volontaires_submissions_offer(request, id):
    offer = get_object_or_404(JobOffer, id=id, categorie='Volontaire')
    submissions_list = JobSubmission.objects.filter(jobOffer=offer)
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 soumissions par page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Soumissions pour l\'Offre de Volontariat'
    context = {
        'submissions': submissions,
        'title': title,
        'offer': offer,
    }
    return render(request, 'volontariat/volontaires_submissions.html', context)
