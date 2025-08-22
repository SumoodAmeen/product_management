from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.

class User(AbstractUser):

    roleChoices = ('admin','Admin'), ('customer', 'Customer')
    role = models.CharField(max_length=30, choices=roleChoices, default='customer')

    def __str__(self):

        return f"{self.username},({self.role})"

class Product(models.Model):

    title = models.CharField(max_length=200)
    productPrice = models.DecimalField(max_digits=7, decimal_places=2)
    productQuantity = models.PositiveIntegerField(default=0)

    def __str__(self):

        return f"{self.title} - ₹{self.productPrice}"

class Orders(models.Model):

    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    placedAt = models.DateTimeField(auto_now_add=True)
    totalPrice = models.DecimalField(max_digits=10, decimal_places=2, default=0)





class orderItems(models.Model):

    order = models.ForeignKey(Orders, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    orderQuantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):

        return f" Name:{self.product.title}, Quantity:{self.orderQuantity} ({self.order.id})"





