""" Here we define the site View """

from geopy.geocoders import Nominatim
from math import radians, cos, sin, asin, sqrt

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
from tln_transport.forms import LoginForm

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
            
            return render(request,'espaceAbonne.html'
                          ,{'logged_user': logged_user}
                            )
            
        else:
            return render(request, 'login.html', {'form': form})
        
        # Le formulaire n'a pas été envoyé
    else:
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

##################################################################
#    Fonction permetant de se connecter à l'espace abonnés       #
##################################################################

def geocode_address(address):
    geolocator = Nominatim(user_agent="distance_calculator")
    location = geolocator.geocode(address)
    if not location:
        raise ValueError("Adresse introuvable : {address}")
    return location.latitude, location.longitude

def haversine_distance(coord1, coord2):
    # Rayon de la Terre en kilomètres
    R = 6371.0

    lat1, lon1 = coord1
    lat2, lon2 = coord2

    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    c = 2 * asin(sqrt(a))

    return R * c

def distance_between_addresses(address1, address2):
    # Réccupération des adresses
    coord1 = geocode_address(address1)
    coord2 = geocode_address(address2)
    # Calcul de la distance
    return haversine_distance(coord1, coord2)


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
    devisTmpInfos = DevisTmpForm(request.GET)
    email=request.GET['email']
    adresseDepart=request.GET['adresseDepart']
    adresseDestination=request.GET['adresseDestination']    
    distance_km = round(distance_between_addresses(adresseDepart, adresseDestination),3)
    TypeHabitation=request.GET['typeHabitation']
    superficie=request.GET['superficie']
    nbrPieces=request.GET['nbrPieces']    
    accessibilite=request.GET['accessibilite']
    dateSouhaite=request.GET['dateSouhaite']
    if 'optChargDecharg' in request.GET:
        optChargDecharg=request.GET['optChargDecharg']
    else :
        optChargDecharg='off'
    if 'optTransport' in request.GET:        
        optTransport=request.GET['optTransport']
    
    else :
        optTransport='off'
    if 'optFourniture' in request.GET:  
        optFourniture=request.GET['optFourniture']
    else :
        optFourniture='off'
        
    return render(request, 'devisTmp.html',
                  { 'error': error ,
                    'page': page,
                    'email': email,
                    'adresseDepart': adresseDepart,
                    'adresseDestination': adresseDestination,
                    'distance_km': distance_km,
                    'devisTmpInfos': devisTmpInfos,     
                    'TypeHabitation': TypeHabitation,    
                    'superficie': superficie,   
                    'nbrPieces': nbrPieces,                           
                    'accessibilite': accessibilite, 
                    'dateSouhaite': dateSouhaite, 
                    'optChargDecharg': optChargDecharg, 
                    'optTransport': optTransport, 
                    'optFourniture': optFourniture, 
                    } )