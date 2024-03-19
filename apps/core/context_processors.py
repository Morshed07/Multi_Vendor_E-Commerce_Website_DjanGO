from django.shortcuts import render
from apps.product.models import  Product


def custom_context(request):
    # Define data to be added to the context
    custom_data = {
        
        'on_sale_product': Product.objects.filter(section__title = 'ON SALE')
    }
    
    # Return the data as a dictionary
    return custom_data