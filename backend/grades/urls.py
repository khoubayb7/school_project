from django.urls import include
from rest_framework.routers import DefaultRouter
from .views import ClassroomDetailAPIView, ClassroomListAPIView, GradeDetailAPIView, StudentDetailAPIView, TeacherDetailAPIView, TeacherListAPIView, StudentListAPIView
from django.urls import path
from .views import TeacherListAPIView, TeacherDetailAPIView, StudentListAPIView, StudentDetailAPIView


urlpatterns = [
    

    path('student/<int:pk>/',StudentDetailAPIView.as_view(),name='student-detail'),
    path('teacher/<int:pk>/',TeacherDetailAPIView.as_view(),name='teacher-detail'),
    path('teachers/',TeacherListAPIView.as_view(),name='teacher-list'),
    path('students/',StudentListAPIView.as_view(),name='student-list'),
    path('classroom/<int:pk>/',ClassroomDetailAPIView.as_view(),name='classroom-detail'),
    path('grade/<int:pk>/',GradeDetailAPIView.as_view(),name='grade-detail'),
    path('classrooms/',ClassroomListAPIView.as_view(),name='classroom-list'),


    
    
]

