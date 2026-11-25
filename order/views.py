from django.utils import timezone
import random, string
from django.shortcuts import render,redirect ,get_object_or_404
from product.models import Product
from .models import Cart,CartItem, Order, OrderItem, Wishlist, WishlistItem
from user.models import User
from payment.models import Payment
# Create your views here.

def cartpage(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart, created = Cart.objects.get_or_create(user=user)
    items = CartItem.objects.filter(cart=cart)
    total = 0
    for i in items:
        i.total_price = i.product.price * i.quantity #logic for total price of each item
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
        item.delete()   # if 0 then delete item from cart
    return redirect('cartpage')

def clearcart(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart = Cart.objects.get(user=user)
    CartItem.objects.filter(cart=cart).delete() # clear cart items
    return redirect('cartpage')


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

def placeorder(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart = Cart.objects.get(user=user)
    items = CartItem.objects.filter(cart=cart)
    if not items:
        return redirect('cartpage')
    # calculate total amount
    total = sum(i.product.price * i.quantity for i in items)
    # create order
    order = Order.objects.create(user=user, total_amount=total)
    # crete order items
    for i in items:
        OrderItem.objects.create(
            order=order,
            product=i.product,
            quantity=i.quantity,
            price=i.product.price
        )
    # Cart clear karo
    items.delete()
    return redirect('orderhistory')

def orderhistory(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    orders = Order.objects.filter(user=user).order_by('-order_date')
    return render(request, 'orderhistory.html', {'orders': orders})

def payment(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'payment.html', {'order': order})

def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    utr = request.POST.get('utr', '')
    print("==== UTR DEBUG ====", utr)
    cart_items = CartItem.objects.filter(cart__user=order.user)
    total = 0

    # delete old items(duplicate avoid)
    order.items.all().delete()

    # Cart to Order transfer
    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )
        total += item.product.price * item.quantity

    #  Total + Status update
    order.total_amount = total
    order.order_status = 'completed'
    order.save()
    
    #  UTR save
    utr = request.POST.get('utr', '')
    if utr:
        order.utr = utr

    order.save()

    # clear cart
    cart_items.delete()

    # Redirect to order history
    return redirect('orderhistory')