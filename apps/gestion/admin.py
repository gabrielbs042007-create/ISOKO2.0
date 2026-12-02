from django.contrib import admin
from apps.gestion.models import Client, Case, Product, Sale, Supplier, Category, Order

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    ...


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    ...

@admin.register(Product)
class SaleAdmin(admin.ModelAdmin):
    ...

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    ...

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    ...

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    ...

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    ...