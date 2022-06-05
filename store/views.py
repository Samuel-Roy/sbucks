from django.forms import ValidationError
from django.shortcuts import render, redirect
from django.core.exceptions import ValidationError
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Product, Purchase
from accounts.models import Profile

@login_required
def purchases(request):
    purchases = Purchase.objects.filter(user=request.user).order_by('-time')
    return render(request, "purchases.html", {"purchase_list": purchases})

@login_required
@transaction.atomic
def do_purchase(request, product_id):
    product = Product.objects.get(id=product_id)
    if product is None:
        messages.error(request, "Product with ID " + product_id + " not found!")
        return redirect("store")
    
    profile = Profile.objects.select_for_update().get(user_id=request.user.id)

    new_profile_balance = profile.sbucks - product.current_price
    
    if new_profile_balance < 0:
        messages.error(request, "Not enough sbucks!")
        return redirect("store")

    purchase = Purchase(user=request.user, product=product, price=product.current_price)

    # Validate purchase object
    try:
        purchase.full_clean()
    except ValidationError as e:
        messages.error(str(e))
        return redirect(request, "store")

    profile.sbucks = new_profile_balance
    product.stock_level -= 1

    # Persist to DB
    profile.save()
    purchase.save(force_insert=True)
    product.save()
    
    messages.success(request, "Successfully Purchase 1 " + product.name + "!\nPlease collect from " + product.location.description)
    return redirect("store")

def store(request):
    product_list = Product.objects.order_by('name')
    context = {"product_list" : product_list}
    return render(request, "store.html", context)