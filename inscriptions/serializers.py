from rest_framework import serializers
from .models import Etudiant, Inscription

class EtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = '__all__'

class InscriptionSerializer(serializers.ModelSerializer):
    etudiant = EtudiantSerializer(read_only=True)
    
    class Meta:
        model = Inscription
        fields = '__all__'

class InscriptionCreateSerializer(serializers.Serializer):
    nom = serializers.CharField(max_length=100)
    prenom = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    sexe = serializers.CharField(max_length=1)
    age = serializers.IntegerField()
    telephone = serializers.CharField(max_length=20)
    niveau = serializers.CharField(max_length=255)
    niveau_personnalise = serializers.CharField(max_length=255, required=False, allow_blank=True)
    option_inscription = serializers.CharField(max_length=255)