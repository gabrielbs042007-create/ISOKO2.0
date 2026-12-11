from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404, HttpRequest, HttpResponse
from apps.gestion.models import Product, Category, Supplier, Client
from apps.gestion.forms import ProductModelForm, SupplierModelForm, ClientModelForm
from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.account.models import User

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

    product = Product.objects.all().order_by("designation")

    return render(
        request=request,
        template_name="gestion/caisse/caisse.html",
        context={
            "products" : product
        }
    )



# ================== CLIENTS ==================
@login_required
def client(request) :

    client = Client.objects.all().order_by("fidelity")

    return render(
        request=request,
        template_name="gestion/clients/clients.html",
        context={
            "clients" : client
        }
    )

@login_required
def client_edit(request, pk) :

    client = get_object_or_404(Client,pk=pk)

    if request.method == "POST" :

        form = ClientModelForm(request.POST, instance=client)

        if form.is_valid() :

            form.save()
            redirect("gestion:client")

    else :

        form = ClientModelForm(instance=client)

    return render(
        request=request,
        template_name="gestion/clients/editer_client.html",
        context={
            "client" : client,
            "form" : form,
        }
    )

@login_required
def client_add(request) :


    if request.method == "POST" :

        form = ClientModelForm(request.POST)

        if form.is_valid() :
            form.save()

            return redirect("gestion:client")
        
    else :

        form = ClientModelForm()


    return render(
        request=request,
        template_name="gestion/clients/ajouter_client.html",
        context={
            "form": form,
        }
    )


# ==================== FOURNISSEURS ====================
@login_required
def supplier(request) :

    supplier = Supplier.objects.all().order_by("name")

    return render(
        request=request,
        template_name="gestion/fournisseurs/fournisseurs.html",
        context={
            "suppliers" : supplier
        }
    )


@login_required
def supplier_add(request) :


    if request.method == "POST" :

        form = SupplierModelForm(request.POST)

        if form.is_valid() :
            form.save()

            return redirect("gestion:supplier")
        
    else :

        form = SupplierModelForm()


    return render(
        request=request,
        template_name="gestion/fournisseurs/ajout_fournisseur.html",
        context={
            "form": form,
        }
    )


# ====================== PARAMETRES ======================
@login_required
def settings(request) :

    user = User.objects.all().order_by("username")

    return render(
        request=request,
        template_name="gestion/parametres/parametres.html",
        context={
            "users" : user
        }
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

            return redirect("gestion:product")
        
    else :

        form = ProductModelForm()


    return render(
        request=request,
        template_name="gestion/produits/ajouter_produit.html",
        context={
            "form": form,
            "categories" : category
        }
    )

@login_required
def product_edit(request, pk) :

    product = get_object_or_404(Product,pk=pk)
    category = Category.objects.all().order_by("name")

    if request.method == "POST" :

        form = ProductModelForm(request.POST, instance=product)

        if form.is_valid() :

            form.save()
            redirect("gestion:product")

    else :

        form = ProductModelForm(instance=product)

    return render(
        request=request,
        template_name="gestion/produits/editer_produit.html",
        context={
            "product" : product,
            "form" : form,
            "categories" : category
        }
    )

@login_required
def product_delete(request):

    if request.method == "POST" :

        pk = request.POST["pk"] 
        product = get_object_or_404(Product, pk=pk)

        product.delete()
        messages.success(request,f"le produit {{product.designation}} a ete supprimer")

    else :
        raise Http404("Page introuvable")






    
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

