from django.shortcuts import render
from .models import Product
from django.views.generic import DetailView
# Create your views here.

class ProductDetail(DetailView):
    model = Product
    template_name = 'product_details.html'
    slug_url_kwarg ="slug"
    context_object_name = 'product'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_products'] = self.get_object().related
        return context