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
    

class InfoGen(models.Model) :

    DEVICE_CHOICES =[
        ("FBu",_("Franc Burundais")),
        ("USD",_("Dollar Americain")),
        ("EUR",_("Euro")),
        ("Fc",_("Franc Congolais"))
    ] 

    logo = models.ImageField(upload_to="logo_app/", null=True, blank=True, verbose_name=_("logo application"))
    name = models.CharField(max_length=50, verbose_name="nom application")
    device = models.CharField(max_length=5, choices=DEVICE_CHOICES, verbose_name=_("devise monnaitaire"))
    tax_ration = models.DecimalField(verbose_name=_("taux taxe"))
    address = models.CharField(max_length=100, verbose_name=_("adresse maison"))
    phone = PhoneNumberField(region="BI", verbose_name=_("telephone utilisateur"), blank=True)



