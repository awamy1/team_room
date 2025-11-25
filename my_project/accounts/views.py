
from sqlite3 import IntegrityError
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

from accounts.models import User
# Create your views here.


def show_auth_page(request):
    return render(request, 'accounts/auth.html')

@login_required(login_url='accounts:show_auth_page')
def show_profile_page(request):
    return render(request, 'accounts/profile.html')


def login_view(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    print('---LOGIN DEBUG---')
    print(f'POSTed username: "{username}"')
    print(f'POSTed password: "{password}"')

    user = authenticate(request, username=username, password=password)
    print('AUTH RESULT:', user)
    
    if user is not None:
        login(request, user)
        print('LOGIN SUCCESS')
        return redirect('room:home')
    else:
        print('LOGIN FAILED')
        messages.error(request, 'Invalid username or password')
        return redirect('accounts:show_auth_page')


@login_required(login_url='accounts:show_auth_page')
def show_home_page(request):
    return render(request, 'home.html')

    # return render(request, 'accounts/auth.html')


def signup_view(request):
    name = request.POST.get('name')
    username = request.POST.get('username')
    email = request.POST.get('email')
    password1 = request.POST.get('password1')
    password2 = request.POST.get('password2')

    if username and email and (password1 == password2):
        user = ''
        try:
            user = User.objects.get(username=username)
            messages.error(request, 'This username is already available')
                
        except:
            user = User.objects.create_user(name=name, username=username, email=email)
            user.set_password(password1)
            user.save()

            if user:

                messages.success(request, 'Your account created succesfully')


            else:
                messages.error(request, 'loging in faild')

    else:
        messages.error(request, 'Ensure your data')
        

    return redirect('accounts:show_auth_page')               


def logoutuser(request):
    logout(request)
    return redirect('accounts:show_auth_page') 




def update_profile(request):
    name=request.POST.get('name')
    email=request.POST.get('email')
    image=request.FILES.get('profile_image')
    user= request.user

    if image:
        user.image=image
    try:
        user.name=name
        user.email=email
        # user.update(name=name, email=email, image=image)
        user.save()

        messages.success(request, 'Your profile updated succesfully')
        return redirect('accounts:show_profile_page')
    except IntegrityError:
        messages.error(request, 'This email is already in use')
        return redirect('accounts:show_profile_page')











    
