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

def job_offer_create(request):
    if request.method == 'POST':
        form = JobOfferForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job_offer_list')  # Redirect to a list view or any other page
    else:
        form = JobOfferForm()
    return render(request, 'job_offer_form.html', {'form': form})

def job_offer_update(request, pk):
    job_offer = get_object_or_404(JobOffer, pk=pk)
    if request.method == 'POST':
        form = JobOfferForm(request.POST, request.FILES, instance=job_offer)
        if form.is_valid():
            form.save()
            return redirect('job_offer_detail', pk=job_offer.pk)  # Redirect to a detail view or any other page
    else:
        form = JobOfferForm(instance=job_offer)
    return render(request, 'job_offer_form.html', {'form': form})

def job_submission_create(request):
    if request.method == 'POST':
        form = JobSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job_submission_list')  # Redirect to a list view or any other page
    else:
        form = JobSubmissionForm()
    return render(request, 'job_submission_form.html', {'form': form})

def job_submission_update(request, pk):
    job_submission = get_object_or_404(JobSubmission, pk=pk)
    if request.method == 'POST':
        form = JobSubmissionForm(request.POST, request.FILES, instance=job_submission)
        if form.is_valid():
            form.save()
            return redirect('job_submission_detail', pk=job_submission.pk)  # Redirect to a detail view or any other page
    else:
        form = JobSubmissionForm(instance=job_submission)
    return render(request, 'job_submission_form.html', {'form': form})
