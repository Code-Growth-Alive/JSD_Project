from django.urls import path
from . import views

urlpatterns = [
    path('job_offers/', views.job_offers, name='job_offers'),
    path('job_offers/<int:id>/', views.job_offer, name='job_offer'),
    path('job_submissions/<int:id>/', views.job_submission_offer, name='job_submission_offer'),
    path('job_submissions/<int:id>/', views.job_submission, name='job_submission'),
    path('job_submissions/<int:id>/accept/', views.accepter_candidature, name='accepter_candidature'),
    path('job_submissions/<int:id>/refuse/', views.refuser_candidature, name='refuser_candidature'),
    path('job_offers/create/', views.job_offer_create, name='job_offer_create'),
    path('job_offers/<int:id>/update/', views.job_offer_update, name='job_offer_update'),
    path('job_submissions/create/', views.job_submission_create, name='job_submission_create'),
    path('job_submissions/<int:id>/update/', views.job_submission_update, name='job_submission_update'),
]
