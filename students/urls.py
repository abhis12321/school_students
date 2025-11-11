from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('students/welcome', views.students_welcome, name='students-welcome'),
    path('students/list/', views.students_list, name='students-list'),
    path('students/add/', views.students_add, name='students-list-add'),
    path('students/details/<int:pk>/', views.student_detail, name='students-detail'),
    path('students/update/<int:pk>/', views.students_update, name='students-detail-update'),
    path('students/delete/<int:pk>/', views.students_delete, name='students-delete'),
]
