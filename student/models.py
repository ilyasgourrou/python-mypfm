# student/models.py
from django.db import models

# Modèle Parent : informations sur les parents d'un étudiant
class Parent(models.Model):
    father_name = models.CharField(max_length=100, blank=True, null=True)
    father_occupation = models.CharField(max_length=100, blank=True, null=True)
    father_mobile = models.CharField(max_length=15, blank=True, null=True)
    father_email = models.EmailField(max_length=100, blank=True, null=True)
    mother_name = models.CharField(max_length=100, blank=True, null=True)
    mother_occupation = models.CharField(max_length=100, blank=True, null=True)
    mother_mobile = models.CharField(max_length=15, blank=True, null=True)
    mother_email = models.EmailField(max_length=100, blank=True, null=True)
    present_address = models.TextField(blank=True, null=True)
    permanent_address = models.TextField(blank=True, null=True)
    
    # Champs automatiques pour le suivi
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        if self.father_name and self.mother_name:
            return f'{self.father_name} & {self.mother_name}'
        elif self.father_name:
            return f'{self.father_name}'
        elif self.mother_name:
            return f'{self.mother_name}'
        return f'Parent #{self.id}'

    class Meta:
        verbose_name = 'Parent'
        verbose_name_plural = 'Parents'


# Modèle Student : informations sur l'étudiant
class Student(models.Model):
    # Choices pour le genre
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    date_of_birth = models.DateField()
    student_class = models.CharField(max_length=50)
    joining_date = models.DateField()
    mobile_number = models.CharField(max_length=15)
    admission_number = models.CharField(max_length=20, unique=True)
    section = models.CharField(max_length=10, blank=True)
    student_image = models.ImageField(upload_to='students/', blank=True, null=True)
    
    # Relation avec le modèle Parent
    parent = models.OneToOneField(Parent, on_delete=models.CASCADE, related_name='student')
    
    # Champs automatiques pour le suivi
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    
    # Propriété pour obtenir le nom complet
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    # Propriété pour obtenir l'âge
    @property
    def age(self):
        from datetime import date
        today = date.today()
        age = today.year - self.date_of_birth.year
        if today.month < self.date_of_birth.month or (today.month == self.date_of_birth.month and today.day < self.date_of_birth.day):
            age -= 1
        return age

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"
    
    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
        ordering = ['first_name', 'last_name']