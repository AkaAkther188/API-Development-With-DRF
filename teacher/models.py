from django.db import models

# Create your models here.
class Teacher(models.Model):
    teacher_ID = models.CharField(max_length=20)
    name = models.CharField(max_length=50)
    department = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name




