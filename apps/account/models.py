from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.

class User(AbstractUser) :

    ROLE_CHOICES = [
        ("admin", _("Administrateur")),
        ("manager", _("Gestionnaire")),
        ("cashier", _("CAISSIER"))
    ]
    email = models.EmailField(unique=True)
    phone = PhoneNumberField(region="BI", verbose_name=_("telephone utilisateur"), blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, verbose_name=_("role utilisateur"))
    picture = models.ImageField(upload_to="profileImage/", null=True, blank=True, verbose_name=_("avatar utilisateur"))

    
    def __str__(self):
        return f"{self.username} : {self.role}"



