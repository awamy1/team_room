from django.contrib import messages
from django.forms import model_to_dict
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from todo.models import Todo
from . models import Room
from chat.models import Message
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger



@login_required(login_url='accounts:show_auth_page')
def show_home_page(request):
    user = request.user
    rooms = Room.objects.filter(members=user)
    is_user_admin = request.user == Room.admin
    search_input = request.POST.get('search')

    if search_input:
        rooms = Room.objects.filter(room_id = search_input)
        if len(rooms) < 1:
            messages.error(request,'No rooms with this id={search_input}')
            rooms = Room.objects.filter(members=user)
        
    paginator = Paginator(rooms, 2)
    page_num = request.GET.get('page')
    try:
        rooms = paginator.page(page_num)
    except PageNotAnInteger:
        rooms = paginator.page(1)
    except EmptyPage:
        rooms = paginator.page(1)

    context = {
    'rooms': rooms,
    'is_user_admin': is_user_admin,
     }
    return render(request, 'home.html', context)


@login_required(login_url='accounts:show_auth_page')
def show_room_page(request, id):
   
    room = Room.objects.get(id=id)
    todos = Todo.objects.filter(room=room)
    message = Message.objects.filter(room=room)
    members = room.members.all()
    # text_input = request.POST.get('text_input')
    # print(text_input)

    # if text_input:
    #     message= Message.objects.create(title = text_input )


    context= {
        'members':members,
        'room':room,
        'todos':todos,
        'messages_text':message,
        }
    return render(request, 'room.html', context)


def join_room(request, id):
    sent_id = request.POST.get('sent_id')
    
    room = Room.objects.get(id = id )
    actual_room_id =room.room_id

    if sent_id == actual_room_id:
        room.members.add(request.user)
        messages.success(request,'you entered a true room id')
        return redirect('room:home')

    else:
        messages.error(request,'you entered a wrong room id')
        return redirect('room:home')
    

def room_complete(request, id):
    room = Room.objects.get(id=id)
    room.is_complete=True
    room.save()
    return redirect('room:home')


def room_not_complete(request, id):
    room = Room.objects.get(id=id)
    room.is_complete=False
    room.save()
    return redirect('room:home')


def room_logout(request, id):
    id_input = request.POST.get("roomlogoutid")
    room = Room.objects.get(id=id)

    if id_input == room.room_id:
        room.members.remove(request.user)
        messages.success(request, 'You are out of the room')
    else:
        messages.error(request, "Please enter a valid id")    

    return redirect('room:home')

