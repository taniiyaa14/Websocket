from django.contrib import admin
from .models import GroupModel, ChatModel

@admin.register(GroupModel)
class Group(admin.ModelAdmin):
    list_display=["id","name","created_at"]

# Admin Code
@admin.register(ChatModel)
class Chat(admin.ModelAdmin):
    list_display=["id","user", "desc", "group","created_at"]