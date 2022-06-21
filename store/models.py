from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Deposit(models.Model):
    PENDING = 'PD'
    APPROVED = 'AP'
    REJECTED = 'RJ'
    PRE_APPROVED = 'PA'

    DEPOSIT_STATUSES = (
        (PENDING, 'PENDING'),
        (APPROVED, 'CONFIRMED'),
        (REJECTED, 'REJECTED'),
        (PRE_APPROVED, 'PRE-APPROVED'),
    )

    time = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    deposit_amount_aud = models.IntegerField(validators=[MinValueValidator(1)])
    deposit_amount_sbucks = models.IntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=2, \
                              choices=DEPOSIT_STATUSES, \
                              default=PENDING)

    def __str__(self) -> str:
        return f"{self.user.first_name} {self.user.last_name}: \
            ${str(self.deposit_amount_aud)} ({self.status})"

class Location(models.Model):
    description = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.description

class Product(models.Model):
    name = models.CharField(max_length=50, unique=True)
    sub_heading = models.CharField(max_length=50, blank=True)
    description = models.CharField(max_length=255, blank=True)
    current_price = models.IntegerField(validators=[MinValueValidator(0)])
    location = models.ForeignKey(Location, on_delete=models.RESTRICT)
    stock_level = models.IntegerField(default=0)
    warehouse_level = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name + ": " + str(self.current_price) + " SBUCKS, Qty: " + str(self.stock_level)

class Purchase(models.Model):
    time = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    product = models.ForeignKey(Product, on_delete=models.RESTRICT)
    price = models.IntegerField()

    def __str__(self) -> str:
        return str(self.time) + ", " + self.user.username + ", " + self.product.name
