from django.urls import path
from .views import *
urlpatterns = [
    path('checkout', PlaceOrder, name="checkout" )
]
