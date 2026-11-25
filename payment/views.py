from urllib import request

from django.shortcuts import render, get_object_or_404, redirect

import order
from .models import Payment
from order.models import Order, OrderItem, CartItem
from django.utils import timezone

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

# UTR save
    utr = request.POST.get('utr', '')
    if utr:
        order.utr = utr

    order.save()

    # clear cart
    cart_items.delete()

    # Redirect to order history
    return redirect('orderhistory')