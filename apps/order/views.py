from django.shortcuts import render

# Create your views here.


def PlaceOrder(request):
    return render(request, 'checkout.html')