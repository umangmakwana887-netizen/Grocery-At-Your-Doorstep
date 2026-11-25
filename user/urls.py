from django.urls import path
from . import views

urlpatterns = [
    path('',views.login,name='login'),
    path('fpass/',views.fpass,name='fpass'),
    path('signup/',views.signup,name='signup'),
    path('home/',views.home,name='home'),
    path('contact/',views.contact,name='contact'),
    path('about/',views.about,name='about'),
    path('userdetails/',views.userdetails,name='userdetails'),
    path('wishlist/',views.wishlist,name='wishlist'),
    path('products/',views.products,name='products'),
    path('cartpage/',views.cartpage,name='cartpage'),
    path('addtocart/<int:product_id>/',views.addtocart,name='addtocart'),
    path('increase/<int:item_id>/', views.increase_qty, name='increase_qty'),
    path('decrease/<int:item_id>/', views.decrease_qty, name='decrease_qty'),
    path('clearcart/', views.clearcart, name='clearcart'),
    path('logout/', views.logout_user, name='logout'),
    path('delete-account/', views.delete_account, name='delete_account'),
    path('bestdeals/', views.bestdeals, name='bestdeals'),
    path('explore/', views.explore, name='explore'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('addtowishlist/<int:product_id>/', views.addtowishlist, name='addtowishlist'),
    path('removefromwishlist/<int:item_id>/', views.removefromwishlist, name='removefromwishlist'),
]