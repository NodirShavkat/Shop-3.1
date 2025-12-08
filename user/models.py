from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager
from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r'^\+998\d{9}$',
    message="Please enter the correct phone number!"
)


class CustomUser(AbstractUser):
    username = None
    phone_number = models.CharField(max_length=20, unique=True,
                                    validators=[phone_validator])
    email = models.EmailField(blank=True, null=True)
    
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = []
    
    objects = CustomUserManager()
    
    def __str__(self):
        return self.phone_number

