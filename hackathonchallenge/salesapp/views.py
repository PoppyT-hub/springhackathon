from django.shortcuts import render
def login(request):
    return render(request, "login.html")
def home(request):
    return render(request, "home.html")
def stockedit(request):
    return render(request, "stockedit.html")
def aipredict(request):
    return render(request, "aipredict.html")
# Create your views here.
