from django.http import JsonResponse
from django.views.generic import (
    View,
    TemplateView
)
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.utils import timezone
from apps.product.models import Product
from .models import *
from .cart import Cart  # Assuming you have a Cart class defined


@method_decorator(csrf_exempt, name='dispatch')
class AddToCartView(View):
    def post(self, request, product_id, *args, **kwargs):
        try:
            product = get_object_or_404(Product, id=product_id)
            size = request.POST.get('size', 'no size')
            color = request.POST.get('color', 'no color')
            print(size)
            print(color)
            cart = Cart(request)

            if cart.has_product(product.id, size, color):
                cart.update(product.id, 1, size=size, color=color)
                return JsonResponse({'type': 'info', 'message': 'Product with selected options is already in your cart, updating quantity and options.'})

            cart.update(product.id, 1, size=size, color=color)
            return JsonResponse({'type': 'success', 'message': 'Product added to cart successfully'})

        except Exception as e:
            return JsonResponse({'type': 'error', 'message': 'Error adding product to cart: ' + str(e)}, status=500)

        
class CartItemsView(TemplateView):
    template_name = 'cart_detail.html'
    
# @method_decorator(csrf_exempt, name='dispatch')
class UpdateCartItemView(View):
    def post(self, request, *args, **kwargs):
        try:
            product_id = request.POST.get('product_id')
            
            quantity = int(request.POST.get('quantity'))

            size = request.POST.get('size')
            color = request.POST.get('color')
            
            product = get_object_or_404(Product, id=product_id)
            
            cart= Cart(request)
            cart.update(int(product_id),int(quantity),size=size,color=color)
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
                return JsonResponse({'type': 'error', 'message': "Cart can't be cleared !"}, status=400)
        except Cart.DoesNotExist:
            return JsonResponse({ 'message': 'Cart does not exist.'}, status=404)
        except Exception as e:
            return JsonResponse({ 'message': str(e)}, status=500)

class AddCoupon(View):
    def post(self, *args, **kwargs):
        code = self.request.POST.get('coupon', '')
        coupon = Coupon.objects.filter(code__iexact=code, active=True)
        cart = Cart(self.request)
        if coupon.exists():
            coupon = coupon.first()
            current_date = timezone.now().date()
            active_date = coupon.valid_from.date()
            expiry_date = coupon.valid_to.date()

            if current_date > expiry_date:
                return JsonResponse({'type': 'warning', 'message': 'The coupon has expired!'})

            if current_date < active_date:
                return JsonResponse({'type': 'warning', 'message': 'The coupon is not yet available!'})

            if cart.total() < coupon.minimum_buy_to_use:
                remaining_amount = coupon.minimum_buy_to_use - cart.total()
                return JsonResponse({'type': 'warning', 'message': f'Add {remaining_amount} more to use this coupon.'})
                

            cart.add_coupon(coupon.id)
            return JsonResponse({'type': 'success', 'message': 'Your coupon has been applied successfully!'})

        else:
            return JsonResponse({'type': 'error', 'message': 'Invalid coupon code!'})