from django.contrib import admin
from .models import Article, Comment, ArticleImage, Partenaire, Projet, ProjetImage, Donation
from django_summernote.admin import SummernoteModelAdmin

class PostAdmin(SummernoteModelAdmin):
    summernote_fields = ('content',)

admin.site.register(Article, PostAdmin)

admin.site.site_header = "Backend Administration for HCM"

admin.site.site_title = "HCM Admin Portal"

admin.site.index_title = "Welcome to HCM Admin Portal"

admin.site.register(Comment)

admin.site.register(ArticleImage)

admin.site.register(Partenaire)

admin.site.register(Projet)

admin.site.register(ProjetImage)

admin.site.register(Donation)