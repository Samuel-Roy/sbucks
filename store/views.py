from django.forms import ValidationError
from django.shortcuts import render, redirect
import django.http
from django.core.exceptions import ValidationError
from django.db import transaction
from django.contrib.auth.decorators import login_required

from .models import Product, Purchase
from accounts.models import Profile


@login_required
@transaction.atomic
def purchase(request, product_id):
    product = Product.objects.get(id=product_id)
    if product is None:
        return django.http.HttpResponseNotFound("Product with ID " + product_id + " not found!")
    
    profile = Profile.objects.select_for_update().get(user_id=request.user.id)

    new_profile_balance = profile.sbucks - product.current_price
    
    if new_profile_balance < 0:
        return django.http.HttpResponseNotAllowed("Not enough sbucks!")

    purchase = Purchase(user=request.user, product=product, price=product.current_price)

    # Validate purchase object
    try:
        purchase.full_clean()
    except ValidationError as e:
        return django.http.HttpResponseServerError(str(e))

    profile.sbucks = new_profile_balance
    product.stock_level -= 1

    # Persist to DB
    profile.save()
    purchase.save(force_insert=True)
    product.save()
    return redirect("store")

def store(request):
    product_list = Product.objects.all()
    context = {"product_list" : product_list}
    return render(request, "store.html", context)