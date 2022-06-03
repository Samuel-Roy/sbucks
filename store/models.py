from itertools import product
from django.db import models
from django.contrib.auth.models import User

# TODO
# class ProductLocations(models.Model):

class Location(models.Model):
    description = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.description

class Product(models.Model):
    name = models.CharField(max_length=50, unique=True)
    current_price = models.IntegerField()
    location = models.ForeignKey(Location, on_delete=models.RESTRICT)
    stock_level = models.IntegerField()

    def __str__(self) -> str:
        return self.name + ": " + str(self.current_price) + " SBUCKS"

class Purchase(models.Model):
    time = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    product = models.ForeignKey(Product, on_delete=models.RESTRICT)
    price = models.IntegerField()

    def __str__(self) -> str:
        return str(self.time) + ", " + self.user.username + ", " + self.product.name
