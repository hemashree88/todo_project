from django.shortcuts import render, redirect
from .models import Task
import calendar
from datetime import datetime

def welcome(request):
    return render(request, 'welcome.html')

def add_task(request):
    tasks = Task.objects.all()
    if request.method == 'POST':
        title = request.POST['title']
        category = request.POST['category']
        Task.objects.create(title=title, category=category)
        return redirect('add_task')
    return render(request, 'add_task.html', {'tasks': tasks})

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('add_task')

def calendar_view(request):
    year = 2025
    cal = calendar.HTMLCalendar().formatyear(year)
    return render(request, 'calendar.html', {'calendar': cal, 'year': year})

def timer_view(request):
    return render(request, 'timer.html')
