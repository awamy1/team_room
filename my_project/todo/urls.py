from django.contrib import admin
from django.urls import path
from . import views
app_name = 'todo'

urlpatterns = [
    path('addtodo/', views.addtodo, name='addtodo'),
    path('togglestatus/<int:id>/', views.togglestatus, name='togglestatus'),
]