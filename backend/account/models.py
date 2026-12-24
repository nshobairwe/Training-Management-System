from django.db import models
from django.contrib.auth.models import AbstractUser

class RoleChoices(models.TextChoices):
    ADMIN = "ADMIN", "Administrator"
    PARTICIPANT = "PARTICIPANT", "Participant"

class User(AbstractUser):
    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=RoleChoices.choices,
        default=RoleChoices.PARTICIPANT
    )

    class Meta:
        db_table = "users"

    def __str__(self):
        return super.username

