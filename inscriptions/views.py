from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Etudiant, Inscription
from .serializers import InscriptionSerializer, InscriptionCreateSerializer
from django.shortcuts import render

def index_view(request):
    return render(request, 'index.html')

def form_view(request):
    return render(request, 'form.html')

class InscriptionViewSet(viewsets.ModelViewSet):
    queryset = Inscription.objects.all()
    serializer_class = InscriptionSerializer

    @action(detail=False, methods=['post'])
    def creer_inscription(self, request):
        serializer = InscriptionCreateSerializer(data=request.data)
        
        if serializer.is_valid():
            data = serializer.validated_data
            
            # Vérifier si l'étudiant existe déjà
            try:
                etudiant = Etudiant.objects.get(email=data['email'])
            except Etudiant.DoesNotExist:
                # Créer un nouvel étudiant
                etudiant = Etudiant.objects.create(
                    nom=data['nom'],
                    prenom=data['prenom'],
                    email=data['email'],
                    sexe=data['sexe'],
                    age=data['age'],
                    telephone=data['telephone']
                )
            
            # Déterminer l'année académique
            annee_courante = timezone.now().year
            annee_academique = f"{annee_courante}-{annee_courante + 1}"
            
            # Créer l'inscription
            inscription = Inscription.objects.create(
                etudiant=etudiant,
                niveau=data['niveau'],
                niveau_personnalise=data.get('niveau_personnalise', ''),
                option_inscription=data['option_inscription'],
                annee_academique=annee_academique
            )
            
            return Response(
                {
                    'message': 'Inscription créée avec succès', 
                    'id': inscription.id,
                },
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)