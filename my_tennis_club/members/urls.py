from django.urls import path
from . import views

urlpatterns=[
    path('',views.myfirst,name='myfirst'),
    path("members/",views.members,name='members'),
    path("members/newmember/",views.newmember,name='newmember'),
    path("members/details/<int:id>/",views.details,name='details'),
]