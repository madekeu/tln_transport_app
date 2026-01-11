"""tln_transport URL Configuration"""

from django.contrib import admin
from django.urls import path
from tln_transport.views import accueil

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', accueil),
    path('accueil', accueil),
]