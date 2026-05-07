from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    details = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Students Informations"


class Employee(models.Model):
    employee_name = models.CharField(max_length = 50)
    employee_age = models.IntegerField()
    employee_salary = models.IntegerField()
    employee_details = models.TextField()
    employee_update = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.employee_name
    class Meta:
        verbose_name_plural = "Employee Informations"