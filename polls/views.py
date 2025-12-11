from django.shortcuts import render, get_object_or_404
from .models import Task



def about(request):
    return render(request, "polls/about.html")

def settings(request):
    return render(request, "polls/settings.html")

def tasks_list(request):
    tasks = Task.objects.all()
    return render(request, "polls/tasks_list.html", {"tasks": tasks})

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, "polls/task_detail.html", {"task": task})

def completed_tasks(request):
    tasks = Task.objects.filter(is_done=True)  # исправлено
    return render(request, "polls/completed_tasks.html", {"tasks": tasks})
