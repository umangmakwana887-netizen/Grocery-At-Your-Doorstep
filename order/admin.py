from django.contrib import admin
from .models import Cart, CartItem
from .models import Order, OrderItem
from .models import Wishlist, WishlistItem
# Register your models here.

admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Wishlist)
admin.site.register(WishlistItem)