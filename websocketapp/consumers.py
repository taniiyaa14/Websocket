from channels.generic.websocket import JsonWebsocketConsumer
from asgiref.sync import async_to_sync
from .models import ChatModel, GroupModel

class MySync(JsonWebsocketConsumer):
    def connect(self):
        print("Websocket connected..")
        self.user_acc=self.scope["user"]
        grp = self.scope["url_route"]["kwargs"]["groupName"]
        async_to_sync(self.channel_layer.group_add)(grp,self.channel_name)
        self.accept()
    
    def receive_json(self,content,**kwargs):
        content["user"]=self.user_acc.username
        print("Message Received..", content)
        grp = self.scope["url_route"]["kwargs"]["groupName"]
        if self.user_acc.is_authenticated:
            grpname = GroupModel.objects.filter(name=grp).first()
            chat = ChatModel(user=self.user_acc, desc=content["msg"], group=grpname)
            chat.save()
            async_to_sync(self.channel_layer.group_send)(grp,{
                "type":"chat.message",
                "message":content
            })
        else:
            async_to_sync(self.channel_layer.group_send)(grp,{
                "type":"chat.message",
                "message":{
                    "msg":"Login Required!",
                    "user":"Guest"
                }
            })

    def chat_message(self,event):
        self.send_json(event["message"])

    def disconnect(self,close_code):
        print("Websocket disconnected..", close_code)
        grp = self.scope["url_route"]["kwargs"]["groupName"]
        async_to_sync(self.channel_layer.group_discard)(grp,self.channel_name)
