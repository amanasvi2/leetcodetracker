from django.shortcuts import render, redirect, get_object_or_404
from .models import LC75Task
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

@login_required
def dashboard(request):
    tasks = LC75Task.objects.filter(user=request.user).order_by('date_assigned')
    return render(request, 'planner/dashboard.html', {'tasks': tasks})

@login_required
def mark_complete(request, task_id):
    task = get_object_or_404(LC75Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.completed = True
        task.save()
        return redirect('planner:dashboard')
    return HttpResponseForbidden("Invalid request method.")

@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        topic = request.POST.get('topic', '')
        link = request.POST.get('link', '')
        date_assigned = request.POST.get('date_assigned', None)
        LC75Task.objects.create(
            title=title,
            description=description,
            topic=topic,
            link=link,
            user=request.user,
            date_assigned=date_assigned
        )
        return redirect('planner:dashboard')
    return render(request, 'planner/add_task.html')