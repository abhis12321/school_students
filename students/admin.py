from django.contrib import admin
from .models import Student

# Register your models here.


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'enrollment_number', 'email', 'course')
    search_fields = ('full_name', 'email', 'enrollment_number', 'course')
