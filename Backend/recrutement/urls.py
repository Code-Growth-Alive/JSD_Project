from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_offers, name='job_offers'),
    path('<int:id>/', views.job_offer, name='job_offer'),
    path('job_submissions/<int:id>/', views.job_submission_offer, name='job_submission_offer'),
    path('job_submission/<int:id>/', views.job_submission, name='job_submission'),
    path('job_submission/create/', views.job_submission_create, name='job_submission_create'),
]
