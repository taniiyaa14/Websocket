from django.urls import path
from . import consumers

websocket_urlpatterns=[
    path('ws/sc/<str:groupName>/',consumers.MySync.as_asgi()),
]