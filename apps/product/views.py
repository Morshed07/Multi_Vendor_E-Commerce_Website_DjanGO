from typing import Any
from django.db.models.query import QuerySet
from django.views.generic import DetailView, ListView, View

from django.http import JsonResponse

from django.core.exceptions import ValidationError

from django.template.loader import render_to_string

from .models import *

from apps.category.models import *

# Create your views here.

class ProductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        # Return a limited queryset of products
        queryset = Product.objects.all().order_by('-id')[:12]
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add the total count of products to the context
        context['total_products'] = Product.objects.count()
        return context


class ProductListByCategoryView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        # Retrieve the category slug from the URL parameters
        category_slug = self.kwargs.get('slug')
        
        # Get the category object using the retrieved slug
        category = Sub_Category.objects.get(slug=category_slug)
        
        # Filter products based on the selected category
        queryset = Product.objects.filter(category=category).order_by('-id')
        
        return queryset


class ProductDetail(DetailView):
    model = Product
    template_name = 'product_details.html'
    slug_url_kwarg ="slug"
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)
        context['related_products'] = self.get_object().related
        return context
class BrandListView(ListView):
    model = Brand
    template_name = 'brand/brand_list.html'
    context_object_name = 'brands'

    def get_queryset(self):
        queryset = Brand.objects.filter(featured = True)
        return queryset

class BrandDetailView(DetailView):
    model = Brand
    slug_url_kwarg = 'slug'
    template_name = 'brand/brand_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        brand = self.get_object()
        context['products'] = brand.products.all()  # Assuming there's a related name 'products' for the brand-product relationship
        return context

class VendorListView(ListView):
    model = Vendor
    template_name = 'vendor/vendor_list.html'
    context_object_name = 'vendors'

    def get_queryset(self):
        queryset = Vendor.objects.filter(featured = True)
        return queryset

class VendorDetailView(DetailView):
    model = Vendor
    slug_url_kwarg = 'slug'
    template_name = 'vendor/vendor_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        vendor = self.get_object()
        context['products'] = vendor.products.all()  # Assuming there's a related name 'products' for the brand-product relationship
        return context   

class FilterProductsView(View):
    def get(self, request):
        # Get query parameters
        category_ids = request.GET.getlist('category[]') 
        brand_ids = request.GET.getlist('brand[]')  
        vendor_ids = request.GET.getlist('vendor[]')  
        color_ids = request.GET.getlist('color[]') 
        size_ids = request.GET.getlist('size[]')  
        minPrice = request.GET['minPrice']
        maxPrice = request.GET['maxPrice']
        
        # Retrieve all products
        all_products = Product.objects.all().order_by('-id').distinct()
        
        # Filter products by price range
        filtered_products = all_products.filter(price__gte=minPrice, price__lte=maxPrice)
        
        # Apply additional filters if IDs are provided
        if category_ids:
            filtered_products = filtered_products.filter(category__id__in=category_ids).distinct()
        if brand_ids:
            filtered_products = filtered_products.filter(brand__id__in=brand_ids).distinct()
        if vendor_ids:
            filtered_products = filtered_products.filter(vendor__id__in=vendor_ids).distinct()
        if color_ids:
            filtered_products = filtered_products.filter(color__id__in=color_ids).distinct()
        if size_ids:
            filtered_products = filtered_products.filter(sizes__id__in=size_ids).distinct()
            
        # Render product list template with filtered products
        product_list_html = render_to_string('ajax/product-list.html', {'products': filtered_products})
        
        # Return JSON response with filtered product list HTML
        return JsonResponse({'data': product_list_html})

class LoadMoreProducts(View):
    def get(self, request):
        offset = int(request.GET['offset'])
        limit = int(request.GET['limit'])
        
        # Retrieve all products
        all_products = Product.objects.all().order_by('-id')[offset:offset+limit]
        product_list_html = render_to_string('ajax/product-list.html', {'products': all_products})
        
        # Return JSON response with filtered product list HTML
        return JsonResponse({'data': product_list_html})