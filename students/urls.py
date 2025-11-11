from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('students/', views.students_list_create, name='students-list-create'),
    path('students/<int:pk>/', views.student_detail, name='students-detail'),
]
