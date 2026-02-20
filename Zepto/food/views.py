# from django.shortcuts import render

# # Create your views here.
# from django.http import HttpResponse

# def home(request):
#     context ={
#         "name" : "Rajan",
#         "age" : 20
#     }
#     return render(request , "home.html", context)

# def about(request):
#     return render(request , "about.html")

# def items(request):
#     return HttpResponse("this is the item section")
# def payment(request):
#     return HttpResponse("this is the payment section")
# def orders(request):
#     return HttpResponse("this is the orders section")
# def Account(request):
#     return HttpResponse("this is the account section")




# from django.shortcuts import render

# def home(request):
#     return render(request, "home.html")








































# from django.shortcuts import redirect, render
# from .models import Cart, Product


# # 🏠 HOME VIEW (missing earlier)
# def home(request):
#     products = Product.objects.all()
#     return render(request, "home.html", {"products": products})


# #  ADD TO CART
# def add_to_cart(request, product_id):

#     if not request.user.is_authenticated:
#         return redirect("login")

#     product = Product.objects.get(id=product_id)

#     cart_item, created = Cart.objects.get_or_create(
#         user=request.user,
#         product=product
#     )

#     if not created:
#         cart_item.quantity += 1
#         cart_item.save()

#     return redirect("cart")


# #  CART PAGE
# def cart(request):
#     items = Cart.objects.all()
#     return render(request, "cart.html", {"items": items})


# from .models import Order

# def checkout(request):

#     if not request.user.is_authenticated:
#         return redirect("login")

#     items = Cart.objects.filter(user=request.user)

#     if request.method == "POST":
#         address = request.POST.get("address")

#         for item in items:
#             Order.objects.create(
#                 user=request.user,
#                 product=item.product,
#                 quantity=item.quantity,
#                 total_price=item.product.price * item.quantity,
#                 address=address
#             )

#         items.delete()
#         return redirect("orders")

#     return render(request, "checkout.html", {"items": items})

# def orders(request):

#     if not request.user.is_authenticated:
#         return redirect("login")

#     orders = Order.objects.filter(user=request.user)

#     return render(request,
#         "orders.html",
#         {"orders": orders}
#     )

# from django.contrib.auth.decorators import login_required

# @login_required
# def home(request):
#     products = Product.objects.all()
#     return render(request, "home.html", {"products": products})
# @login_required
# def cart(request):
#     ...

# @login_required
# def checkout(request):
#     ...

# @login_required
# def orders(request):
#     orders = Order.objects.filter(user=request.user)
#     return render(request, "orders.html", {"orders": orders})








from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, Order


# 🏠 HOME
@login_required
def home(request):
    products = Product.objects.all()
    return render(request, "home.html", {
        "products": products
    })


# 🛒 ADD TO CART
@login_required
def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("/app/")


# 🧺 CART PAGE
@login_required
def cart(request):

    items = Cart.objects.filter(user=request.user)

    total = 0
    for item in items:
        total += item.product.price * item.quantity

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })


# 💳 CHECKOUT
@login_required
def checkout(request):

    items = Cart.objects.filter(user=request.user)

    if request.method == "POST":
        address = request.POST.get("address")

        for item in items:
            Order.objects.create(
                user=request.user,
                product=item.product,
                quantity=item.quantity,
                total_price=item.product.price * item.quantity,
                address=address
            )

        items.delete()
        return redirect("orders")

    return render(request, "checkout.html", {
        "items": items
    })


# 📦 ORDERS HISTORY
@login_required
def orders(request):

    orders = Order.objects.filter(user=request.user)

    return render(request, "orders.html", {
        "orders": orders
    })
