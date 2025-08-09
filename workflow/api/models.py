from django.db import models

# Create your models here.
from django.contrib.auth.models import User 


class ArticleBlog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles', null=True, blank=True)
    categori = models.ForeignKey('Categorie', on_delete=models.CASCADE, related_name='articles', null=True, blank=True)
    titre = models.CharField(max_length=100, unique=True)
    contenu = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True) 
    date_creation = models.DateTimeField(auto_now_add=True)
    date_publication = models.DateTimeField(null=True, blank=True)
    publier = models.BooleanField(default=False)

    def __str__(self):
        return self.titre

    class Meta:
        ordering = ['-date_publication']


class  Categorie(models.Model):
    name = models.CharField(max_length=100)
    titre = models.CharField(max_length=100)
    contenu = models.TextField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_publication = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Like(models.Model):
    oeuvre = models.ForeignKey(ArticleBlog, on_delete=models.CASCADE, related_name='like')
    user_like = models.ForeignKey(User, on_delete=models.CASCADE, related_name='like_user')
    date_de_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('oeuvre', 'user_like')
    
    def __str__(self):
        return f'{self.user_like.username} aime {self.oeuvre.titre}'


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name