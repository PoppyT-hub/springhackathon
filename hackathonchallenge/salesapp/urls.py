from django.contrib import admin
from django.urls import path
from . import views
from .views import forecast_api
from .views import product_list_create, product_update_delete

urlpatterns = [
    path('',views.login, name="login" ),
    path('home',views.home, name="home"),
    path('stockedit',views.stockedit, name ="stockedit"),
    path('aipredict',views.aipredict, name="aipredict"),
    path('forecast/', forecast_api),
    path('products/', product_list_create),
    path('products/<int:pk>/', product_update_delete),
    
]
