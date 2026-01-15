'''
Created on 14 janv. 2026

@author: Ulrich
'''
#-*- coding: utf-8 -*-

from django import forms

from tln_transport.models import DevisTmp

class DevisTmpForm(forms.ModelForm):
    class Meta:
        model  = DevisTmp
        exclude = ('friends',)