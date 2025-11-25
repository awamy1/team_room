from django.shortcuts import render
from .models import Room
from todo.models import Todo
from django.http import JsonResponse
from django.forms.models import model_to_dict
from django.views.decorators.http import require_http_methods
# Create your views here.


@require_http_methods(['POST'])
def addtodo(request):
    task_input = request.POST.get("title")
    id = request.POST.get('id')
    room = Room.objects.get(id=id)
    room_members = room.members.all()

    if task_input:
        todo = Todo(title=task_input, room=room)
        todo.save()
        todo = model_to_dict(todo) # to send data as json
    return JsonResponse({'todo':todo} , safe=False)



def togglestatus(request, id):
    todo = Todo.objects.get(id=id)
    todo.is_complete = not todo.is_complete
    todo.save()
    
    return JsonResponse({'status': todo.is_complete}, safe=False)  