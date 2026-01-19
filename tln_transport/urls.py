"""tln_transport URL Configuration"""

from django.contrib import admin
from django.urls import path
from tln_transport.views import accueil
from tln_transport.views import devisTmp
from tln_transport.views import login
from tln_transport.views import espaceAbonne

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', accueil),
    path('accueil', accueil),
    path('devisTmp', devisTmp),
    path('login', login),
    path('espaceAbonne', espaceAbonne),
]