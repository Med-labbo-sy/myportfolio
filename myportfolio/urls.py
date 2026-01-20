from django.urls import path
from .import views

urlpatterns = [
    path('', views.Accueil, name='Accueil'),
    path('Apropos/', views.Apropos, name='Apropos'),
    path('Competences/', views.Competences, name='Competences'),
    path('Projets/', views.Projets, name='Projets'),
    path('Contact/', views.Contact, name='Contact'),
]