from django.urls import path
from . import views

urlpatterns=[
    path('<str:groupname>/',views.chat,name='chat')
]