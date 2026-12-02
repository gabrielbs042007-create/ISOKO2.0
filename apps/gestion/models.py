from django.db import models
from django.utils.translation import gettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField
from apps.account.models import User

# Create your models here.



class Client(models.Model) :


    first_name = models.CharField(max_length=50, verbose_name=_("nom client"))
    last_name = models.CharField(max_length=50, verbose_name=_("prenom client"))
    phone = PhoneNumberField(region="BI", blank=True, verbose_name=_("telephone client"))
    email = models.EmailField(unique=True,verbose_name=_("email client"))
    fidelity = models.CharField(max_length=100,blank=True, verbose_name=_("fidelite"))

    class Meta :

        ordering = ['first_name']
        verbose_name = _("client")
        verbose_name_plural = _("clients")
        db_table = _("client")

    def __str__(self):
        return f"{self.first_name} - {self.last_name} : {self.fidelity}"






class Case(models.Model):

    number = models.IntegerField(verbose_name=_("numero caisse"))

    class Meta :
        verbose_name = _("case")
        verbose_name_plural = _("cases")
        db_table = _("case")
        
    def __str__(self):
        return f"{self.number}"
    


class Category(models.Model):

    name = models.CharField(max_length=100, verbose_name=_("nom categorie"))

    class Meta :
        verbose_name = _("category")
        verbose_name_plural = _("categories")
        db_table = _("category")
        
    def __str__(self):
        return f"{self.name}"

class Product(models.Model):

    designation = models.CharField(max_length=100, verbose_name=_("designation"))
    unit_price = models.DecimalField(verbose_name=_("prix unitaire"))
    stock_quantity = models.PositiveIntegerField(verbose_name=_("quantite stock"))
    alert = models.IntegerField(verbose_name=_("seuil alerte"), blank=True, null=True)
    category = models.ForeignKey(to=Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="product", verbose_name=_("categorie produit"))

    class Meta :
        verbose_name = _("product")
        verbose_name_plural = _("products")
        db_table = _("product")
        
    def __str__(self):
        return f"{self.designation} : {self.unit_price}"



class Sale(models.Model):

    class CurrencyChoise(models.TextChoices):
        BIF = "BIF", _("Franc burundais")
        USD = "USD", _("Dollar US")
        EUR = "EUR", _("Euro")

    sale_date = models.DateTimeField(auto_now_add=True,verbose_name=_("date/heure vente"))
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("montant"))
    currency = models.CharField(max_length=5, choices=CurrencyChoise.choices, default=CurrencyChoise.BIF, verbose_name=_("devise"))
    case = models.ForeignKey(to=Case, on_delete=models.SET_NULL, null=True, blank=True, related_name="sales", verbose_name=_("caisse"))
    employed = models.ForeignKey(to= User, on_delete=models.SET_NULL, null=True, blank=True, related_name="sales", verbose_name=_("employe"))
    client = models.ForeignKey(to=Client, on_delete=models.SET_NULL, null=True, blank=True, related_name="sales", verbose_name=_("acheteur"))


    class Meta :

        ordering = ['sale_date']
        verbose_name = _("sale")
        verbose_name_plural = _("sales")
        db_table = _("sale")
        
    def __str__(self):
        return f"{self.quantity} {self.product} ({self.total_amount})"


class SaleProduct(models.Model):

    sale = models.ForeignKey(to=Sale, on_delete=models.CASCADE, related_name="sale_products", verbose_name=_("vente"))
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE, related_name="product_sales", verbose_name=_("produit"))
    quantity = models.PositiveIntegerField(verbose_name=_("quantite vendue"))
    unit_price = models.DecimalField(verbose_name=_("prix unitaire"))

    class Meta :

        ordering = ['sale']
        verbose_name = _("sale product")
        verbose_name_plural = _("sale products")
        db_table = _("sale_product")
        
    def __str__(self):
        return f"{self.quantity} {self.product} ({self.unit_price})"

    

class Supplier(models.Model):

    name = models.CharField(max_length=50, verbose_name=_("nom fournisseur"))
    address = models.CharField(max_length=100, verbose_name=_("adresse fournisseur"))
    phone = PhoneNumberField(region="BI", verbose_name=_("telephone fournisseur"))
    email = models.EmailField(unique=True, verbose_name=_("email fournisseur"))

    class Meta :

        ordering = ['name']
        verbose_name = _("fournisseur")
        verbose_name_plural = _("fournisseurs")
        db_table = _("fournisseur")
    
    def __str__(self):
        return f"{self.name} : {self.phone}"


class Order(models.Model):

    class OrderStatus(models.TextChoices):
        PENDING = "PENDING", _("EN ATTENTE")
        DELIVERED = "DELIVERED", _("LIVREE")
        CANCELLED = "CANCELLED", _("ANNULEE")

    order_date =  models.DateField(verbose_name=_("date commande"))
    status = models.CharField(max_length=10, choices=OrderStatus.choices, default= OrderStatus.PENDING, verbose_name=_("statut commande"))
    supplier = models.ForeignKey(to=Supplier, on_delete=models.SET_NULL, null=True, blank=True, related_name="orders", verbose_name=_("fornisseur"))

    class Meta :

        ordering =['order_date']
        verbose_name = _("order")
        verbose_name_plural = _("orders")
        db_table = _("order")
        
    def __str__(self):
        return f"{self.order_date} - {self.supplier} : {self.status}"


class OrderProduct(models.Model):

    order = models.ForeignKey(to=Order, on_delete=models.CASCADE, related_name="order_products", verbose_name=_("commande"))
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE, related_name="product_orders", verbose_name=_("produit"))
    quantity = models.PositiveIntegerField(verbose_name=_("quantite commandee"))
    unit_price = models.DecimalField(verbose_name=_("prix unitaire"))

    class Meta :

        ordering = ['order']
        verbose_name = _("order product")
        verbose_name_plural = _("order products")
        db_table = _("order_product")
        
    def __str__(self):
        return f"{self.quantity} {self.product} ({self.unit_price})"