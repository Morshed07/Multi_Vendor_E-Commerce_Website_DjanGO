from django.shortcuts import render
from django.views.generic import (
    TemplateView,
)
from apps.category.models import Sub_Category, Main_Category
from apps.product.models import Product
from apps.banner.models import *

# Create your views here.


class HomeView(TemplateView):
    template_name = 'index.html'

    # def get_context_data(self, **kwargs):
    #     context  = super().get_context_data(**kwargs) 
    #     context.update(
    #         {
    #             "featured_categories": Sub_Category.objects.filter(is_featured=True),
    #             "categories": Main_Category.objects.all(),
    #             "featured_products" : Product.objects.filter(featured=True),    
    #             "top_rated_products" : Product.objects.filter(section__title = 'Top Rated'),  
    #             "on_sale_products" : Product.objects.filter(section__title = 'On Sale'),  
    #             "bestseller_products" : Product.objects.filter(section__title = 'Best Sellers'),
    #             "top_ad_banners" : TopAdBanner.objects.filter(is_active = True).order_by('-id')[:3],
    #             "sliders" : Slider.objects.filter(is_active = True).order_by('-id')[:5],
    #             "left_ad_banners" : LeftAdBanner.objects.filter(is_active = True).order_by('-id')[:3],
    #         }
    #     )
    #     return context
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Calculate average ratings for featured products
        featured_product_ratings = {}
        for product in Product.objects.filter(featured=True):
            reviews = ProductReview.objects.filter(product=product)
            if reviews.exists():
                total_ratings = sum([review.rating for review in reviews])
                average_rating = total_ratings / reviews.count()
                featured_product_ratings[product.id] = round(average_rating * 20)
            else:
                featured_product_ratings[product.id] = 0
        
        context.update(
            {
                "featured_categories": Sub_Category.objects.filter(is_featured=True),
                "categories": Main_Category.objects.all(),
                "featured_products": Product.objects.filter(featured=True),    
                "top_rated_products": Product.objects.filter(section__title='Top Rated'),  
                "on_sale_products": Product.objects.filter(section__title='On Sale'),  
                "bestseller_products": Product.objects.filter(section__title='Best Sellers'),
                "top_ad_banners": TopAdBanner.objects.filter(is_active=True).order_by('-id')[:3],
                "sliders": Slider.objects.filter(is_active=True).order_by('-id')[:5],
                "left_ad_banners": LeftAdBanner.objects.filter(is_active=True).order_by('-id')[:3],
                "featured_product_ratings": featured_product_ratings,  # Add the ratings to context
            }
        )
        return context