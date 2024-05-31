from django.shortcuts import render
from django.db.models import Min,Max
from apps.category.models import  *
from apps.product.models import  *



def custom_context(request):
    
    
    # Define data to be added to the context
    custom_data = {
        
        'on_sale_product': Product.objects.filter(section__title = 'ON SALE').order_by('-id'),
        'categories_global': Category.objects.all().order_by('-id'),
        'sub_categories_global': Sub_Category.objects.all().order_by('-id'),
        'brand_global': Brand.objects.filter(featured=True).order_by('-id'),
        # 'vendor_global': Vendor.objects.filter(featured=True).order_by('-id'),
        'color_global': Color.objects.all().order_by('-id'),
        'size_global': Size.objects.all().order_by('-id'),
        'min_max_price': Product.objects.aggregate(Min('price'), Max('price')),
        'brand_global' : Brand.objects.filter(featured = True).order_by('-id'),
        # 'vendor_global' : Vendor.objects.filter(featured = True).order_by('-id'),
        'products_global' : Product.objects.all().order_by('-id'),
        
    }
    
    # Return the data as a dictionary
    return custom_data