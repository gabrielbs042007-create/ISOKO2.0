from django.urls import path
from apps.gestion.views import (
    dashboard, case, client, 
    supplier, settings, 
    product, report, stock,
    product_add, category,
    )


app_name = "gestion"


urlpatterns = [
    path(route="gestion/dashboard/",view=dashboard, name="dashboard"),

    # caisse
    path(route="gestion/case/",view=case, name="case"),

    # clients
    path(route="gestion/client/", view=client, name="client"),

    # fournisseurs
    path(route="gestion/supplier/",view=supplier, name="supplier"),

    # parametres
    path(route="gestion/settings/", view=settings, name="settings"),

    # produits
    path(route="gestion/product/", view=product, name="product"),
    path(route="gestion/product_add", view=product_add, name="product_add"),

    # rapport
    path(route="gestion/rapport/", view=report, name="report"),

    # stock
    path(route="gestion/stock/", view=stock, name="stock"),

    # category
    path(route="gestion/category-index", view=category, name="category"),


]