from django.db import models
from django.contrib.auth.models import User

class GroupModel(models.Model):
    name=models.CharField(max_length=20)
    created_at=models.DateTimeField(auto_now_add=True)

class ChatModel(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    desc=models.CharField(max_length=500)
    group=models.ForeignKey(GroupModel, on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)