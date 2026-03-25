from django.shortcuts import render
from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    form = AuthenticationForm()
    return render(request, "login.html", {"form": form})
def home(request):
    return render(request, "home.html")
def stockedit(request):
    return render(request, "stockedit.html")
def aipredict(request):
    return render(request, "aipredict.html")

