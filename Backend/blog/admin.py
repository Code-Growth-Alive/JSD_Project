from django.contrib import admin
from .models import Article, Comment

admin.site.site_header = "Backend Administration for HCM"

admin.site.site_title = "HCM Admin Portal"

admin.site.index_title = "Welcome to HCM Admin Portal"

admin.site.register(Article)
admin.site.register(Comment)