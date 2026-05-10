from django.urls import path
from .views import home, course_student, student_detail

urlpatterns = [
    path('', home, name='home'),
    path('course_student/<int:course_id>/', course_student, name='course_student'),
    path('student/<int:student_id>/', student_detail, name='student')
]