from django.urls import path
from .views import *
urlpatterns = [
    path('wishlist-view', WishListView.as_view(), name='wishlist'),
    path('add-to-wishlist/<int:product_id>/', AddToWishlistView.as_view(), name='add_to_wishlist'),
    path('delete-wishlist-product/<int:product_id>/', DeleteWishlistProductView.as_view(), name='delete_wishlist_product'),
]
