from typing import Any
from django.http import JsonResponse
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    TemplateView,
    View
)
from .models import *
from apps.product.models import Product
# Create your views here.
class WishListView(LoginRequiredMixin, TemplateView):
    template_name = 'wish_list.html'
    login_url = '/login/'  # URL to redirect to if the user is not authenticated

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['wishlist'] = Wishlist.objects.filter(user=user)
        context['featured_products'] = Product.objects.filter(featured=True).order_by('-id')
        return context
    
@method_decorator(csrf_exempt, name='dispatch')
class AddToWishlistView(View):
    def post(self, request, product_id, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'type': 'error', 'message': 'You need to log in to add products to your wishlist'}, status=401)
        try:
            product = get_object_or_404(Product, id=product_id)
            wishlist, created = Wishlist.objects.get_or_create(user=request.user, product=product)
            
            if created:
                return JsonResponse({'type': 'success', 'message': 'Product added to wishlist successfully'})
            else:
                return JsonResponse({'type': 'info', 'message': 'Product is already in your wishlist'})
        
        except Exception as e:
            return JsonResponse({'type': 'error', 'message': 'Error adding product to wishlist: ' + str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class DeleteWishlistProductView(View):
    def post(self, request, product_id, *args, **kwargs):
        try:
            product = get_object_or_404(Product, id=product_id)

            # Delete the product from the wishlist
            deleted_count, _ = Wishlist.objects.filter(user=request.user, product=product).delete()

            if deleted_count > 0:
                return JsonResponse({'type': 'success', 'message': 'Product removed from wishlist successfully'})
            else:
                return JsonResponse({'status': 'error', 'message': 'Product not found in wishlist'}, status=404)

        except Exception as e:
            # Return a JSON response with error message
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)