from django.contrib import admin
from django.urls import path
from room import views
from todo import views as todo_views
app_name = 'room'

urlpatterns = [
    path('', views.show_home_page, name='home'),
    path('room/<int:id>', views.show_room_page, name='room'),
    path('join_room/<int:id>', views.join_room, name='join_room'),
    path('room_complete/<int:id>', views.room_complete, name='room_complete'),
    path('room_not_complete/<int:id>', views.room_not_complete, name='room_not_complete'),
    path('room_logout/<int:id>', views.room_logout, name='room_logout'),
    path('addtodo/', todo_views.addtodo, name='addtodo'),
    path('togglestatus/<int:id>/', todo_views.togglestatus, name='togglestatus'),
    
    
]