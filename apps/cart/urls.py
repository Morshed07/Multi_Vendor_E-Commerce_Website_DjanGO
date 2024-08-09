from django.urls import path
from .views import *
urlpatterns = [
     path('add-to-cart/<int:product_id>/', AddToCartView.as_view(), name='add-to-cart'),
     path('cart-detail/', CartItemsView.as_view(), name="cart_view"),
     path('update-cart-item/', UpdateCartItemView.as_view(), name='update_cart_item'),
     path('delete-cart/', DeleteCart.as_view(), name='delete-cart'),
     path('add-coupon/', AddCoupon.as_view(), name='add-coupon'),
]

