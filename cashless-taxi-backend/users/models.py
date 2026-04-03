from django.db import models
from django.contrib.auth.models import AbstractUser # type: ignore


class User(AbstractUser):
    class Role(models.TextChoices):
        RIDER = "rider", "Rider"
        DRIVER = "driver", "Driver"
        ADMIN = "admin", "Admin"

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(blank=True, null=True, unique=True)
    phone_number = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=Role.choices)

    REQUIRED_FIELDS = ["email", "phone_number", "full_name", "role"]

    def __str__(self):
        return f"{self.full_name} ({self.role})"
