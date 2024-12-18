from django.urls import path, include
from .views import *
from recrutement.views import *
from dashboard.views import create_donation

urlpatterns = [
    path('articles/', articles, name='articles'),
    path('article/<int:id>/', article, name='article'),
    path('article/<int:id>/like/', like_article, name='like_article'),
    path('article/<int:id>/comment/', add_comment, name='add_comment'),
    path('articles/category/<str:category>/', articles_categories, name='articles_categories'),
    path('maintenance/', maintenance, name='maintenance'),
    path('search', search_articles, name='search_articles'),
    path('concerne/', concerne, name='concerne'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
    path('projet/<int:id>', projet, name='projet'),
    path('projets/', projets, name='projets'),
    path('offres/', client_job_offers, name='offres'),
    path('appel_offres/', client_job_offers_appel, name='appel_offres'),
    path('offre/<int:id>', client_job_offer, name='offre'),
    path('submit/<int:id>', client_job_submission, name='job_submit'),
    path('team/', team_client, name='team'),
    path('testimonies/', testimonies, name='testimonies'),
    path('add_testimony/', add_testimony, name='add_testimony'),
    path('donation/create/', create_donation, name='create_donation'),
]
