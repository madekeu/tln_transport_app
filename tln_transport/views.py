""" Here we define the site View """

from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.db.models import Count
from datetime import datetime
from _ast import Try
from tln_transport.models import Utilisateurs
from tln_transport.models import DevisTmp
from tln_transport.forms import LoginForm
from tln_transport.forms import Utilisateurs
from tln_transport.forms import DevisTmpForm

##################################################################
#    Fonction permetant de se connecter à l'espace abonnés       #
##################################################################
def login(request):
    # Teste si formulaire a été envoyés
    if len(request.POST) > 0:
        form = LoginForm(request.POST)
        
        # Teste si le formulaire est valide
        if form.is_valid():
            
            user_email = form.cleaned_data['email']
            logged_user = Utilisateurs.objects.get(email=user_email)
            request.session['logged_user_id'] = logged_user.id
            
            return redirect('/espaceAbonne?page=accueil')
            
        else:
            return render(request, 'login.html', {'form': form})
        
        # Le formulaire n'a pas été envoyé
    else:
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

##################################################################
#    Fonction permetant d'afficher la page d'accueil             #
##################################################################
def accueil(request):
    
    error = ' '
    page = 'accueil'
        
    return render(request, 'accueil.html',
                  { 'error': error ,
                    'page': page,} )
    
##################################################################
#    Fonction permetant d'afficher le Devis calculé             #
##################################################################
def devisTmp(request):
    
    error = ''
    page = 'devisTmp'
        
    return render(request, 'devisTmp.html',
                  { 'error': error ,
                    'page': page,} )