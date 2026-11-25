from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.products, name='products'),
    path('cartpage/',views.cartpage,name='cartpage'),
    path('addtocart/<int:product_id>/',views.addtocart,name='addtocart'),
    path('increase/<int:item_id>/', views.increase_qty, name='increase_qty'),
    path('decrease/<int:item_id>/', views.decrease_qty, name='decrease_qty'),
    path('clearcart/', views.clearcart, name='clearcart'),
    path('products/<int:category_id>/', views.category_products, name='category_products'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('addtowishlist/<int:product_id>/', views.addtowishlist, name='addtowishlist'),
    path('removefromwishlist/<int:item_id>/', views.removefromwishlist, name='removefromwishlist'),
]
