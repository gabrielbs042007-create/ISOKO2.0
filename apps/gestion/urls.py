from django.urls import path
from apps.gestion.views import (
    dashboard, case, client, 
    supplier, settings, 
    product, report, stock,
    product_add, category, supplier_add, product_edit, product_delete, client_edit, client_add
    )


app_name = "gestion"


urlpatterns = [
    path(route="gestion/dashboard/",view=dashboard, name="dashboard"),

    # caisse
    path(route="gestion/case/",view=case, name="case"),

    # clients
    path(route="gestion/client/", view=client, name="client"),
    path(route="gestion/client_add", view=client_add, name="client_add"),
    path(route="gestion/client/<int:pk>/edit", view=client_edit, name="client_edit"),

    # fournisseurs
    path(route="gestion/supplier/",view=supplier, name="supplier"),
    path(route="gestion/supplier-add/", view=supplier_add, name="supplier_add"),

    # parametres
    path(route="gestion/settings/", view=settings, name="settings"),

    # produits
    path(route="gestion/product/", view=product, name="product"),
    path(route="gestion/product_add", view=product_add, name="product_add"),
    path(route="gestion/product/<int:pk>/edit", view=product_edit, name="product_edit"),
    path(route="gestion/product_delete", view=product_delete, name="product_delete"),

    # rapport
    path(route="gestion/rapport/", view=report, name="report"),

    # stock
    path(route="gestion/stock/", view=stock, name="stock"),

    # category
    path(route="gestion/category-index", view=category, name="category"),


]