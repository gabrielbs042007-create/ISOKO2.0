from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

# Create your views here.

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