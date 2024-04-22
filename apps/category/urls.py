from django.urls import path
from .views import *
urlpatterns = [
    path('category-details/<str:slug>/', CategoryDetailView.as_view(), name  = 'category-details'),
    path('m_category-details/<str:slug>/', MinCategoryDetailView.as_view(), name  = 'm_category-details'),
]
