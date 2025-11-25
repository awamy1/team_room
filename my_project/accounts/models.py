
from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True, blank=True)
    image = models.ImageField(upload_to='profile_images', blank=True, null=True, default='de_profile.png')

    REQUIRED_FIELDS = ['name'] # by default ['username', 'password'] are required
    