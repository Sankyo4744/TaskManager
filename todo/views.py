from django.shortcuts import render
from todo.models import Task

def get_task(request):
    tasks = Task.objects.all()
    return render(request, "todo/task_list.html", {"tasks": tasks})
