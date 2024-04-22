from django.urls import path
from .views import *

urlpatterns = [
    path('product-detail/<str:slug>/', ProductDetail.as_view(), name='product-detail'),
    path('product-list/', ProductListView.as_view(), name='product-list'),
    path('product-list/by-category/<str:slug>/', ProductListByCategoryView.as_view(), name='product-list-by_category'),
    path('filter-products/', filter_products, name='filter_products'),
]
