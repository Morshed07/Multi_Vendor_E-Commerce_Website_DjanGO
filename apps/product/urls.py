from django.urls import path
from .views import *

urlpatterns = [
    path('product-detail/<str:slug>/', ProductDetail.as_view(), name='product-detail'),
    path('product-list/', ProductListView.as_view(), name='product-list'),
    path('product-list/by-category/<str:slug>/', ProductListByCategoryView.as_view(), name='product-list-by_category'),
    path('filter-products/', FilterProductsView.as_view(), name='filter_products'),
    path('brand-list/', BrandListView.as_view(), name='brand_list'),
    path('brand-detail/<str:slug>/', BrandDetailView.as_view(), name='brand_detail'),
]
