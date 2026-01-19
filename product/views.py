from django.shortcuts import render

from .models import Product
# Create your views here.


"""
delect * from product;
"""


def home(request):
    return render(request, "base.html")

def product_list(request):
    products = Product.objects.all()
    return render(request, "products/product_list.html", context={"products": products})

def product_detail(request, product_id):
    product = Product.objects.filter(id=product_id).first()
    return render(request, "products/product_detail.html", context={"product": product})



