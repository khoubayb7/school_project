from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .models import grade , student , teacher, classroom
from .serializers import gradeSerializer,studentSerializer,teacherSerializer,classroomSerializer


class TeacherListAPIView(APIView):
    def get(self,request):
        teachers=teacher.objects.all()
        serializer=teacherSerializer(teachers,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=teacherSerializer(data=request.data)
        if serializer.is_valid():
            print("salamoalaykom")
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
class TeacherDetailAPIView(APIView):
        def get_object(self,pk):
            try:
                return teacher.objects.get(pk=pk)
            except teacher.DoesNotExist:
                return None
            
        def get(self,request,pk):
                teacher=self.get_object(pk)
                if teacher is None:
                    return Response({"error":"Teacher not found"},status=404)
                serializer=teacherSerializer(teacher)
                return Response(serializer.data)
            
        def put(self,request,pk):
                teacher=self.get_object(pk)
                if not teacher:
                    return Response({"error":"teacher not found"},status=404)
                
                serializer=teacherSerializer(teacher,data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                return Response(serializer.errors,status=400)
            
        def delete(self,request,pk):
                teacher=self.get_object(pk)
                if not teacher:
                    return Response({"error":"teacher not found"},status=404)
                teacher.delete()
                return Response(status=204)
            
            
            
class StudentListAPIView(APIView):
    def get(self,request):
        students=student.objects.all()
        serializer=studentSerializer(students,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=studentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
class StudentDetailAPIView(APIView):
        def get_object(self,pk):
            try:
                return student.objects.get(pk=pk)
            except student.DoesNotExist:
                return None
            
        def get (self,request,pk):
                student=self.get_object(pk)
                if not student:
                    return Response({"error":"Student not found"},status=404)   
                serializer=studentSerializer(student)
                return Response(serializer.data)   
             
        def put(self,request,pk):
                student=self.get_object(pk)
                if not student:
                    return Response({"error":"student not found"},status=404)
                serializer=studentSerializer(student,data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                return Response(serializer.errors,status=400)
            
        def delete(self,request,pk):
                student=self.get_object(pk)
                if not student:
                    return Response({"error":"student not found"},status=404)
                student.delete()
                return Response(status=204)
            
class ClassroomListAPIView(APIView):
    def get(self,request):
        classrooms=classroom.objects.all()
        serializer=classroomSerializer(classrooms,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=classroomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
class ClassroomDetailAPIView(APIView):
        def get_object(self,pk):
            try:
                return classroom.objects.get(pk=pk)
            except classroom.DoesNotExist:
                return None
            
        def get(self,request,pk):
                classroom=self.get_object(pk)
                if not classroom:
                    return Response({"error":"Classroom not found"},status=404)
                serializer=classroomSerializer(classroom)
                return Response(serializer.data)
            
        def put(self,request,pk):
                classroom=self.get_object(pk)
                if not classroom:
                    return Response({"error":"classroom not found"},status=404)
                serializer=classroomSerializer(classroom,data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                return Response(serializer.errors,status=400)
            
        def delete(self,request,pk):
                classroom=self.get_object(pk)
                if not classroom:
                    return Response({"error":"classroom not found"},status=404)
                classroom.delete()
                return Response(status=204) 
            
            
class GradeListAPIView(APIView):
    def get(self,request):
        grades=grade.objects.all()
        serializer=gradeSerializer(grades,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=gradeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
                
class GradeDetailAPIView(APIView):
        def get_object(self,pk):
            try:
                return grade.objects.get(pk=pk)
            except grade.DoesNotExist:
                return None
            
        def get(self,request,pk):
                grade=self.get_object(pk)
                if not grade:
                    return Response({"error":"Grade not found"},status=404)
                serializer=gradeSerializer(grade)
                return Response(serializer.data)
            
        def put(self,request,pk):
                grade=self.get_object(pk)
                if not grade:
                    return Response({"error":"grade not found"},status=404)
                serializer=gradeSerializer(grade,data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                return Response(serializer.errors,status=400)
            
        def delete(self,request,pk):
                grade=self.get_object(pk)
                if not grade:
                    return Response({"error":"grade not found"},status=404)        
                grade.delete()
                return Response(status=204)        
            
    
    
        
