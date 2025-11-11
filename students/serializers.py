from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            'id',
            'full_name',
            'email',
            'enrollment_number',
            'date_of_birth',
            'course',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']
        

    def validate(self, data):
        if not data.get('full_name'):
            raise serializers.ValidationError("full_name is required.")
        if not data.get('email'):
            raise serializers.ValidationError("Email is required.")
        if not data.get('enrollment_number'):
            raise serializers.ValidationError("enrollment_number is required.")
        if not data.get('course'):
            raise serializers.ValidationError("course is required.")
        return data
