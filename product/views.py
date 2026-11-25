from django.shortcuts import redirect, render, get_object_or_404

from order.models import Cart, CartItem, Order , Wishlist, WishlistItem
from user.models import User
from .models import Product, Category
# Create your views here.

def products(request):
    p = Product.objects.all()
    c = Category.objects.all()
    return render(request, 'products.html', {'p': p, 'c': c})

def cartpage(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart, created = Cart.objects.get_or_create(user=user)
    items = CartItem.objects.filter(cart=cart)
    total = 0
    for i in items:
        i.total_price = i.product.price * i.quantity   # main logic
        total += i.total_price
    # order, created = Order.objects.get_or_create(user=user, order_status='pending')
    order = None
    if items.exists():
        order = Order.objects.create(
        user=user,
        order_status='pending'
    )
    return render(request, 'cartpage.html', {'items': items, 'total': total, 'order': order})

def addtocart(request, product_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart, created = Cart.objects.get_or_create(user=user)
    product = Product.objects.get(id=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cartpage')

def increase_qty(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.quantity += 1
    item.save()
    return redirect('cartpage')

def decrease_qty(request, item_id):
    item = CartItem.objects.get(id=item_id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()   # 0 hua toh remove
    return redirect('cartpage')

def clearcart(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart = Cart.objects.get(user=user)
    CartItem.objects.filter(cart=cart).delete()  # sab delete ek saath
    return redirect('cartpage')

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    p = Product.objects.filter(category=category)
    c = Category.objects.all()
    return render(request, 'products.html', {'p': p, 'c': c})

def wishlist(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    wishlist, created = Wishlist.objects.get_or_create(user=user)
    items = WishlistItem.objects.filter(wishlist=wishlist)
    return render(request, 'wishlist.html', {'items': items})

def addtowishlist(request, product_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    wishlist, created = Wishlist.objects.get_or_create(user=user)
    product = Product.objects.get(id=product_id)
    WishlistItem.objects.get_or_create(wishlist=wishlist, product=product)
    return redirect('wishlist')

def removefromwishlist(request, item_id):
    WishlistItem.objects.filter(id=item_id).delete()
    return redirect('wishlist')