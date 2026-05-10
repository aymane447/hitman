from django.urls import path
from mission import views

app_name = 'mission'

urlpatterns = [
    path('ajouter/', views.ajouter_mission, name='ajouter_mission'),
    path('modifier/<int:mission_id>/', views.modifier_mission, name='modifier_mission'),
    path('supprimer/<int:mission_id>/', views.supprimer_mission, name='supprimer_mission'),
    path('liste/', views.liste_missions, name='liste_missions'),
]