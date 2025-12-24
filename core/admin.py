from django.contrib import admin
from .models import Student, Interview

# Student admin
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'branch', 'year', 'cgpa')
    search_fields = ('name', 'email', 'branch')
    list_filter = ('branch', 'year')

# Interview admin
@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'student', 'interview_date', 'status')
    search_fields = ('company_name', 'student__name')
    list_filter = ('interview_date', 'status')
