# home_auth/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import CustomUser
from django.contrib.auth.decorators import login_required

def signup_view(request):
    """Vue d'inscription"""
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')  # student, teacher ou admin
        
        # Validation des champs
        if not first_name or not last_name or not email or not password:
            messages.error(request, 'All fields are required!')
            return render(request, 'home_auth/signup.html')
        
        # Vérifier si le mot de passe correspond
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'home_auth/signup.html')
        
        # Vérifier si l'email existe déjà
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'home_auth/signup.html')
        
        # Créer l'utilisateur
        try:
            user = CustomUser.objects.create_user(
                username=email,  # Utiliser l'email comme username
                email=email,
                first_name=first_name,
                last_name=last_name,
                password=password,
            )
            
            # Assigner le rôle
            if role == 'student':
                user.is_student = True
                user.is_teacher = False
                user.is_admin = False
            elif role == 'teacher':
                user.is_student = False
                user.is_teacher = True
                user.is_admin = False
            elif role == 'admin':
                user.is_student = False
                user.is_teacher = False
                user.is_admin = True
            else:
                user.is_student = True  # Rôle par défaut
            
            user.save()
            
            # Connecter l'utilisateur automatiquement après inscription
            login(request, user)
            messages.success(request, f'Welcome {first_name}! Your account has been created successfully.')
            
            # Redirection selon le rôle
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            else:
                return redirect('student_dashboard')
                
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return render(request, 'home_auth/signup.html')
    
    return render(request, 'home_auth/signup.html')


def login_view(request):
    """Vue de connexion"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if not email or not password:
            messages.error(request, 'Email and password are required!')
            return render(request, 'home_auth/login.html')
        
        # Authentifier avec l'email (qui est aussi le username)
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            
            # Redirection selon le rôle
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            elif user.is_student:
                return redirect('student_dashboard')
            else:
                # Rôle par défaut
                return redirect('student_list')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
    
    return render(request, 'home_auth/login.html')


def logout_view(request):
    """Vue de déconnexion"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import CustomUser
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')
        
        if not first_name or not last_name or not email or not password:
            messages.error(request, 'All fields are required!')
            return render(request, 'authentication/register.html')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'authentication/register.html')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'authentication/register.html')
        
        try:
            user = CustomUser.objects.create_user(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                password=password,
            )
            
            if role == 'student':
                user.is_student = True
                user.is_teacher = False
                user.is_admin = False
            elif role == 'teacher':
                user.is_student = False
                user.is_teacher = True
                user.is_admin = False
            elif role == 'admin':
                user.is_student = False
                user.is_teacher = False
                user.is_admin = True
            else:
                user.is_student = True
            
            user.save()
            
            login(request, user)
            messages.success(request, f'Welcome {first_name}! Your account has been created successfully.')
            
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            else:
                return redirect('student_dashboard')
                
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return render(request, 'authentication/register.html')
    
    return render(request, 'authentication/register.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if not email or not password:
            messages.error(request, 'Email and password are required!')
            return render(request, 'authentication/login.html')
        
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_teacher:
                return redirect('teacher_dashboard')
            elif user.is_student:
                return redirect('student_dashboard')
            else:
                return redirect('student_list')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
    
    return render(request, 'authentication/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = CustomUser.objects.get(email=email)
            messages.success(request, 'Password reset link has been sent to your email.')
            return redirect('login')
        except CustomUser.DoesNotExist:
            messages.error(request, 'Email not found.')
    
    return render(request, 'authentication/forgot-password.html')

def reset_password_view(request, token=None):
    if request.method == 'POST':
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'authentication/reset_password.html')
        
        messages.success(request, 'Password has been reset successfully.')
        return redirect('login')
    
    return render(request, 'authentication/reset_password.html')

@login_required
def admin_dashboard(request):
    students_count = CustomUser.objects.filter(is_student=True).count()
    teachers_count = CustomUser.objects.filter(is_teacher=True).count()
    admins_count = CustomUser.objects.filter(is_admin=True).count()
    
    context = {
        'students_count': students_count,
        'teachers_count': teachers_count,
        'admins_count': admins_count,
        'user': request.user,
    }
    return render(request, 'home_auth/dashboards/admin_dashboard.html', context)

@login_required
def teacher_dashboard(request):
    context = {
        'user': request.user,
    }
    return render(request, 'home_auth/dashboards/teacher_dashboard.html', context)

@login_required
def student_dashboard(request):
    context = {
        'user': request.user,
    }
    return render(request, 'home_auth/dashboards/student_dashboard.html', context)
