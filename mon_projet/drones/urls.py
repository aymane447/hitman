from django.urls import path
from drones import views

urlpatterns = [
    path('', views.liste_drones, name='liste_drones'),
    path('ajouter/', views.ajouter_drone, name='ajouter_drone'),
    path("editdrone/<int:drone_id>", views.modifier_drone,name="modifier_drone"),
    path("deletedrone/<int:drone_id>", views.supprimer_drone,name="supprimer_drone"),
    path('<int:drone_id>/', views.detail_drone, name='detail_drone'),
    path('batterie/ajouter/', views.ajouter_batterie, name='ajouter_batterie'),
    
]
