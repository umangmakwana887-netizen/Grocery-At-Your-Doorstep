from django.urls import path
from . import views

urlpatterns =[
    path('cartpage/',views.cartpage,name='cartpage'),
    path('addtocart/<int:product_id>/',views.addtocart,name='addtocart'),
    path('increase/<int:item_id>/', views.increase_qty, name='increase_qty'),
    path('decrease/<int:item_id>/', views.decrease_qty, name='decrease_qty'),
    path('clearcart/', views.clearcart, name='clearcart'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('addtowishlist/<int:product_id>/', views.addtowishlist, name='addtowishlist'),
    path('removefromwishlist/<int:item_id>/', views.removefromwishlist, name='removefromwishlist'),
    path('placeorder/', views.placeorder, name='placeorder'),
    path('orderhistory/', views.orderhistory, name='orderhistory'),
    path('payment/<int:order_id>/', views.payment, name='payment'),
    path('payment_success/<int:order_id>/', views.payment_success, name='payment_success'),
    
]