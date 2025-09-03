
from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from .models import Product

# Create your views here.
# This view return ‘store/aboutus.html’ file.

def aboutus(request):
    return render(request, 'store/aboutus.html', {'title': 'About phones'})


def reviews(request):
    return render(request, 'store/reviews.html', {'title': 'Customer Reviews'})

def storehome(request):
    return render(request, 'store/storehome.html', {'title': 'Store Home'})

def sitehome(request):
    return render(request, 'store/sitehome.html', {'title': 'Site Home'})

def shop(request):
    products = Product.objects.all()
    return render(request, 'store/shop.html', {'products': products , 'title': 'All Phones'})

def product(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'store/product.html', {'product' : product, 'title': product.name })
