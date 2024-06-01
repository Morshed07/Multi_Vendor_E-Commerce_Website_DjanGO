from django.urls import reverse
from django.views.generic import (
    TemplateView,
    View,
    DetailView,
    ListView
)
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
import json
import stripe
from .models import *
from apps.cart.cart import Cart
from apps.product.models import Product
from .models import Order
# Create your views here.


class CheckoutView(TemplateView):
    template_name = 'checkout.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stripe_publishable_key'] = settings.STRIPE_PUBLISHABLE_KEY
        return context

class CODPlaceOrder(View):
    def post(self, request, *args, **kwargs):
        if request.method == "POST":
            user = request.user
            order = Order()
            order.user = user
            order.first_name = request.POST.get('f_name')
            order.last_name = request.POST.get('l_name')
            order.email = request.POST.get('email')
            order.mobile_number = request.POST.get('mobile_number')
            order.address = request.POST.get('address')
            order.city = request.POST.get('city')
            order.state = request.POST.get('state')
            order.country = request.POST.get('country')
            order.zip_code = request.POST.get('zip_code')
            order.payment_method = request.POST.get('payment_method')
            grand_total = request.POST.get('grand_total')

            if order.payment_method == 'Cash-on-Delivery':
                order.total_price = grand_total
                order.payable_amount = grand_total
                # Save the order
                order.save()

                cart = Cart(request).cart
                products = Product.objects.filter(id__in=list(cart.keys()))
                for product in products:
                    order_item = OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=cart[str(product.id)]['quantity'],
                        price=product.price
                    )
                    order_item.save()

                    product.quantity -= cart[str(product.id)]['quantity']
                    product.save()

                cart = Cart(self.request)
                cart.clear()

                # Redirect to the order success view with the order ID
                redirect_url = reverse('order_success', kwargs={'pk': order.id})
                return JsonResponse({'redirect_url': redirect_url})
            else:
                return JsonResponse({'redirect_url': reverse('checkout')})
        else:
            return JsonResponse({'error': 'Invalid request method'}, status=400)
        
@csrf_exempt
def stripe_session_checkout(request):
    data = json.loads(request.body)
    cart = Cart(request).cart
    product_ids = list(cart.keys())
    products = Product.objects.filter(id__in=product_ids)

    items = []
    total_price = 0
    
    
    for product in products:
        quantity = cart[str(product.id)]['quantity']
        total_price += int(quantity) * int(product.price)

        items.append({
            'price_data': {
                'currency': 'USD',
                'product_data': {
                    'name': product.title
                },
                'unit_amount': int(product.price) * 100
            },
            'quantity': quantity
        })
    stripe.api_key = settings.STRIPE_SECRET_KEY
    session = stripe.checkout.Session.create(
        payment_method_types = ['card'],
        line_items=items,
        mode='payment',
        success_url='https://localhost:8000/order-view/',
        cancel_url='https://localhost:8000/',
    )
    payment_intent = session.payment_intent
    order = Order.objects.create(
        user = request.user,
        first_name = data['f_name'],
        last_name = data['l_name'],
        email = data['email'],
        mobile_number = data['mobile_number'],
        address = data['address'],
        city = data['city'],
        state = data['state'],
        country = data['country'],
        zip_code = data['zip'],
        payment_method = data['selectedPayment'],
        total_price = total_price,
        payable_amount = data['grandTotal'],
        payment_status = 'Paid'
    )
    cart = Cart(request).cart
    products = Product.objects.filter(id__in=list(cart.keys()))
    for product in products:
        order_item = OrderItem.objects.create(
            order=order, 
            product=product, 
            quantity=cart[str(product.id)]['quantity'],
            price = product.price
            )
        order_item.save()

        product.quantity -= cart[str(product.id)]['quantity']
        product.save()
    cart.clear()
    return JsonResponse({'session': session, 'order':payment_intent})

class OrderDetailView(DetailView):
    model = Order
    template_name = 'order_detail.html'
    context_object_name = 'order'

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add in any extra context variables here
        order = self.get_object()
        context['orderitems'] = OrderItem.objects.filter(order = order)
        # You can add more custom context here as needed
        return context
    
class OrderListView(ListView):
    model = Order
    template_name = 'order_list.html'
    context_object_name = 'orders'

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add any additional context if needed
        context['additional_info'] = 'This is some additional context data for the list view'
        return context
    
class OrderSuccessView(DetailView):
    model = Order
    template_name = 'order_success.html'
    context_object_name = 'order'

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add in any extra context variables here
        order = self.get_object()
        context['orderitems'] = OrderItem.objects.filter(order = order)
        # You can add more custom context here as needed
        return context