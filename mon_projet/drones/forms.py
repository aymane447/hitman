from django import forms
from .models import Drone, Batterie

class DroneForm(forms.ModelForm):
    class Meta:
        model = Drone
        fields = ['nom', 'modele', 'numero_serie', 'poids_g', 'statut', 'derniere_maintenance']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Falcon 1'}),
            'modele': forms.Select(attrs={'class': 'form-select'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'SN-XXXXX'}),
            'poids_g': forms.NumberInput(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-select'}),
            'derniere_maintenance': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class BatterieForm(forms.ModelForm):
    class Meta:
        model = Batterie
        fields = ['drone', 'numero_serie', 'autonomie_max_reelle']
        widgets = {
            'drone': forms.Select(attrs={'class': 'form-select'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control'}),
            'cycles': forms.NumberInput(attrs={'class': 'form-control'}),
            'autonomie_max_reelle': forms.NumberInput(attrs={'class': 'form-control'}),
        }