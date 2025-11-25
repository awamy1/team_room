from django.contrib import admin
from django.urls import path

from accounts import views

app_name = 'accounts'

urlpatterns = [
    path('auth/', views.show_auth_page, name='show_auth_page'),
    path('profile/', views.show_profile_page, name='show_profile_page'),
    path('login_view/', views.login_view, name='login'),
    path('signup_view/', views.signup_view, name='signup_view'),
    path('logout_view/', views.logoutuser, name='logout_view'),
    path('', views.show_home_page, name='home'),
    path('update_profile/', views.update_profile, name='update_profile'),

]