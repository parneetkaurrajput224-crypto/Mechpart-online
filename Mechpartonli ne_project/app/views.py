from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Part


# Home Page
def home(request):
    return render(request, 'home.html')

#About
def about (request):
    return render(request, 'extra/about.html')

# Login
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# Logout
def user_logout(request):
    logout(request)
    return redirect('login')


# Registration
def registration(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not username or not password:
            return render(request, 'register.html', {
                'error': 'All fields are required'
            })

        if len(password) < 6:
            return render(request, 'register.html', {
                'error': 'Password must be at least 6 characters'
            })

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username__iexact=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)

        return redirect('/login/')

    return render(request, 'register.html')


# Dashboard (Protected)
@login_required
def dashboard(request):
    total_parts = Part.objects.count()
    total_users = User.objects.count()

    return render(request, 'dashboard.html', {
        'total_parts': total_parts,
        'total_users': total_users
    })


# Add Mechanical Part
@login_required
def product_detail(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        category = request.POST.get('category')
        quantity = request.POST.get('quantity')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        if not name or not price:
            return render(request, 'product_detail.html', {
                'error': 'Name and Price are required'
            })

        Part.objects.create(
            name=name,
            price=price,
            category=category,
            quantity=quantity,
            description=description,
            image=image
        )

        return redirect('products')

    return render(request, 'product_detail.html')


# Part List
@login_required
def part_list(request):
    parts = Part.objects.all()
    return render(request, 'product_list.html', {'parts': parts})


# Wishlist
@login_required
def cart(request):
    return render(request, "cart.html")


# Base Template
def base(request):
    return render(request, "base.html")

#Products
def products_view(request):
    items = [
        {'name': 'Engine Piston', 'price': '2500', 'image': 'piston.jpg'},
        {'name': 'Brake Pads', 'price': '1200', 'image': 'brakes.jpg'},
        {'name': 'Gear Box', 'price': '8500', 'image': 'gear.jpg'},
    ]
    return render(request, 'products.html', {'items': items})

# contact
def contact(request):
    return render(request,"contact.html")

# about_view
def about_view(request):
    return render(request,"about.html")

def payment(request):
    return render(request,"payment.html")

def submit(request):
    
  return render(request, "submit.html")


def payment(request):
    if request.method == "POST":
        method = request.POST.get("payment_method")

        if method == "online":
        
            return redirect('/submit/')

        elif method == "cod":
        
            return redirect('/submit/')

    return render(request, 'payment.html')