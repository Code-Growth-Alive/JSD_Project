from django.shortcuts import render, redirect, get_object_or_404
from .models import JobOffer, JobSubmission
from .forms import JobOfferForm, JobSubmissionForm, QuestionForm

from django.http import HttpResponseRedirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

def job_offers(request):
    offers_list = JobOffer.objects.order_by('-dateEmission')  # Order by date descending
    paginator = Paginator(offers_list, 10)
    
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
    return render(request, 'admin/job_offer.html', context)

def job_offer(request, id):
    offer = JobOffer.objects.get(id=id)
    title = 'Offre'
    candidatures = JobSubmission.objects.filter(jobOffer=offer)
    return render(request, 'admin/job_offer.html', {'offer': offer, 'title': title, 'candidatures': candidatures}) 

def job_submission_offer(request, id):
    offer = get_object_or_404(JobOffer, id=id)
    submissions_list = JobSubmission.objects.filter(jobOffer=offer)
    
    # Pagination
    paginator = Paginator(submissions_list, 10)  # 10 submissions per page
    page_number = request.GET.get('page')
    submissions = paginator.get_page(page_number)
    
    title = 'Candidatures'
    return render(request, 'admin/job_offer.html', {'submissions': submissions, 'title': title, 'offre': offer})

def job_submission(request, id):
    submission = get_object_or_404(JobSubmission, id=id)
    title = 'Candidature'
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title})

def accepter_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'Accepté'
    submission.save()
    title = f'Candidature'
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title})

def refuser_candidature(request, id):
    submission = JobSubmission.objects.get(id=id)
    submission.status = 'Refusé'
    submission.save()
    title = f'Candidature'
    return render(request, 'admin/job_offer.html', {'submission': submission, 'title': title})

def job_offer_create(request):
    title = 'Create'
    if request.method == 'POST':
        job_offer_form = JobOfferForm(request.POST, request.FILES)
        question_form = QuestionForm(request.POST)
        
        if job_offer_form.is_valid() and question_form.is_valid():
            # Process the job offer form data
            job_offer = job_offer_form.save(commit=False)
            job_offer.questions = json.dumps(question_form.cleaned_data)  # Save questions as JSON string
            job_offer.save()

            # Redirect to a success page, or do something else
            return redirect('success_url_name')
    else:
        job_offer_form = JobOfferForm()
        question_form = QuestionForm()
        
    context = {
        'job_offer_form': job_offer_form,
        'question_form': question_form,
        'title': title,
    }
    return render(request, 'admin/job_offer_create.html', context)

def job_offer_update(request, id):
    title = 'Edit'
    job_offer = get_object_or_404(JobOffer, id=id)
    if request.method == 'POST':
        form = JobOfferForm(request.POST, request.FILES, instance=job_offer)
        if form.is_valid():
            form.save()
            return redirect('job_offer', id=job_offer.id)  
    else:
        form = JobOfferForm(instance=job_offer)
    return render(request, 'admin/job_offer_create.html', {'form': form, 'title': title})

def job_submission_create(request):
    title = 'Submit'
    if request.method == 'POST':
        form = JobSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job_submissions')  
        form = JobSubmissionForm()
    return render(request, 'admin/job_offer_create.html', {'form': form, 'title': title})

def job_offer_delete(request, id):
    offer = JobOffer.objects.get(id=id)
    offer.delete()
    return redirect('job_offers')