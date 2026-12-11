from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from apps.account.models import User
from django.utils.translation import gettext_lazy as _

# Register your models here.

admin.register(User)
class UserUserAdmin(UserAdmin):

    fieldset = UserAdmin.fieldsets + (
       ("INFO SUPPLEMENTAIRE",{
           "fields" : ("role","phone","picture")
       })
      
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("INFO SUPPLEMTAIRE",{
            "fields" : ("email","role","phone")
        })
    )