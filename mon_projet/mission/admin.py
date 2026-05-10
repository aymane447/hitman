from django.contrib import admin
from .models import Mission

@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ('date_mission', 'drone', 'pilote', 'duree_vol_min', 'batterie')
    list_filter = ('drone', 'pilote', 'date_mission')
    search_fields = ('pilote', 'but_mission')
    date_hierarchy = 'date_mission'
