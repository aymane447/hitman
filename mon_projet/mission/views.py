from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from drones.views import is_admin
from .forms import MissionForm
from .models import Mission


@login_required
def liste_missions(request):

    query = request.GET.get('q')
    missions = Mission.objects.all().order_by('-date_mission')
    
    if query:
        missions = missions.filter(pilote__icontains=query) | missions.filter(but_mission__icontains=query)
        
    context = {"missions": missions}
    return render(request, 'mission/liste_missions.html', context)

@login_required
def ajouter_mission(request):

    if request.method == 'POST':
        form = MissionForm(request.POST)
        if form.is_valid():
            mission = form.save()
            if mission.batterie:
                mission.batterie.incrementer_cycle()
            return redirect('mission:liste_missions')
    else:
        form = MissionForm()
    return render(request, 'mission/ajouter_mission.html', {'form': form})

@login_required
def modifier_mission(request, mission_id):

    mission = get_object_or_404(Mission, id=mission_id)
    if request.method == 'POST':
        form = MissionForm(request.POST, instance=mission)
        if form.is_valid():
            form.save()
            return redirect('mission:liste_missions')
    else:
        form = MissionForm(instance=mission)
    return render(request, 'mission/modifier_mission.html', {'form': form, 'mission': mission})

@login_required
def supprimer_mission(request, mission_id):

    mission = get_object_or_404(Mission, id=mission_id)
    if request.method == 'POST':
        mission.delete()
        return redirect('mission:liste_missions')
    return render(request, 'mission/supprimer_mission.html', {'mission': mission})