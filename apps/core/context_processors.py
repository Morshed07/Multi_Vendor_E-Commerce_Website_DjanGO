from django.shortcuts import render
from apps.product.models import  Product
from apps.category.models import  Category


def custom_context(request):
    # Define data to be added to the context
    custom_data = {
        
        'on_sale_product': Product.objects.filter(section__title = 'ON SALE'),
        'categories': Category.objects.all().order_by('-id')
    }
    
    # Return the data as a dictionary
    return custom_data