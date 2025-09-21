# config/views.py
from django.shortcuts import render
from django.http import HttpResponse

def index_view(request):
    return HttpResponse("Bienvenue sur l'application de l'Université de Parakou")

def form_view(request):
    return HttpResponse("Formulaire d'inscription")