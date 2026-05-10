from django.shortcuts import render, get_object_or_404, redirect

from .models import Course, Student


def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()
    context = {
        "courses": courses,
        "students": students,
    }
    return render(request, 'main/home.html', context)

def course_student(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    courses = Course.objects.all()
    students = course.students.all()
    context = {
        'courses': courses,
        'students': students,
        'course_name': course.name,
    }
    return render(request, 'main/home.html', context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, 'main/student.html', {'student': student})
