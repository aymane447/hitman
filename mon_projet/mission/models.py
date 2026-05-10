from django.db import models
from drones.models import Drone

# Create your models here.
class Mission(models.Model):              
    drone = models.ForeignKey(Drone, on_delete=models.CASCADE)
    pilote = models.CharField(max_length=100)
    date_mission = models.DateField()
    duree_vol_min = models.IntegerField()
    but_mission = models.TextField(blank=True)
    batterie = models.ForeignKey('drones.Batterie', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Mission {self.drone.nom} - {self.date_mission}"