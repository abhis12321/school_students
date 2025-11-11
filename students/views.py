from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

from .models import Student
from .serializers import StudentSerializer
from .services import list_students, get_student_or_404

# Create your views here.


@api_view(['GET', 'POST'])
def students_list_create(request):
    """
    GET: list students with pagination and optional filters: ?q=&enrollment_number=&course=
    POST: create a new student
    """
    if request.method == 'GET':
        qs = list_students(request.query_params)
        paginator = PageNumberPagination()
        page = paginator.paginate_queryset(qs, request)
        serializer = StudentSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            student = serializer.save()
            return Response(StudentSerializer(student).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def student_detail(request, pk):
    """
    GET: retrieve
    PUT: full update
    PATCH: partial update
    DELETE: delete
    """
    student = get_student_or_404(pk)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = StudentSerializer(student, data=request.data, partial=partial)
        if serializer.is_valid():
            student = serializer.save()
            return Response(StudentSerializer(student).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
