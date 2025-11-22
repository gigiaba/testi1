from django.db import models

class User(models.Model):
    class Gender(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'

    first_name = models.CharField(max_length=40)
    last_name = models.CharField(max_length=60)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=6, choices=Gender.choices)
    ip_address = models.GenericIPAddressField()

    def __str__(self):
        return f"{self.first_name} {self.last_name} <{self.email}>"
