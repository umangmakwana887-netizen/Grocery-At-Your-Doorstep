from django.shortcuts import render,redirect,get_object_or_404
from order.models import Cart, CartItem, Order , Wishlist, WishlistItem
from product.models import Product, Category
from .models import BestDeal, User
from .forms import UserForm
import random
# Create your views here.

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(email=email)
            if user.password == password:
                request.session['user_id'] = user.id
                return redirect('home')
            else:
                return render(request,'login.html',{'error':'Invalid password'})
        except User.DoesNotExist:
            return render(request,'login.html',{'error':'User does not exist'})
    return render(request,'login.html')

def fpass(request):
    if request.method == "POST":
        # STEP 1 : Send OTP
        if 'phone_no' in request.POST:
            phone = request.POST.get('phone_no')
            try:
                user = User.objects.get(phone_no=phone)
                otp = str(random.randint(100000,999999))
                request.session['otp'] = otp
                request.session['phone'] = phone
                print("OTP:", otp)   # testing ke liy
                return render(request,'fpass.html',{'step':2})
            except User.DoesNotExist:
                return render(request,'fpass.html',{'error':'User not found'})
        # STEP 2 : Verify OTP
        elif 'otp' in request.POST:
            otp = request.POST.get('otp')
            if otp == request.session.get('otp'):
                return render(request,'fpass.html',{'step':3})
            else:
                return render(request,'fpass.html',{'step':2,'error':'Wrong OTP'})
        # STEP 3 : New Password
        elif 'password' in request.POST:
            password = request.POST.get('password')
            phone = request.session.get('phone')
            user = User.objects.get(phone_no=phone)
            user.password = password
            user.save()
            return redirect('login')
    return render(request,'fpass.html',{'step':1})

def signup(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            User = form.save(commit=False)
            User.password = form.cleaned_data['password']
            User.save()
            return redirect('login')
    else:
            form = UserForm()
    return render(request,'signup.html',{'form':form})

def home(request):
    return render(request,'home.html')

def contact(request):
    return render(request,'contact.html')

def about(request):
    return render(request,'about.html')

def userdetails(request):
    if 'user_id' not in request.session:
        return redirect('login')

    user = User.objects.get(id=request.session['user_id'])
    return render(request, 'userdetails.html', {'user': user})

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
    # return render(request, 'cartpage.html', {'items': items})
    total = 0
    for i in items:
        i.total_price = i.product.price * i.quantity
        total += i.total_price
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
        item.delete()   # 0 toh remove
    return redirect('cartpage')

def clearcart(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    cart = Cart.objects.get(user=user)
    CartItem.objects.filter(cart=cart).delete()  #all delete
    return redirect('cartpage')

def logout_user(request):
    request.session.flush()
    return redirect('login')

def delete_account(request):
    if 'user_id' not in request.session:
        return redirect('login')
    user = User.objects.get(id=request.session['user_id'])
    user.delete()
    request.session.flush()
    return redirect('signup')


def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    p = Product.objects.filter(category=category)
    c = Category.objects.all()
    return render(request, 'products.html', {'p': p, 'c': c})

def explore(request):
    c = Category.objects.all()
    return render(request, 'explore.html', {'c': c})

def bestdeals(request):
    deals = BestDeal.objects.all()
    return render(request, 'bestdeals.html', {'deals': deals})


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