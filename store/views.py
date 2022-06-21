from django.forms import ValidationError
from django.shortcuts import render, redirect
from django.core.exceptions import ValidationError
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from .models import Product, Purchase, Deposit
from accounts.models import Profile
from .forms import DepositForm

def get_deposit(request, deposit_id):
    deposit = Deposit.objects.select_for_update().get(id=deposit_id, status=Deposit.PENDING)

    if deposit is None:
        messages.error(request, f"Unable to find pending deposit id: {deposit_id}")

    return deposit

@login_required
@staff_member_required
@transaction.atomic
def approve_deposit(request, deposit_id):
    deposit = get_deposit(request, deposit_id)
    if deposit is not None:
        deposit.status = Deposit.APPROVED
        deposit.user.profile.sbucks += deposit.deposit_amount_sbucks

        deposit.save()
        deposit.user.profile.save()

        messages.success(request, "Successfully Approved Deposit")

    return redirect("deposit_approvals")
    
@login_required
@staff_member_required
@transaction.atomic
def reject_deposit(request, deposit_id):
    deposit = get_deposit(request, deposit_id)
    if deposit is not None:
        deposit.status = Deposit.REJECTED

        deposit.save()
        
        messages.success(request, "Successfully Rejected Deposit")

    return redirect("deposit_approvals")

@login_required
@staff_member_required
def deposit_approvals(request):
    deposits = Deposit.objects.filter(status=Deposit.PENDING).order_by('-time')
    return render(request, "deposit_approvals.html", {"deposit_list": deposits})

@login_required
def deposit(request):
    form = DepositForm()
    deposits = Deposit.objects.filter(user=request.user).order_by('-time')
    return render(request, "deposit.html", {"deposit_list": deposits, "deposit_form": form})

@login_required
def do_deposit(request):

    if request.method == 'GET':
        return redirect("deposit")

    if Deposit.objects.filter(user=request.user, status=Deposit.PENDING).count() >= 3:
        messages.error(request, "Too many pending deposits")
        return redirect("deposit")

    form = DepositForm(request.POST)
    if form.is_valid():
        aud_amount = form.cleaned_data['deposit_amount_aud']
        deposit = Deposit(
            user=request.user,
            deposit_amount_aud=aud_amount,
            deposit_amount_sbucks=aud_amount * 100,
            status=Deposit.PENDING
        )
        deposit.save(force_insert=True)
        messages.success(request, "Deposit Request successfully submitted!")
    else:
        messages.error(request, "Issue submitting deposit request!")

    return redirect("deposit")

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
        return redirect("store")

    profile.sbucks = new_profile_balance
    product.stock_level -= 1

    # Persist to DB
    profile.save()
    purchase.save(force_insert=True)
    product.save()
    
    messages.success(request, "Successfully Purchase 1 " + product.name + "!\nPlease collect from " + product.location.description)
    return redirect("store")

def store(request):
    product_list = Product.objects.filter(is_active=True).order_by('name')
    context = {"product_list" : product_list}
    return render(request, "store.html", context)