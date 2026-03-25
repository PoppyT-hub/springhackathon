from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('',views.login_view, name="login" ),
    path('home',views.home, name="home"),
    path('stockedit',views.stockedit, name ="stockedit"),
    path('aipredict',views.aipredict, name="aipredict")
]
