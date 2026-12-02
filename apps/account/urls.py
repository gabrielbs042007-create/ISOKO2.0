from django.urls import path
from apps.account.views import (connexion, deconnexion)

app_name = "account"

urlpatterns = [

    path(route="",view=connexion, name="connexion"),
    path(route="account/deconnexion", view=deconnexion, name="deconnexion")
]