

from django.urls import path
from . import views  # On importe les vues depuis le fichier views.py

urlpatterns = [
    path('', views.index, name='index'),  #  la route principale 'index'
]