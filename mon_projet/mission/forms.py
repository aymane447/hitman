from django import forms
from .models import Mission


class MissionForm(forms.ModelForm):
    class Meta:
        model = Mission
        fields = ['drone', 'pilote', 'date_mission', 'duree_vol_min', 'but_mission', 'batterie']
        widgets = {
            'drone': forms.Select(attrs={'class': 'form-select'}),
            'batterie': forms.Select(attrs={'class': 'form-select'}),
            'pilote': forms.TextInput(attrs={'class': 'form-control'}),
            'date_mission': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'duree_vol_min': forms.NumberInput(attrs={'class': 'form-control'}),
            'but_mission': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_duree_vol_min(self):
        duree = self.cleaned_data.get('duree_vol_min')
        if duree is not None and duree < 0:
            raise forms.ValidationError('La durée doit être positive.')
        return duree
