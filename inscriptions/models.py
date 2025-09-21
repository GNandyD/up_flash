from django.db import models
from django.core.validators import MinValueValidator

class SexeType(models.TextChoices):
    MASCULIN = 'M', 'Masculin'
    FEMININ = 'F', 'Féminin'

class StatutInscription(models.TextChoices):
    EN_ATTENTE = 'en_attente', 'En attente'
    VALIDEE = 'validee', 'Validée'
    REFUSEE = 'refusee', 'Refusée'

class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    sexe = models.CharField(max_length=1, choices=SexeType.choices)
    age = models.IntegerField(validators=[MinValueValidator(15)])
    telephone = models.CharField(max_length=20)
    date_inscription = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'etudiants'

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Inscription(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    niveau = models.CharField(max_length=255)
    niveau_personnalise = models.CharField(max_length=255, blank=True)
    option_inscription = models.CharField(max_length=255)
    statut = models.CharField(max_length=20, choices=StatutInscription.choices, default=StatutInscription.EN_ATTENTE)
    date_validation = models.DateTimeField(null=True, blank=True)
    commentaire = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    annee_academique = models.CharField(max_length=9)

    class Meta:
        db_table = 'inscriptions'

    def __str__(self):
        return f"Inscription #{self.id} - {self.etudiant}"