
# from django.conf import settings
# from apps.product.models import Product


# class Cart(object):
#     def __init__(self,request) -> None:
#         self.session = request.session
#         self.cart_id = settings.CART_ID
#         # self.coupon_id = settings.COUPON_ID
#         cart = self.session.get(self.cart_id)
#         # coupon = self.session.get(self.coupon_id)
#         self.cart = self.session[self.cart_id] = cart if cart else {}
#         # self.coupon = self.session[self.coupon_id] = coupon if coupon else None
#         self.shipping_charge = 10  # Example shipping charge
#         self.tax_rate = .10

    
        
#     def update(self,product_id,quantity=1):
#         product = Product.objects.get(id=product_id)
#         self.session[self.cart_id].setdefault(str(product_id),{'quantity':0})
#         updated_quantity = self.session[self.cart_id][str(product_id)]['quantity'] = quantity
#         self.session[self.cart_id][str(product_id)]['quantity'] = updated_quantity
#         self.session[self.cart_id][str(product_id)]['subtotal'] = updated_quantity * product.price

#         if updated_quantity < 1:
#             del self.session[self.cart_id][str(product_id)]
#         self.save()

#     # def add_coupon(self,coupon_id):
#     #     self.session[self.coupon_id] = coupon_id
#     #     self.save()
#     def clear(self):
#         try:
#             del self.session[self.cart_id]
#             # del self.session[self.coupon_id]
            
#         except:
#             pass
#         self.save()




#     def __iter__(self):
#         products = Product.objects.filter(id__in=list(self.cart.keys()))
#         cart = self.cart.copy()

#         for item in products:
#             product = Product.objects.get(id=item.id)
#             cart[str(item.id)]['product'] = {
#                 "id": item.id,
#                 "title": item.title,
#                 "category": item.category.title,
#                 "price": float(item.price),
#                 "thumbnail": item.thumbnail,
#                 "slug": item.slug,
#                 "old_price" : item.old_price
#             }
#             yield cart[str(item.id)]

#     def save(self):
#         self.session.modified = True

#     def __len__(self):
#         return len(list(self.cart.keys()))
    
#     # def clear(self):
#     #     try:
#     #         del self.session[self.cart_id]
#     #         # del self.session[self.coupon_id]
            
#     #     except:
#     #         pass
#     #     self.save()

#     def restore_after_logout(self, cart={}):
#         self.cart = self.session[self.cart_id] = cart
#         self.save()

#     def total(self):
#         amount = sum(product['subtotal'] for product in self.cart.values())

#         # if self.coupon:
#         #     coupon = Coupon.objects.get(id=self.coupon)
#         #     amount -= amount * (coupon.discount / 100)

#         return amount
    
#     def has_product(self, product_id):
#         return str(product_id) in self.cart

#     def grand_total(self):
#         total_amount = self.total()

#         # Calculate tax amount
#         tax_amount = total_amount * self.tax_rate

#         # Calculate grand total including shipping charge and tax
#         grand_total = total_amount + self.shipping_charge + tax_amount

#         return grand_total

from django.conf import settings
from apps.product.models import Product

class Cart:
    def __init__(self, request) -> None:
        self.session = request.session
        self.cart_id = settings.CART_ID
        cart = self.session.get(self.cart_id)
        self.cart = self.session[self.cart_id] = cart if cart else {}
        self.shipping_charge = 10  # Example shipping charge
        self.tax_rate = .10

    def update(self, product_id, quantity=1, size='no size', color='no color'):
        product = Product.objects.get(id=product_id)
        key = f'{product_id}-{size}-{color}'

        # Find existing item with the same product_id, regardless of size and color
        existing_key = None
        for k in self.cart.keys():
            if k.startswith(str(product_id)):
                existing_key = k
                break

        if existing_key:
            # Remove the old entry if the product is already in the cart with different attributes
            if existing_key != key:
                del self.cart[existing_key]
            self.cart[key] = {
                'quantity': quantity,
                'size': size,
                'color': color,
                'subtotal': quantity * product.price
            }
        else:
            # Add new item if no existing product is found
            self.cart[key] = {
                'quantity': quantity,
                'size': size,
                'color': color,
                'subtotal': quantity * product.price
            }

        # Handle quantity less than 1 by removing the item
        if quantity < 1:
            del self.cart[key]

        self.save()


    def __iter__(self):
        product_keys = [key.split('-')[0] for key in self.cart.keys()]
        products = Product.objects.filter(id__in=product_keys)
        cart = self.cart.copy()

        for item in products:
            for key, details in self.cart.items():
                product_id, size, color = key.split('-')
                if str(item.id) == product_id:
                    cart[key]['product'] = {
                        "id": item.id,
                        "title": item.title,
                        "category": item.category.title,
                        "price": float(item.price),
                        "thumbnail": item.thumbnail,
                        "slug": item.slug,
                        "old_price": item.old_price,
                        "size": size,
                        "color": color
                        
                    }
                    yield cart[key]

    def save(self):
        self.session.modified = True

    def __len__(self):
        return len(list(self.cart.keys()))
    
    def clear(self):
        try:
            del self.session[self.cart_id]
            # del self.session[self.coupon_id]
            
        except:
            pass
        self.save()

    def restore_after_logout(self, cart={}):
        self.cart = self.session[self.cart_id] = cart
        self.save()

    def total(self):
        amount = sum(product['subtotal'] for product in self.cart.values())
        return amount

    def has_product(self, product_id, size='no size', color='no color'):
        key = f'{product_id}-{size}-{color}'
        return key in self.cart

    def grand_total(self):
        total_amount = self.total()
        tax_amount = total_amount * self.tax_rate
        grand_total = total_amount + self.shipping_charge + tax_amount
        return grand_total
