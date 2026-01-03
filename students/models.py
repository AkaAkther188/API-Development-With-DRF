from django.db import models
# Create your models here.

class Student(models.Model):
    studentId = models.CharField(max_length=20)
    name = models.CharField(max_length=50)
    course = models.CharField(max_length=100)
    
    
    def __str__(self):
        return self.name