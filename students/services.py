from .models import Student
from django.shortcuts import get_object_or_404
from django.db import models

def list_students(query_params):
    qs = Student.objects.all()
    q = query_params.get('q')
    enrollment = query_params.get('enrollment_number')
    course = query_params.get('course')
    if q:
        qs = qs.filter(
            models.Q(full_name__icontains=q) |
            models.Q(email__icontains=q)
        )
    if enrollment:
        qs = qs.filter(enrollment_number__iexact=enrollment)
    if course:
        qs = qs.filter(course__iexact=course)
    return qs

def get_student_or_404(pk):
    return get_object_or_404(Student, pk=pk)


# from .models import Student
# from django.shortcuts import get_object_or_404

# def list_students(query_params):
#     qs = Student.objects.all()
#     # simple filtering by search term (q), enrollment_number, course
#     q = query_params.get('q')
#     enrollment = query_params.get('enrollment_number')
#     course = query_params.get('course')
#     if q:
#         qs = qs.filter(
#             models.Q(full_name__icontains=q) |
#             models.Q(email__icontains=q)
#         )
#     if enrollment:
#         qs = qs.filter(enrollment_number__iexact=enrollment)
#     if course:
#         qs = qs.filter(course__iexact=course)
#     return qs

# def get_student_or_404(pk):
#     return get_object_or_404(Student, pk=pk)
