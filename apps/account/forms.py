
from django import forms
from django.utils.translation import  gettext_lazy as _
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

class InscriptionForm(UserCreationForm) :

    class Meta :

        model = get_user_model()

        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'role', 'picture']
         