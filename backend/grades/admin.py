from django.contrib import admin
from .models import teacher, classroom, student, grade

@admin.register(teacher)
class teacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email')

@admin.register(classroom)
class classroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher')
    search_fields = ('name', 'teacher__name')

@admin.register(student)
class studentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'classroom', 'average')
    search_fields = ('name', 'email')
    list_filter = ('classroom',)

@admin.register(grade)
class gradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'value', 'date')
    search_fields = ('student__name', 'subject')
    list_filter = ('subject', 'date')
