from django.contrib.auth.decorators import login_required, user_passes_test

from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Drone, ModeleDrone, Batterie
from .forms import DroneForm, BatterieForm
from mission.models import Mission
from datetime import datetime, timedelta
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages

def is_admin(user):
    return user.is_authenticated and user.is_superuser

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user)
                messages.info(request, f"Vous êtes maintenant connecté en tant que {username}.")
                return redirect('dashboard')
            else:
                messages.error(request, "Nom d'utilisateur ou mot de passe invalide.")
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe invalide.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    messages.info(request, "Vous vous êtes déconnecté avec succès.")
    return redirect('login')

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # On peut décider si le nouvel utilisateur est admin ou non ici
            # Par défaut, UserCreationForm crée un utilisateur normal
            auth_login(request, user)
            messages.success(request, "Inscription réussie.")
            return redirect('dashboard')
        else:
            for msg in form.error_messages:
                messages.error(request, f"{msg}: {form.error_messages[msg]}")
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


@login_required
def dashboard(request):

    total_drones = Drone.objects.count()
    drones_vol = Drone.objects.filter(statut='vol').count()
    missions_recentes = Mission.objects.all().order_by('-date_mission')[:5]
    drones_batterie_faible = Drone.objects.filter(statut='batterie').count()
    
    # Alertes maintenance (dernière maintenance > 30 jours)
    seuil_maintenance = datetime.now().date() - timedelta(days=30)
    alertes_maintenance = Drone.objects.filter(Q(derniere_maintenance__lt=seuil_maintenance) | Q(derniere_maintenance__isnull=True)).count()

    context = {
        "total_drones": total_drones,
        "drones_vol": drones_vol,
        "missions_recentes": missions_recentes,
        "drones_batterie_faible": drones_batterie_faible,
        "alertes_maintenance": alertes_maintenance,
    }
    return render(request, 'dashboard.html', context)
@login_required
def liste_drones(request):
    query = request.GET.get('q')
    statut = request.GET.get('statut')
    autonomie = request.GET.get('autonomie')
    maintenance = request.GET.get('maintenance')
    
    drones = Drone.objects.all()

    if query:
        drones = drones.filter(Q(nom__icontains=query) | Q(modele__reference__icontains=query))
    if statut:
        drones = drones.filter(statut=statut)
    if autonomie:
        drones = drones.filter(modele__autonomie_min__gte=int(autonomie))
    if maintenance:
        seuil = datetime.now().date() - timedelta(days=int(maintenance))
        drones = drones.filter(Q(derniere_maintenance__lt=seuil) | Q(derniere_maintenance__isnull=True))

    context = {
        "drones": drones,
        "statut_choices": Drone.STATUT_CHOICES,
    }
    return render(request, 'drone/listeDrones.html', context)

@login_required
def detail_drone(request, drone_id):
    drone = get_object_or_404(Drone, pk=drone_id)
    missions = Mission.objects.filter(drone=drone).order_by('-date_mission')
    return render(request, 'drone/detailDrone.html', {'drone': drone, 'missions': missions})

@user_passes_test(is_admin)
def ajouter_drone(request):

    if request.method == 'POST':
        form = DroneForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_drones')
    else:
        form = DroneForm()
    return render(request, 'drone/ajouter_drone.html', {'form': form, 'title': 'Ajouter un Drone'})

@user_passes_test(is_admin)
def modifier_drone(request, drone_id):

    drone = get_object_or_404(Drone, id=drone_id)
    if request.method == 'POST':
        form = DroneForm(request.POST, instance=drone)
        if form.is_valid():
            form.save()
            return redirect('liste_drones')
    else:
        form = DroneForm(instance=drone)
    return render(request, 'drone/modifier_drone.html', {'form': form, 'drone': drone, 'title': 'Modifier le Drone'})

@user_passes_test(is_admin)
def supprimer_drone(request, drone_id):

    drone = get_object_or_404(Drone, id=drone_id)
    if request.method == 'POST':
        drone.delete()
        return redirect('liste_drones')
    return render(request, 'drone/supprimer_drone.html', {'drone': drone})

@user_passes_test(is_admin)
def ajouter_batterie(request):

    if request.method == 'POST':
        form = BatterieForm(request.POST)
        if form.is_valid():
            batterie = form.save()
            return redirect('detail_drone', drone_id=batterie.drone.id)
        else:
            # En cas d'erreur, on retourne au drone (on pourrait ajouter un message d'erreur ici)
            drone_id = request.POST.get('drone')
            return redirect('detail_drone', drone_id=drone_id)
    return redirect('liste_drones')
