from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.utils.timezone import now
from django.http import JsonResponse
from django.db.models import Q

from .models import Product, Cart, Order, UserActivity, Category
from .forms import RegisterForm


# HOME
@login_required
def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(in_stock=True)
    cart_count = Cart.objects.filter(user=request.user).count()

    selected_category = request.GET.get('category')
    if selected_category:
        products = products.filter(category__id=selected_category)

    return render(request, 'home.html', {
        'products': products,
        'categories': categories,
        'cart_count': cart_count,
        'selected_category': selected_category,
    })


# SEARCH
@login_required
def search_view(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(
        Q(name__icontains=query) | Q(description__icontains=query),
        in_stock=True
    ) if query else Product.objects.none()
    cart_count = Cart.objects.filter(user=request.user).count()
    categories = Category.objects.all()

    return render(request, 'search.html', {
        'products': products,
        'query': query,
        'cart_count': cart_count,
        'categories': categories,
    })


# CATEGORY FILTER
@login_required
def category_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category, in_stock=True)
    categories = Category.objects.all()
    cart_count = Cart.objects.filter(user=request.user).count()

    return render(request, 'home.html', {
        'products': products,
        'categories': categories,
        'cart_count': cart_count,
        'selected_category': str(category_id),
        'active_category': category,
    })


# ADD TO CART
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect(request.META.get('HTTP_REFERER', '/app/'))


# REMOVE FROM CART
@login_required
def remove_from_cart(request, cart_id):
    item = get_object_or_404(Cart, id=cart_id, user=request.user)
    item.delete()
    return redirect('cart')


# UPDATE CART QUANTITY
@login_required
def update_cart(request, cart_id):
    item = get_object_or_404(Cart, id=cart_id, user=request.user)
    action = request.POST.get('action')

    if action == 'increase':
        item.quantity += 1
        item.save()
    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

    return redirect('cart')


# CART PAGE
@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user).select_related('product')
    total = sum(item.subtotal for item in items)
    delivery_fee = 0 if total >= 499 else 30
    grand_total = total + delivery_fee
    cart_count = items.count()

    return render(request, 'cart.html', {
        'items': items,
        'total': total,
        'delivery_fee': delivery_fee,
        'grand_total': grand_total,
        'cart_count': cart_count,
    })


# CHECKOUT
@login_required
def checkout(request):
    items = Cart.objects.filter(user=request.user).select_related('product')
    total = sum(item.subtotal for item in items)
    delivery_fee = 0 if total >= 499 else 30
    grand_total = total + delivery_fee
    cart_count = items.count()

    if request.method == 'POST':
        address = request.POST.get('address')

        for item in items:
            Order.objects.create(
                user=request.user,
                product=item.product,
                quantity=item.quantity,
                total_price=item.product.price * item.quantity,
                address=address
            )

        items.delete()
        return redirect('orders')

    return render(request, 'checkout.html', {
        'items': items,
        'total': total,
        'delivery_fee': delivery_fee,
        'grand_total': grand_total,
        'cart_count': cart_count,
    })


# ORDERS HISTORY
@login_required
def orders(request):
    order_list = Order.objects.filter(user=request.user).order_by('-created_at')
    cart_count = Cart.objects.filter(user=request.user).count()

    return render(request, 'orders.html', {
        'orders': order_list,
        'cart_count': cart_count,
    })


# LOGIN
def login_view(request):
    if request.user.is_authenticated:
        return redirect('/app/')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            UserActivity.objects.create(
                user=user,
                login_time=now()
            )

            return redirect('/app/')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# LOGOUT
def logout_view(request):
    if request.user.is_authenticated:
        activity = UserActivity.objects.filter(user=request.user).last()
        if activity:
            activity.logout_time = now()
            activity.save()

    logout(request)
    return render(request, 'logout.html')


# REGISTER
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})