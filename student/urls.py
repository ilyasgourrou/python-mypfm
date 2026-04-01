# student/urls.py
from django.urls import path
from . import views  # import des vues définies dans views.py

urlpatterns = [
    path('', views.student_list, name='student_list'),  # Afficher la liste des étudiants
    path('add/', views.add_student, name='add_student'),  # Ajouter un étudiant
     path('edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('view/<int:student_id>/', views.view_student, name='view_student'),
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),
]