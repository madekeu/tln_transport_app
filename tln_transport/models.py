'''
Created on 14 jan. 2026

@author: Ulrich
'''
#-*- coding: utf-8 -*-

from django.db import models

class Utilisateurs(models.Model):
    nom = models.CharField(max_length=30)
    prenom = models.CharField(max_length=30)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    password = models.CharField(max_length=32)
    statut = models.CharField(max_length=10, default = 'inactif')
    profession = models.CharField(max_length=30)
    friends = models.ManyToManyField('self')
    titre = 'generic'

class Admin(Utilisateurs):
    titre ='Admin'
    
class Validateurs(Utilisateurs):
    titre='Validateur'

class DevisTmp(models.Model):
    #email              = models.ForeignKey('Utilisateurs', on_delete=models.CASCADE)
    email              = models.EmailField()
    adresseDepart      = models.TextField(max_length=200)
    adresseDestination = models.TextField(max_length=200)
    TypeHabitation     = models.CharField(max_length=50)
    superficie         = models.IntegerField(10)
    nbrPieces          = models.IntegerField(10)
    accessibilite      = models.CharField(max_length=50)
    dateSouhaite       = models.DateField()
    dateCreation       = models.DateField()
    optChargDecharg    = models.IntegerField(1) 
    optTransport       = models.IntegerField(1)
    optFourniture      = models.IntegerField(1)  
    distance           = models.FloatField()
    
class RefTarifs(models.Model):
    distanceMin      = models.IntegerField(10)
    distanceMax      = models.IntegerField(10)
    TypeHabitation     = models.CharField(max_length=50)
    superficie         = models.IntegerField(10)
    nbrPieces          = models.IntegerField(10)
    accessibilite      = models.CharField(max_length=50)
    dateCreation       = models.DateField()
    optChargDecharg    = models.IntegerField(1)
    optTransport       = models.IntegerField(1)
    optFourniture      = models.IntegerField(1)
    tarif              = models.FloatField()