'''
Created on 14 janv. 2026

@author: Ulrich
'''
#-*- coding: utf-8 -*-

from django import forms
from tln_transport.models import Utilisateurs
from tln_transport.models import DevisTmp
from tln_transport.models import RefTarifs
from tln_transport.models import Admin
from tln_transport.models import Validateurs

class LoginForm(forms.Form):
    email = forms.EmailField(label='Courriel')
    password = forms.CharField(label='Mot de passe',
                                    widget = forms.PasswordInput)
    
    def clean(self):
        cleaned_data = super (LoginForm, self).clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")
        
        #Vérifier que les deux champs sont valide
        if email and password:
            result = Utilisateurs.objects.filter(password=password,
                                           email=email)
            if len(result) != 1:
                raise forms.ValidationError("Adresse de courriel ou mot de passe eronné.")
        return cleaned_data

class LoginForm(forms.Form):
    email = forms.EmailField(label='Courriel')
    password = forms.CharField(label='Mot de passe',
                                    widget = forms.PasswordInput)
    
    def clean(self):
        cleaned_data = super (LoginForm, self).clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")
        
        #Vérifier que les deux champs sont valide
        if email and password:
            result = Utilisateurs.objects.filter(password=password,
                                           email=email)
            if len(result) != 1:
                raise forms.ValidationError("Adresse de courriel ou mot de passe eronné.")
        return cleaned_data

class DevisTmpForm(forms.ModelForm):
    class Meta:
        model  = DevisTmp
        exclude = ('friends',)
        
class RefTarifForm(forms.ModelForm):
    class Meta:
        model  = RefTarifs
        exclude = ('friends',)

class AdminProfileForm(forms.ModelForm):
    email=forms.CharField(widget=forms.EmailInput)
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model  = Admin
        exclude = ('friends',)
        
class ValidateurProfileForm(forms.ModelForm):
    email=forms.CharField(widget=forms.EmailInput)
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model  = Validateurs
        exclude = ('friends',)
        