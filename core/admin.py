from django.contrib import admin
from .models import Student, Teacher, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department', 'course')
    search_fields = ('name', 'email', 'department')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'specialization')
    search_fields = ('name', 'email', 'specialization')
    filter_horizontal = ('courses',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'teacher')
    search_fields = ('title',)
