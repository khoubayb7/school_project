from rest_framework import serializers
from .models import student,teacher,classroom,grade

class teacherSerializer(serializers.ModelSerializer):
    class Meta:
        model=teacher
        fields='__all__'
        
        
class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model=student
        fields='__all__'
        
        
class classroomSerializer(serializers.ModelSerializer):
    class Meta:
        model=classroom
        # expose id and name so frontend can show classroom names and select by id
        fields=["id", "name", "teacher"]
        
        
class gradeSerializer(serializers.ModelSerializer):
    class Meta:
        model=grade
        fields='__all__'
        
        
        
class StudentDetailSerializer(serializers.ModelSerializer):
    grades = gradeSerializer(many=True, read_only=True)

    class Meta:
        model = student
        fields = '__all__'
    
