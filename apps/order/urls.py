from django.urls import path
from .views import *
urlpatterns = [
    path('checkout', CheckoutView.as_view(), name="checkout"),
    path('place-order/', CODPlaceOrder.as_view(), name="place-order"),
    path('order-view/', OrdersDetailView.as_view(), name="order-view"),
    path('stripe-checkout/', stripe_session_checkout, name="stripe-checkout"),
]
