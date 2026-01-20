from django.shortcuts import render
from .models import Product
from product.form import ProductFrom
from django.http import HttpResponse
# Create your views here.


"""
ыelect * from product;
"""

"""
select * from product ILIKE where = "%phone%"
"""



"""
insert into product (name, discription, price) values ('name', 'discription', 100)

"""


# GET - для просмотра данных
# POST = для отправки данных
# PUT - для обновления данныз
# PATCH - для обновления частичных данных
# DELETE - для удаления

def home(request):
    if request.method == "GET":
        return render(request, "base.html")
    return render(request, "base.html")

def product_list(request):
    if request.method == "GET":
        products = Product.objects.all()
        return render(request, "products/product_list.html", context={"products": products})

def product_detail(request, product_id):
    if request.method == "GET":
        product = Product.objects.filter(id=product_id).first()
        return render(request, "products/product_detail.html", context={"product": product})



def product_create_view(request):
    if request.method == "Get":
        form = ProductFrom()
        return render(request, "products/product_create.html", context={"form": form})
    elif request.method == "POST":
        form = ProductFrom(request.POST, request.FILES)
        if form.is_valid():
           print(form.clean_data)
           Product.objects.create(
               name=form.cleaned_data["name"],
               description=form.cleaned_data["description"],
               price=form.cleaned_data["price"],
               photo=form.cleaned_data["photo"],

           )
           return HttpResponse("Product created")