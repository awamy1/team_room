from django.db import models
from accounts.models import User
# Create your models here.


class Message(models.Model):
    title = models.TextField()
    room = models.ForeignKey('room.Room', on_delete=models.CASCADE) 
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)