from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import InscriptionForm
from django.contrib.auth import get_user_model
from django.contrib import messages
# Create your views here.

def loading_page(request) : 

    return render(
        request=request,
        template_name="loading.html",
        context={}
    )

def connexion(request) :

    if request.method == "POST" :

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request = request,
            username = username,
            password = password
        )

        if user is not None :
            login(request, user)
            return redirect("gestion:dashboard")

        else : 

            return render(
                request=request,
                template_name ="index.html",
                context = {
                    "erreur" : "Identifiants incorrects!"
                }
            )
        
    return render(
        request=request,
        template_name = 'index.html',
        context={}
    )



def deconnexion(request) :

    logout(request)

    return redirect("account:connexion")



def users(request) :

    user = get_user_model().objects.all()

    return render(
        request=request,
        template_name="users/users.html",
        context={
            "users" : user
        }
    )


def inscription(request) :

    if request.method == "POST" :

        form = InscriptionForm(request.POST, request.FILES or None)

        if form.is_valid() :

            form.save()
            messages.success(request, "Employe créé avec succès.")
            return redirect('gestion:dashboard')

    else :

        form = InscriptionForm()

    return render(
        request=request,
        template_name="users/ajout_utiliseur.html",
        context={
            "form" : form
        }
    )