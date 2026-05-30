from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name

class Profile(models.Model):
    title = models.CharField(max_length = 100)
    experience = models.IntegerField()
    passkey = models.CharField(max_length = 10)

    def __str__(self):
        return self.title