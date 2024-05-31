from django.http import JsonResponse
from django.views.generic import (
    View,
    TemplateView
)
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from apps.product.models import Product
from .cart import Cart  # Assuming you have a Cart class defined

@method_decorator(csrf_exempt, name='dispatch')
class AddToCartView(View):
    def post(self, request, product_id, *args, **kwargs):
        try:
            product = get_object_or_404(Product, id=product_id)
            cart = Cart(request)
            cart.update(product.id, 1)  # Assuming always adding one quantity
            return JsonResponse({'type': 'success', 'message': 'Product added to cart successfully'})
        except Exception as e:
            return JsonResponse({'type': 'error', 'message': 'Error adding product to cart' + str(e)}, status=500)

        
class CartItemsView(TemplateView):
    template_name = 'cart_detail.html'
    
# @method_decorator(csrf_exempt, name='dispatch')
class UpdateCartItemView(View):
    def post(self, request, *args, **kwargs):
        try:
            product_id = request.POST.get('product_id')
            
            quantity = int(request.POST.get('quantity'))
            
            product = get_object_or_404(Product, id=product_id)
            
            cart= Cart(request)
            cart.update(int(product_id),int(quantity))
            return JsonResponse({'type': 'success', 'message': 'Item Deleted Successfully !'})
            subtotal = quantity * product.price
            
            return JsonResponse({'subtotal': subtotal})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
        



@method_decorator(csrf_exempt, name='dispatch')
class DeleteCart(View):
    def post(self, request, *args, **kwargs):
        try:
            clear_cart = request.POST.get('clear_cart', None)
            if clear_cart == "True":
                cart = Cart(request)
                cart.clear()
                return JsonResponse({'type': 'success', 'message': 'Cart cleared successfully'})
            else:
                return JsonResponse({ 'message': 'Invalid request.'}, status=400)
        except Cart.DoesNotExist:
            return JsonResponse({ 'message': 'Cart does not exist.'}, status=404)
        except Exception as e:
            return JsonResponse({ 'message': str(e)}, status=500)
