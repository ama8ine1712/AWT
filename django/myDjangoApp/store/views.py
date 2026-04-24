from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, Student


def register(request):
    error = None
    success = None
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        if name and email:
            if Student.objects.filter(email=email).exists():
                error = 'This email is already registered.'
            else:
                Student.objects.create(name=name, email=email, phone=phone)
                success = name
        else:
            error = 'Name and email are required.'
    return render(request, 'store/register.html', {'error': error, 'success': success})


def product_list(request):
    products = Product.objects.filter(stock__gt=0)
    return render(request, 'store/product_list.html', {'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        qty = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        key = str(pk)
        if key in cart:
            cart[key]['quantity'] += qty
        else:
            cart[key] = {
                'name': product.name,
                'price': str(product.price),
                'quantity': qty,
            }
        request.session['cart'] = cart
        return redirect('cart')

    return render(request, 'store/product_detail.html', {'product': product})


def cart(request):
    cart = request.session.get('cart', {})
    total = sum(float(item['price']) * item['quantity'] for item in cart.values())
    return render(request, 'store/cart.html', {'cart': cart, 'total': total})


def place_order(request):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        name = request.POST.get('name')
        email = request.POST.get('email')

        for pk, item in cart.items():
            product = get_object_or_404(Product, pk=int(pk))
            Order.objects.create(
                product=product,
                customer_name=name,
                customer_email=email,
                quantity=item['quantity'],
            )

        request.session['cart'] = {}
        return render(request, 'store/order_success.html', {'name': name})

    return redirect('cart')


def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    return redirect('cart')
