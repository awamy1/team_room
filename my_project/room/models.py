from django.db import models
import string, random
from accounts.models import User
# Create your models here.

def generate_random_id():
    return ''.join(random.choice(string.ascii_letters + string.digits,) for _ in range(8))


class Room(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    room_id = models.CharField(max_length=8, unique=True, default=generate_random_id)
    is_complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    members = models.ManyToManyField(User)
    admin = models.ForeignKey(User, related_name='room_admin', blank=True, on_delete=models.SET_NULL, null=True)


    # def save(self, *args, **kwargs):
    #     if self.admin.coount() > 0:
    #         if self.admin is None:
    #             self.admin = self.members.first()
           
    #     super(Room, self).save(*args, **kwargs)

    def save(self, *args, **kwargs):
        if not self.room_id:
            self.room_id = generate_random_id()
        super(Room, self).save(*args, **kwargs)

