from django.shortcuts import render, redirect
# from django.http import Http404, HttpRequest, HttpResponse
from apps.gestion.models import Product, Category
from apps.gestion.forms import ProductModelForm
from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required
def dashboard(request) :

    return render(
        request=request,
        template_name="gestion/dashboard.html",
        context={}
    )

# ============== CAISSE ==============
@login_required
def case(request) :

    return render(
        request=request,
        template_name="gestion/caisse/caisse.html",
        context={}
    )



# ================== CLIENTS ==================
@login_required
def client(request) :

    return render(
        request=request,
        template_name="gestion/clients/clients.html",
        context={}
    )


# ==================== FOURNISSEURS ====================
@login_required
def supplier(request) :

    return render(
        request=request,
        template_name="gestion/fournisseurs/fournisseurs.html",
        context={}
    )


# ====================== PARAMETRES ======================
@login_required
def settings(request) :

    return render(
        request=request,
        template_name="gestion/parametres/parametres.html",
        context={}
    )



# ===================== PRODUITS =====================
@login_required
def product(request) :

    product = Product.objects.all().order_by("designation")
    category = Category.objects.all().order_by("name")
    stock_value = Product.objects.aggregate(total=Sum(ExpressionWrapper(F('unit_price') * F('stock_quantity'), output_field=DecimalField() )))['total'] or 0


    return render(
        request=request,
        template_name="gestion/produits/produits.html",
        context={
            "products" : product,
            "categories" : category,
            "stock_value" : stock_value
        }
    )

@login_required
def product_add(request) :

    category = Category.objects.all().order_by("name")

    if request.method == "POST" :

        form = ProductModelForm(request.POST)

        if form.is_valid() :
            form.save()

            return redirect("product")
        
    else :
        print("no valid form")
        form = ProductModelForm()


    return render(
        request=request,
        template_name="gestion/produits/ajouter_produit.html",
        context={
            "form": form,
            "categories" : category
        }
    )

# =================== categories==

@login_required
def category(request) :

    category = Category.objects.all().order_by("name")

    return render(
        request=request,
        template_name="gestion/categories/categories.html",
        context={
            "categories": category
        }
    )




# ===================== RAPPORT ========================
@login_required
def report(request) :

    return render(
        request=request,
        template_name="gestion/rapport/rapport.html",
        context = {}
    )

# =================== STOCK =================
@login_required
def stock(request) :

    return render(
        request=request,
        template_name="gestion/stock/stock.html",
        context={}
    )

