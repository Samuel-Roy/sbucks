from django.shortcuts import render

from .models import Product

def store(request):
    product_list = Product.objects.all()
    context = {"product_list" : product_list}
    return render(request, "store.html", context)