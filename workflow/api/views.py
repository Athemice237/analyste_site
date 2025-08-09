from rest_framework import viewsets, generics, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.views import APIView
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ValidationError
from .models import ArticleBlog, Categorie, Like, ContactMessage
from .serializers import ArticleBlogSerializer, CategorieSerializer, LikeSerializer, UserRegistrationSerializer, ContactMessageSerializer



class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer


class ArticleBlogViewSet(viewsets.ModelViewSet):
    serializer_class = ArticleBlogSerializer

    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):

        if self.request.query_params.get('my_articles') == 'true' and self.request.user.is_authenticated:
            return ArticleBlog.objects.filter(user=self.request.user).order_by('-date_creation')
        
       
        return ArticleBlog.objects.all().order_by('-date_creation')


    def perform_create(self, serializer):
        """ Enregistre l'article en associant l'utilisateur connecté. """
        serializer.save(user=self.request.user)



class CategorieViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]  
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer



class LikeCreateDestroyView(generics.CreateAPIView, generics.DestroyAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [IsAuthenticated] 

    """ Vue pour créer et supprimer des likes sur les articles. Nécessite une authentification JWT."""
    def create(self, request, *args, **kwargs):
        article_id = self.kwargs.get('pk')
        article = get_object_or_404(ArticleBlog, pk=article_id)

        """ Vérifie si l'utilisateur authentifié a déjà aimé cet article """
        if Like.objects.filter(article=article, user_like=self.request.user).exists():
            raise ValidationError('Vous avez déjà aimé cet article.')

        
        Like.objects.create(article=article, user_like=self.request.user)
        
        return Response({'detail': 'Like ajouté avec succès.'}, status=status.HTTP_201_CREATED)

    """ Supprime le like de l'utilisateur authentifié sur un article spécifique."""
    def destroy(self, request, *args, **kwargs):
        article_id = self.kwargs.get('pk')
        article = get_object_or_404(ArticleBlog, pk=article_id)

        try:
           
            like = Like.objects.get(article=article, user_like=self.request.user)
            like.delete()
            return Response({'detail': 'Like supprimé avec succès.'}, status=status.HTTP_204_NO_CONTENT)
        except Like.DoesNotExist:
            raise ValidationError("Vous n'avez pas aimé cet article, ou le like n'existe pas.")





class UserInfoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
        })

class ContactMessageCreateView(generics.CreateAPIView):
    """ Vue pour créer un message de contact. N'est pas protégée par JWT."""
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
   


class ContactMessageListView(generics.ListAPIView):
    """ Vue pour lister les messages de contact. Nécessite une authentification JWT."""
    queryset = ContactMessage.objects.all().order_by('-date_sent')
    serializer_class = ContactMessageSerializer
    permission_classes = [IsAuthenticated]

class ArticleCreateView(generics.CreateAPIView):
    """
    Vue pour créer un article. Nécessite une authentification JWT.
    L'utilisateur est automatiquement attribué à l'article.
    """
    queryset = ArticleBlog.objects.all()
    serializer_class = ArticleBlogSerializer
    permission_classes = [IsAuthenticated] 

    def perform_create(self, serializer):
        """ enregistre l'article en associant l'utilisateur connecté. """
        serializer.save(user=self.request.user)