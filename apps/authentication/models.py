from django.db import models
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.validators import UnicodeUsernameValidator
from .managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(
        max_length=150,
        validators=[UnicodeUsernameValidator, ],
        unique=True
    )
    email = models.EmailField(
        max_length=150,
        unique=True
    )
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    objects = UserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email", ]

    class Meta:
        ordering = ['-date_joined']
        
        

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    image  = models.CharField(max_length=100000,null=True,blank=True)
    first_name = models.CharField(max_length = 150)
    last_name = models.CharField(max_length = 150)
    mobile_number = models.CharField(max_length = 14)
    address = models.TextField()
    city = models.CharField(max_length = 50)
    state = models.CharField(max_length = 50)
    country = models.CharField(max_length = 50)
    Zip_code = models.CharField(max_length = 50)
    
    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'
        
    def __str__(self) -> str:
        return f"Profile of {self.first_name} {self.last_name}"

    