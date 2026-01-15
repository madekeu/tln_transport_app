'''
Created on 14 jan. 2026

@author: Ulrich
'''
#-*- coding: utf-8 -*-

from django.db import models
from django.template.defaultfilters import default
from pip._vendor.rich.themes import DEFAULT
from timeit import default_number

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

class DevisTmp(models.Model):
    email              = models.ForeignKey('Utilisateurs', on_delete=models.CASCADE)
    adresseDepart      = models.TextField(max_length=2000)
    adresseDestination = models.TextField(max_length=2000)
    TypeHabitation     = models.CharField(max_length=50)
    superficie         = models.IntegerField(10)
    nbrPieces          = models.IntegerField(10)
    accessibilite      = models.CharField(max_length=50)
    dateSouhaite       = models.DateField()
    dateCreation       = models.DateField()
    optChargDecharg    = models.IntegerField(1)
    optTransport       = models.IntegerField(1)
    optFourniture      = models.IntegerField(1)