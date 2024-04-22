from django.views.generic import DetailView, ListView

from django.http import JsonResponse

from django.core.exceptions import ValidationError

from django.template.loader import render_to_string

from .models import Product

from apps.category.models import *

# Create your views here.

class ProductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        # Return all products
        queryset = Product.objects.all().order_by('-id')
        return queryset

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
    

def filter_products(request):
    if request.method == 'GET':
        category_ids = request.GET.getlist('category[]') 
        brand_ids = request.GET.getlist('brand[]')  
        vendor_ids = request.GET.getlist('vendor[]')  
        color_ids = request.GET.getlist('color[]') 
        size_ids = request.GET.getlist('size[]')  
        minPrice = request.GET['minPrice']
        maxPrice = request.GET['maxPrice']
        
        # Retrieve all products
        all_products = Product.objects.all().order_by('-id').distinct()
        
        filter_products = all_products.filter(price__gte=minPrice)
        filtered_products = all_products.filter(price__lte=maxPrice)
        

        if len(brand_ids)>0:
            # Filter products by selected brand IDs 
            filtered_products = all_products.filter(brand__id__in=brand_ids).distinct()
            
        if len(category_ids)>0:
            # Filter products by selected brand IDs
            filtered_products = all_products.filter(category__id__in=category_ids).distinct()
            
        if len(vendor_ids)>0:
            # Filter products by selected brand IDs 
            filtered_products = all_products.filter(vendor__id__in=vendor_ids).distinct()

        if len(color_ids)>0:
            # Filter products by selected brand IDs
            filtered_products = all_products.filter(color__id__in=color_ids).distinct()

        if len(size_ids)>0:
            # Filter products by selected brand IDs
            filtered_products = all_products.filter(sizes__id__in=size_ids).distinct()
            
        products = filtered_products
        # Render product list template with filtered products
        product_list_html = render_to_string('ajax/product-list.html', {'products': products})

        return JsonResponse({'data': product_list_html})
    else:
        # Return an error response if the request is not AJAX or not GET
        return JsonResponse({'error': 'Invalid request'})