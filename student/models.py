from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

# Create your models here.
class Student(models.Model):

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.IntegerField()
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(13), MaxValueValidator(30)],
    )
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    password = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username