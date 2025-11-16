from django.shortcuts import render, redirect
from .models import Todo


# Create your views here.

def home(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        body = request.POST.get('body')
        Todo.objects.create(title=title, body=body)
        return redirect('todos')
    else:
        return render(request, 'App/home.html', {'todos': todos})



def todos(request):
    if request.method == 'POST':
        todo_id = request.POST.get('todo_id')
        todo = Todo.objects.get(id=todo_id)
        todo.is_completed = not todo.is_completed
        todo.save()
        return redirect('/')
    else:
        todos = Todo.objects.all().order_by('-created_at')
        return render(request, 'App/todo.html', {'todos': todos})