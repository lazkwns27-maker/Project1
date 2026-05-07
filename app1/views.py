from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from django.http import HttpResponse

from app1.models import Student, Employee

def home(request):
    studento = Student.objects.all()
    

    con = {
        'studento' : studento,
    }
    return render(request, 'base/home.html', con)

def delete_student(request, id):
    if request.method == "POST":
        student = get_object_or_404(Student, id=id) # pyright: ignore[reportUndefinedVariable]
        student.delete()
    return redirect('home')


def about(request):

    return HttpResponse("Hello, About Page")

def employee(request):
    employee = Employee.objects.all()

    cont = {
        'employee' : employee
    }
    return render(request, 'base/employee.html', cont)

def delete_employee(request, id):
    if request.method == "POST":
        employee = get_object_or_404(Employee, id=id)
        employee.delete()
    return redirect('employee')
