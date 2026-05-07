from django.contrib import admin
from app1.models import Student, Employee
# Register your models here.
admin.site.site_header  =  "New project"  
admin.site.site_title  =  "New project"
admin.site.index_title  =  "Welcome to New project Admin"

class StudentAdmin(admin.ModelAdmin):
    search_fields  = ("name","age",)
    list_filter = ("name",)
    list_display_links = ("name",)
    list_editable = ("age",)
    list_per_page = 10
    list_display = ("id", "name", "age", 'details', 'updated_at') 
    
admin.site.register(Student, StudentAdmin)

class EmployeeAdmin(admin.ModelAdmin):
    search_fields = ("employee_name", "employee_age",)
    list_filter = ("employee_name",)
    list_display_links = ("employee_name", "employee_salary")
    list_editable = ("employee_age",)
    list_per_page = 10
    list_display = ("id", "employee_name", "employee_age", 'employee_details', "employee_salary", 'employee_update') 

admin.site.register(Employee, EmployeeAdmin)