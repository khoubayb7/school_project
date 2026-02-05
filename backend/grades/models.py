from django.db import models

class teacher(models.Model):
    name =models.CharField(max_length=100)
    email =models.EmailField(unique=True)
    
    def __str__(self):
        return self.name


class classroom(models.Model):
    name=models.CharField(max_length=100)
    teacher=models.ForeignKey(teacher,on_delete=models.CASCADE,related_name='classrooms')
    
    
    def __str__(self):
        return self.name


class student(models.Model):
    name =models.CharField(max_length=100)
    email =models.EmailField(unique=True)
    classroom =models.ForeignKey(classroom,on_delete=models.CASCADE,related_name='students')    
    average =models.FloatField(default=0)
    
    def __str__(self):
        return self.name
    
    
    
class grade(models.Model):
    student =models.ForeignKey(student,on_delete=models.CASCADE,related_name='grades')
    subject =models.CharField(max_length=100)
    value =models.FloatField()
    date =models.DateField(auto_now_add=True)
    
    def save(self,*args,**kwargs):
        super().save(*args,**kwargs)
        grades=self.student.grades.all()
        average=sum([grade.value for grade in grades])/grades.count()
        self.student.average=average
        self.student.save()