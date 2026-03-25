from django.shortcuts import render

def login(request):
    return render(request, "login.html")

def home(request):
    return render(request, "home.html")

def stockedit(request):
    return render(request, "stockedit.html")

def aipredict(request):
    return render(request, "aipredict.html")


# ---------------- FORECAST ----------------
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .forecast import generate_forecast

@api_view(['GET'])
def forecast_api(request):
    forecast = generate_forecast()

    product = Product.objects.first()

    current_stock = product.current_stock if product else 0

    decision = stock_decision(current_stock, forecast)

    return Response({
        "product": product.product_id if product else None,
        "current_stock": current_stock,
        "forecast": forecast.tail(30).to_dict(orient='records'),
        "decision": decision
    })


def stock_decision(current_stock, forecast_df):
    next_7_days = forecast_df.head(7)['predicted_sales'].sum()

    if current_stock < next_7_days:
        return {
            "action": "ORDER",
            "quantity": int(next_7_days - current_stock)
        }

    return {"action": "HOLD"}


# ---------------- PRODUCT CRUD ----------------
from .models import Product
from .serializers import ProductSerializer


@api_view(['GET', 'POST'])
def product_list_create(request):
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)



@api_view(['PUT', 'DELETE'])
def product_update_delete(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"error": "Not found"})

    if request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    if request.method == 'DELETE':
        product.delete()
        return Response({"message": "Deleted"})