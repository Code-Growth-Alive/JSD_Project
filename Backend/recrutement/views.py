from django.shortcuts import render
from django.http import JsonResponse
from django.core.files.storage import FileSystemStorage
from django.core.mail import send_mail
from .models import JobOffer, JobSubmission

def job_offers(request):
    offers = JobOffer.objects.all()
    title = 'Offres d\'emploi'
    return render(request, 'recrutement/job_offer.html', {'offers': offers, 'title': title})

def job_offer(request, id):
    offer = JobOffer.objects.get(id=id)
    title = f'Offre d\'emploi'
    return render(request, 'recrutement/job_offer.html', {'offer': offer, 'title': title}) 

def job_submission_offer(request, id):
    offer = JobOffer.objects.get(id=id)
    submissions = JobSubmission.objects.filter(jobOffer=offer)
    title = f'Candidatures'
    return render(request, 'recrutement/job_submission.html', {'submissions': submissions, 'title': title})

def job_submission(request, id):
    submission = JobSubmission.objects.get(id=id)
    title = f'Candidature'
    return render(request, 'recrutement/job_submission.html', {'submission': submission, 'title': title})

def accepter_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'En attente'
    submission.save()
    title = f'Candidature'
    return render(request, 'recrutement/job_submission.html', {'submission': submission, 'title': title})

def refuser_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'Refusé'
    submission.save()
    title = f'Candidature'
    return render(request, 'recrutement/job_submission.html', {'submission': submission, 'title': title})

