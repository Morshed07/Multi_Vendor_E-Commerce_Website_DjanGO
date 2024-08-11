from django.shortcuts import render,redirect
from django.views.generic import (
    TemplateView,
    View
)
from django.contrib import messages
from apps.category.models import Sub_Category, Main_Category
from apps.product.models import Product
from apps.banner.models import *
from .forms import *
# Create your views here.


class HomeView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context  = super().get_context_data(**kwargs) 
        context.update(
            {
                "featured_categories": Sub_Category.objects.filter(is_featured=True),
                "categories": Main_Category.objects.all(),
                "featured_products" : Product.objects.filter(featured=True),    
                "top_rated_products" : Product.objects.filter(section__title = 'Top Rated'),  
                "on_sale_products" : Product.objects.filter(section__title = 'On Sale'),  
                "products" : Product.objects.all().order_by('-id'),
                "top_ad_banners" : TopAdBanner.objects.filter(is_active = True).order_by('-id')[:3],
                "sliders" : Slider.objects.filter(is_active = True).order_by('-id')[:5],
                "left_ad_banners" : LeftAdBanner.objects.filter(is_active = True).order_by('-id')[:3],
                "special_offers" : SpecialOffer.objects.filter(is_active = True)
            }
        )
        return context
    
class ContactView(View):
    def get(self, request):
        form = ContactForm()
        return render(request, 'contact_form.html', {'form': form})

    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')
        return render(request, 'contact_form.html', {'form': form})