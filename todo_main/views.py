from django.shortcuts import render
from tasks.models import Task

def home(request): 
    task = Task.objects.filter(is_completed = False).order_by('-updated_at')

    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        'task' : task, 
        'completed_task' : completed_tasks
    }
    return render(request, 'home.html', context)