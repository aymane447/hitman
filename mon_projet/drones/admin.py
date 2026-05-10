from django.contrib import admin
from .models import ModeleDrone, Drone, Batterie

# Enregistrement ultra-basique pour tester la stabilité
admin.site.register(ModeleDrone)
admin.site.register(Drone)
admin.site.register(Batterie)
