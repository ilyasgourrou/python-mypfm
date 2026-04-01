# student/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, Parent

# Vue pour afficher la liste des étudiants
def student_list(request):
    students = Student.objects.all()  # Récupérer tous les étudiants de la base de données
    return render(request, 'students/students.html', {'students': students})

# Vue pour ajouter un étudiant
def add_student(request):
    if request.method == 'POST':
        # 📌 Données de l'étudiant
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        admission_number = request.POST.get('admission_number')
        section = request.POST.get('section')
        student_image = request.FILES.get('student_image')

        # 📌 Données du père
        father_name = request.POST.get('father_name')
        father_occupation = request.POST.get('father_occupation')
        father_mobile = request.POST.get('father_mobile')
        father_email = request.POST.get('father_email')

        # 📌 Données de la mère
        mother_name = request.POST.get('mother_name')
        mother_occupation = request.POST.get('mother_occupation')
        mother_mobile = request.POST.get('mother_mobile')
        mother_email = request.POST.get('mother_email')

        # 📌 Adresses
        present_address = request.POST.get('present_address')
        permanent_address = request.POST.get('permanent_address')

        # Validation de base
        if not first_name or not last_name:
            messages.error(request, 'Le prénom et le nom sont obligatoires !')
            return render(request, 'students/add-student.html')

        # 1️⃣ Créer le parent
        parent = Parent.objects.create(
            father_name=father_name,
            father_occupation=father_occupation,
            father_mobile=father_mobile,
            father_email=father_email,
            mother_name=mother_name,
            mother_occupation=mother_occupation,
            mother_mobile=mother_mobile,
            mother_email=mother_email,
            present_address=present_address,
            permanent_address=permanent_address
        )

        # 2️⃣ Créer l'étudiant lié au parent
        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            student_id=student_id,
            gender=gender,
            date_of_birth=date_of_birth,
            student_class=student_class,
            joining_date=joining_date,
            mobile_number=mobile_number,
            admission_number=admission_number,
            section=section,
            student_image=student_image,
            parent=parent
        )

        messages.success(request, 'Étudiant ajouté avec succès !')
        return redirect('student_list')

    return render(request, 'students/add-student.html')

# Vue pour modifier un étudiant
def edit_student(request, student_id):
    """Modifie les informations d'un étudiant"""
    student = get_object_or_404(Student, id=student_id)
    
    if request.method == 'POST':
        # 📌 Mettre à jour les données de l'étudiant
        student.first_name = request.POST.get('first_name', student.first_name)
        student.last_name = request.POST.get('last_name', student.last_name)
        student.student_id = request.POST.get('student_id', student.student_id)
        student.gender = request.POST.get('gender', student.gender)
        student.date_of_birth = request.POST.get('date_of_birth', student.date_of_birth)
        student.student_class = request.POST.get('student_class', student.student_class)
        student.joining_date = request.POST.get('joining_date', student.joining_date)
        student.mobile_number = request.POST.get('mobile_number', student.mobile_number)
        student.admission_number = request.POST.get('admission_number', student.admission_number)
        student.section = request.POST.get('section', student.section)
        
        # Mise à jour de l'image si fournie
        if request.FILES.get('student_image'):
            student.student_image = request.FILES.get('student_image')
        
        student.save()
        
        # 📌 Mettre à jour les données du parent
        parent = student.parent
        parent.father_name = request.POST.get('father_name', parent.father_name)
        parent.father_occupation = request.POST.get('father_occupation', parent.father_occupation)
        parent.father_mobile = request.POST.get('father_mobile', parent.father_mobile)
        parent.father_email = request.POST.get('father_email', parent.father_email)
        parent.mother_name = request.POST.get('mother_name', parent.mother_name)
        parent.mother_occupation = request.POST.get('mother_occupation', parent.mother_occupation)
        parent.mother_mobile = request.POST.get('mother_mobile', parent.mother_mobile)
        parent.mother_email = request.POST.get('mother_email', parent.mother_email)
        parent.present_address = request.POST.get('present_address', parent.present_address)
        parent.permanent_address = request.POST.get('permanent_address', parent.permanent_address)
        parent.save()
        
        messages.success(request, 'Étudiant modifié avec succès !')
        return redirect('student_list')
    
    # Pour l'affichage du formulaire d'édition
    context = {
        'student': student,
        'parent': student.parent
    }
    return render(request, 'students/edit-student.html', context)

# Vue pour afficher les détails d'un étudiant
def view_student(request, student_id):
    """Affiche les détails d'un étudiant"""
    student = get_object_or_404(Student, id=student_id)
    context = {
        'student': student,
        'parent': student.parent
    }
    return render(request, 'students/detail-student.html', context)

# Vue pour supprimer un étudiant
def delete_student(request, student_id):
    """Supprime un étudiant"""
    student = get_object_or_404(Student, id=student_id)
    
    if request.method == 'POST':
        # Supprimer l'étudiant (le parent sera également supprimé à cause de on_delete=CASCADE)
        student.delete()
        messages.success(request, 'Étudiant supprimé avec succès !')
        return redirect('student_list')
    
    # Pour l'affichage de la confirmation de suppression
    return render(request, 'students/confirm-delete.html', {'student': student})