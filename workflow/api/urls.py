from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import  UserInfoView # ⬅️ 
from .views import LikeCreateDestroyView, RegisterView, ContactMessageCreateView,  ContactMessageListView, ArticleCreateView


urlpatterns = [

   path('user/me/', UserInfoView.as_view(), name='user-info'), 
   path('api/register/', RegisterView.as_view(), name='register'),
    path('contact/', ContactMessageCreateView.as_view(), name='contact-create'),
    path('messages/', ContactMessageListView.as_view(), name='message-list'),
    path('articles/', ArticleCreateView.as_view(), name='create-article'),


]
