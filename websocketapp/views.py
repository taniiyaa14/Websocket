from django.shortcuts import render
from .models import GroupModel, ChatModel

def chat(request, groupname):
    group = GroupModel.objects.filter(name=groupname).first()
    chat=[]
    if group:
        chat =  ChatModel.objects.filter(group=group)
    else:
        group=GroupModel(name=groupname)
        group.save()
    return render(request,"websocket/index.html",{"groupName":groupname, "chat":chat})