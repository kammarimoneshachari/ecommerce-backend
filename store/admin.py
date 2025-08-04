

# Register your models here.
from django.contrib import admin
from .models import User, Product, Order, OrderItem, Payment

admin.site.register(User)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Payment)
