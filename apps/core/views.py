from django.shortcuts import render
from apps.category.models import Sub_Category, Main_Category
from apps.product.models import Product
from django.views.generic import (
    TemplateView,
)
# Create your views here.


class HomeView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context  = super().get_context_data(**kwargs) 
        context['products'] = Product.objects.all()
        context.update(
            {
                "featured_categories": Sub_Category.objects.filter(is_featured=True),
                "categories": Main_Category.objects.all(),
                "featured_products" : Product.objects.filter(featured=True),    
                "top_rated_products" : Product.objects.filter(section__title = 'Top Rated'),  
                "on_sale_products" : Product.objects.filter(section__title = 'On Sale'),  
                "bestseller_products" : Product.objects.filter(section__title = 'Best Sellers'),
            }
        )
        return context