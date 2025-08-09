from django.contrib import admin

from .models import Categorie, ArticleBlog, Like, ContactMessage
# Register your models here.
admin.site.register(Categorie)
admin.site.register(ArticleBlog)
admin.site.register(Like)
admin.site.register(ContactMessage)