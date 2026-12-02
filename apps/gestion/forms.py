from django import forms
from django.utils.translation import gettext_lazy as _
from apps.gestion.models import Client, Case, Category, Product, Sale, SaleProduct, Supplier, Order, OrderProduct



class ProductModelForm(forms.ModelForm) :

    class Meta:

       model = Product
       fields = ['designation','unit_price','stock_quantity','alert','category']