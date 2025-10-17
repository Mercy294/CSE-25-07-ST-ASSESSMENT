from django.db import models

# Create your models here.

class User(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    password = models.CharField(max_length=128)  # In production, use hashing
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
