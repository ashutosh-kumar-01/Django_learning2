from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    search_fields = ['name', 'registration_no']
    list_filter = ['department']
    list_display = ['name', 'registration_no', 'department', 'skills']
