from django.db import models
from django.contrib.auth.models import AbstractUser
from .manager import UserManager
from django.conf import settings


class User(AbstractUser):
  username = None
  mobile = models.CharField(max_length=15, unique=True)
  email = models.EmailField(max_length=50)
  otp = models.CharField(max_length=6, blank=True)

  USERNAME_FIELD = 'mobile' 
  REQUIRED_FIELDS = ['email']

  objects = UserManager()

  def __str__(self):
      return self.mobile
  
  