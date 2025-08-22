from django.contrib import admin
from .models import User, Product, Orders, orderItems

# Register your models here

admin.site.register(User)
admin.site.register(Product)
admin.site.register(Orders)
admin.site.register(orderItems)