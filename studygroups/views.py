from django.shortcuts import render, redirect, get_object_or_404
from .models import StudyGroup
from django.contrib.auth.decorators import login_required

@login_required
def group_list(request):
    groups = StudyGroup.objects.all()
    return render(request, 'studygroups/group_list.html', {'groups': groups})

@login_required
def join_group(request, group_id):
    group = get_object_or_404(StudyGroup, id=group_id)
    group.members.add(request.user)
    return redirect('studygroups:group_list')

@login_required
def create_group(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        timezone = request.POST.get('timezone', '')
        skill_level = request.POST.get('skill_level', '')
        group = StudyGroup.objects.create(
            name=name,
            description=description,
            timezone=timezone,
            skill_level=skill_level
        )
        group.members.add(request.user)
        return redirect('studygroups:group_list')
    return render(request, 'studygroups/create_group.html')