from rest_framework import serializers
from .models import ArticleBlog, Categorie, Like, ContactMessage
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """ Serializer pour l'inscription des utilisateurs. """
    password2 = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password": "Les mots de passe ne correspondent pas."})
        return data

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = ['id', 'name', 'titre', 'contenu', 'active']


class ArticleBlogSerializer(serializers.ModelSerializer):
    
    user_info = UserSerializer(source='user', read_only=True)
    categori_info = CategorieSerializer(source='categori', read_only=True)

    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True)
    categori = serializers.PrimaryKeyRelatedField(queryset=Categorie.objects.all(), write_only=True)

    image = serializers.ImageField(required=False)

    class Meta:
        model = ArticleBlog
        fields = [
            'id',
            'titre',
            'contenu',
            'image',
            'date_creation',
            'date_publication',
            'publier',
            'user',          
            'user_info',     
            'categori',
            'categori_info'
        ]
       


class LikeSerializer(serializers.ModelSerializer):
  
    user_info = UserSerializer(source='user_like', read_only=True)

    class Meta:
        model = Like
    
        fields = ['id', 'oeuvre', 'user_info', 'date_de_creation']
        read_only_fields = ['oeuvre', 'user_info', 'date_de_creation']


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'

