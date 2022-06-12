from django.contrib import admin
from .models import Product, Location, Purchase, Deposit

admin.site.register([Product, Location, Purchase, Deposit])