from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    

    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    age = models.SmallIntegerField()
    created = models.DateTimeField(auto_now_add=True)
    courses = models.ForeignKey(Course, on_delete=models.CASCADE, default=None)

    def __str__(self):
        return self.name
