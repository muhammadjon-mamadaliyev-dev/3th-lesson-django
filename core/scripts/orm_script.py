from  . .models import Students

#1 mashq
def get_course():
    return Students.objects.filter(course=1)


#2 mashq

def update_name():
    Students.objects.filter(name='Ali').update(name='Alijon')
    
#3 mashq

def upgrade_second_course():
    Students.objects.filter(course=2).update(course=3)
    
#4 mashq

def delete_students():
    Students.objects.filter(age__lt=18).delete()