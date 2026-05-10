from django.db import models

class ModeleDrone(models.Model):
    constructeur = models.CharField(max_length=100)  
    reference = models.CharField(max_length=100)
    autonomie_min = models.IntegerField()  

    def __str__(self):
        return self.reference

class Drone(models.Model):
    STATUT_CHOICES = [
        ('pret', 'Prêt à voler'),     
        ('vol', 'En vol'),              
        ('reparation', 'En réparation'),
        ('batterie', 'Batterie faible'),
    ]

    nom = models.CharField(max_length=100)
    modele = models.ForeignKey(ModeleDrone, on_delete=models.CASCADE)
    numero_serie = models.CharField(max_length=50)
    poids_g = models.FloatField()  # poids en grammes
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES)
    derniere_maintenance = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.nom} ({self.numero_serie})"

class Batterie(models.Model):
    drone = models.ForeignKey(Drone, on_delete=models.CASCADE, related_name='batteries')
    numero_serie = models.CharField(max_length=50)
    cycles = models.PositiveIntegerField(default=0)
    autonomie_max_reelle = models.IntegerField(help_text="En minutes")
    date_acquisition = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Bat {self.numero_serie} - {self.drone.nom}"

    def get_etat_sante(self):
        """Méthode classique (non propriété) pour éviter les bugs Python 3.14."""
        sante = 100 - (self.cycles / 2)
        return max(0, min(100, sante))

    def incrementer_cycle(self):
        self.cycles += 1
        self.save()

