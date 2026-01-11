""" Here we define the site View """

from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.db.models import Count
from datetime import datetime
from _ast import Try

##################################################################
#    Fonction permetant d'afficher la page d'accueil             #
##################################################################
def accueil(request):
    
    langue = 'Test'
    
    welcom = 'Bienvenue (Français)'
        
    return render(request, 'accueil.html',
                  {'langue': langue,
                   'welcom': welcom,} )