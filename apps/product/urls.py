from django.urls import path
from .views import *

urlpatterns = [
    path('product-detail/<str:slug>/', ProductDetail.as_view(), name='product-detail'),
]
