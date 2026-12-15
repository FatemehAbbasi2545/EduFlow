from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_teacher = models.BooleanField(default=False)
    is_student = models.BooleanField(default=True)
    phone_number = models.CharField(max_length=11, blank=True, null=True)

    def __str__(self):
        return self.username
