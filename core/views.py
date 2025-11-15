from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentRegistrationForm
from .models import Student, Teacher, Course

def home(request):
    student_count = Student.objects.count()
    teacher_count = Teacher.objects.count()
    course_count = Course.objects.count()
    context = {
        'student_count': student_count,
        'teacher_count': teacher_count,
        'course_count': course_count,
    }
    return render(request, 'core/home.html', context)

def contact(request):
    context = {
        'institution': "Your Institution Name",
        'email': "contact@institution.edu",
        'phone': "+91-XXXXXXXXXX",
    }
    return render(request, 'core/contact.html', context)

def register_student(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful!")
            return redirect('home')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = StudentRegistrationForm()
    return render(request, 'core/register.html', {'form': form})
