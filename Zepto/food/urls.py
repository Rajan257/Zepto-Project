# from django.urls import path
# from .import views
# urlpatterns=[
#     path("",views.home,name="home"),
#     path("items/",views.items,name="items"),
#     path("payment/",views.payment,name="payment"),
#     path("orders/",views.orders,name="orders"),
#     path("account/",views.Account,name="account")

# ]


# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.home, name="home"),
#     path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
# ]





from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cart/", views.cart, name="cart"),
    path("orders/", views.orders, name="orders"),
    path("checkout/", views.checkout, name="checkout"),
    path("add-to-cart/<int:product_id>/",
         views.add_to_cart,
         name="add_to_cart"),
]
