from django.contrib import admin
from .models import Product, Location, Purchase

admin.site.register([Product, Location, Purchase])