from django.urls import path, include
from .views import *
from recrutement.views import *
from user.views import *

urlpatterns = [
    path('', admin_view, name='admin'),
    # articles
    path('blog/', admin_blog_view, name='admin_blog'),
    path('articles_categories/<str:category>/', admin_articles_categories, name='admin_articles_categories'),
    path('edit_article/<int:id>', edit_article, name='edit_article'),
    path('delete_article/<int:id>/', delete_article, name='delete_article'),
    path('create_article/', create_article, name='create_article'),
    path('article/<int:id>/', admin_article, name='admin_article'),
    path('search/', search_articles, name='search_articles'),
    path('archiver_article/<int:id>', archiver_article, name='archiver_article'),
    path('terminer_article/<int:id>', terminer_article, name='terminer_article'),
    path('brouillon_article/<int:id>', brouillon_article, name='brouillon_article'),
    path('add_projet/<int:id>/<int:art>', add_projet, name='add_projet'),
    # projets
    path('projet/<int:id>/', admin_projet, name='admin_projet'),
    path('create_projet/', create_projet, name='create_projet'),
    path('edit_projet/<int:id>', edit_projet, name='edit_projet'),
    path('delete_projet/<int:id>/', delete_projet, name='delete_projet'),
    path('projets/', admin_projets, name='admin_projets'),
    # path'add_report/', add_report, name='add_report',
    path('delete_report/<int:id>/', delete_report, name='delete_report'),
    path('add_bailleur/', add_bailleur, name='add_bailleur'),
    path('download_report/<int:id>/', download_report, name='download_report'),
    path('delete_bailleur/<int:id>/<int:bailleur_id>/', delete_bailleur, name='delete_bailleur'),
    path('get_reports/', get_reports, name='get_reports'),
    # job submission
    path('job_submissions/<int:id>/', job_submission_offer, name='admin_job_submission_offer'),
    path('job_submission/<int:id>/', job_submission, name='admin_job_submission'),
    path('job_submission/<int:id>/accept/', accepter_candidature, name='accepter_candidature'),
    path('job_submission/<int:id>/refuse/', refuser_candidature, name='refuser_candidature'),
    path('job_submission/<int:id>/waiting/', mettre_en_attente_candidature, name='attente_candidature'),
    path('job_submissions/accept/<int:id>/', job_submission_offer_accept, name='accept_submissions'),
    path('job_submissions/refuse/<int:id>/', job_submission_offer_attente, name='attente_submissions'),
    path('job_submissions/waiting/<int:id>/', job_submission_offer_delete, name='refuse_submissions'),
    # job offers
    path('job_offer/create/', job_offer_create, name='create_offer'),
    path('job_offer/<int:id>/update/', job_offer_update, name='job_offer_update'),
    path('job_offer/delete/<int:id>/', job_offer_delete, name='job_offer_delete'),
    path('job_offer/achived/<int:id>/', job_offer_archive, name='job_offer_archive'),
    path('job_offers', job_offers, name='admin_job_offers'),
    path('job_offer/<int:id>/', job_offer, name='admin_job_offer'),
    # volontaires
    path('volontaire/<int:id>/', admin_volontaire, name='admin_volontaire'),
    path('volontaires/', admin_volontaires, name='admin_volontaires'),
    path('volontaire/create/', volontaire_create, name='create_volontaire'),
    path('volontaire/<int:id>/update/', volontaire_update, name='edit_volontaire'),
    path('volontaire/<int:id>/delete/', volontaire_delete, name='delete_volontaire'),
    path('volontaire/<int:id>/archive/', archive_volontaire, name='archive_volontaire'),
    # newsletter
    path('newsletter/', newsletters, name='newsletters'),
    # donations
    path('donations/', view_donations, name='donations'),
    path('donation/<int:id>/', view_donation, name='donation'),
    path('donation/create/', create_donation, name='create_donation'),
    path('donation/<int:id>/validate/', validate_donation, name='validate_donation'),
    path('donation/<int:id>/unvalidate/', unvalidate_donation, name='unvalidate_donation'),
    path('donations/validate/', valide_donations, name='validate_donations'),
    path('donations/unvalidate/', unvalide_donations, name='unvalidate_donations'),
    # users
    path('users/', admin_users, name='admin_users'),
    path('user/<int:id>/', admin_user, name='admin_user'),
    path('user/create/', create_user, name='create_user'),
    path('user/<int:id>/update/', update, name='update_user'),
    path('user/<int:id>/delete/', delete_user, name='delete_user'),
    path('user/change_password/', change_password, name='change_password'),
    # testimonies
    path('testimonies/', testimonies, name='admin_testimonies'),
    path('testimony/<int:id>/', testimony, name='admin_testimony'),
    path('testimony/create/', create_testimony, name='create_testimony'),
    path('testimony/validate/<int:id>/', validate_testimony, name='validate_testimony'),
    path('testimony/unvalidate/<int:id>/', unvalidate_testimony, name='unvalidate_testimony'),
    path('testimony/delete/<int:id>/', delete_testimony, name='delete_testimony'),
    # bailleurs
    path('bailleurs/', partenaires, name='admin_partenaires'),
    path('bailleur/create/', create_partenaire, name='create_partenaire'),
    path('bailleur/delete/<int:id>/', delete_bailleur, name='delete_partenaire'),
    path('bailleur/edit/<int:id>/', edit_partenaire, name='edit_partenaire'),
    # commentaires
    path('comment/activer/<int:id>/', activer_comment, name='activer_comment'),
    path('comment/desactiver/<int:id>/', desactiver_comment, name='desactiver_comment'),
]