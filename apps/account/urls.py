from django.urls import path
from apps.account.views import (connexion, deconnexion, loading_page, users, inscription)

app_name = "account"

urlpatterns = [
    path(route="loading/",view=loading_page, name="loading"),
    path(route="",view=connexion, name="connexion"),
    path(route="account/deconnexion", view=deconnexion, name="deconnexion"),
    path(route="account/inscription/", view=inscription, name="inscription"),
    path(route="account/users", view=users, name="users")
]