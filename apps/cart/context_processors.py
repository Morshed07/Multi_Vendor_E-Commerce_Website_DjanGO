from .cart import Cart

def cart(request):
    cart = Cart(request)

    if len(list(cart.cart.keys())) < 1:
        try:
            del cart.session[cart]
        except:
            pass
    return {"cart":Cart(request)}