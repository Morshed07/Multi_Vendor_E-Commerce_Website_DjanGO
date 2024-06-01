from django.urls import path
from .views import *
urlpatterns = [
    path('checkout', CheckoutView.as_view(), name="checkout"),
    path('place-order/', CODPlaceOrder.as_view(), name="place-order"),
    path('stripe-checkout/', stripe_session_checkout, name="stripe-checkout"),
    path('order-list/', OrderListView.as_view(), name='order_list'),
    path('order-success/<int:pk>/', OrderSuccessView.as_view(), name='order_success'),
    path('order-details/<int:pk>/', OrderDetailView.as_view(), name='order_details'),
]
