from django.db import models

class Students(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(null=False)
    course = models.IntegerField(null=False)
    group = models.IntegerField(null=False)
    university = models.CharField(max_length=100)
    
def create_students():
    Students.objects.create(name='Ali', age=18, course=1, group=101, university='TATU')
    Students.objects.create(name='Vali', age=19, course=2, group=102, university='SamDU')
    Students.objects.create(name='Soli', age=20, course=3, group=103, university='NamDU')
