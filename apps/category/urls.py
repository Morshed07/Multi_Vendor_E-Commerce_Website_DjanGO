from django.urls import path
from .views import *
urlpatterns = [
    path('category-details/<str:slug>/', CategoryDetailView.as_view(), name  = 'category-details'),
]
