from typing import Any
from django.db.models.query import QuerySet
from django.views.generic import DetailView, ListView, View
from django.http import JsonResponse
from django.core.exceptions import ValidationError
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.template.loader import render_to_string
from django.db.models import Avg
from .models import *
from apps.category.models import *
from .forms import *
from apps.order.models import OrderItem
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
    slug_url_kwarg = "slug"
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        context['related_products'] = product.related
        reviews = ProductReview.objects.filter(product=product).order_by("-id")
        total_reviews = reviews.count()
        user = self.request.user
        # Initialize counts for each rating
        rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        total_ratings = 0

        # Count the number of each rating and calculate the total ratings
        for review in reviews:
            rating_counts[review.rating] += 1
            total_ratings += review.rating
            review.rating_percentage = review.rating * 20  # Add this line

        # Initialize rating_percentages to avoid undefined variable
        rating_percentages = {rating: 0 for rating in rating_counts}

        if total_reviews > 0:
            # Convert counts to percentages
            rating_percentages = {rating: (count / total_reviews) * 100 for rating, count in rating_counts.items()}

        # Calculate the average rating
        if total_reviews > 0:
            average_rating = total_ratings / total_reviews
            average_rating_percentage = round((average_rating / 5) * 100)
            # Round average_rating_percentage to the nearest multiple of 20
            average_rating_percentage = round(average_rating_percentage / 20) * 20
        else:
            average_rating = 0
            average_rating_percentage = 0

        user_reviewed = False
        user_has_purchased = False

        if self.request.user.is_authenticated:
            user_reviewed = ProductReview.objects.filter(product=product, user=user).exists()
            user_has_purchased = OrderItem.objects.filter(order__user=user, product=product).exists()

        context['average_rating'] = average_rating
        context['average_rating_percentage'] = average_rating_percentage
        context['rating_counts'] = rating_counts
        context['rating_percentages'] = rating_percentages
        context['reviews'] = reviews
        context['total_reviews'] = total_reviews
        context['user_reviewed'] = user_reviewed
        context['user_has_purchased'] = user_has_purchased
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

# class VendorListView(ListView):
#     model = Vendor
#     template_name = 'vendor/vendor_list.html'
#     context_object_name = 'vendors'

#     def get_queryset(self):
#         queryset = Vendor.objects.filter(featured = True)
#         return queryset

# class VendorDetailView(DetailView):
#     model = Vendor
#     slug_url_kwarg = 'slug'
#     template_name = 'vendor/vendor_detail.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         vendor = self.get_object()
#         context['products'] = vendor.products.all()  # Assuming there's a related name 'products' for the brand-product relationship
#         return context   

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

def add_review(request, id):
    product = Product.objects.get(id=id)
    user = request.user

    review = ProductReview.objects.create(
        user = user,
        product = product,
        comment = request.POST['comment'],
        rating = request.POST['rating']
    )

    context = {
        'user':user.username,
        'comment': request.POST['comment'],
        'rating': request.POST['rating']
    }

    average_rating = ProductReview.objects.filter(product=product).aggregate(rating=Avg("rating"))

    return JsonResponse(
        {
            'context': context,
            'average_rating': average_rating
        }
    )