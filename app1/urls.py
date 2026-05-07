from django.urls import path
from app1 import views

urlpatterns = [
    path('', views.home, name="home"),
    path('about/', views.about, name="about"), 
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('employee/', views.employee, name = "employee"),
    path('delete_emp/<int:id>/', views.delete_employee, name='delete_employee')
]


