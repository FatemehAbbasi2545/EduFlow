from django.db import models
from users.models import User


class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان دوره')
    description = models.TextField(verbose_name='توضیحات')
    created_at = models.DateTimeField(auto_now_add=True)
    
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses')

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0)
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')

    def __str__(self):
        return f'{self.course.title} - {self.title}'


class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')

    date_joined = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f'{self.student.username} -> {self.course.title}'






