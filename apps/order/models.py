from django.db import models
from shortuuid.django_fields import ShortUUIDField
import uuid
from django.conf import settings
from apps.product.models import Product
# Create your models here.


class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    order_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    first_name = models.CharField(max_length = 150)
    last_name = models.CharField(max_length = 150)
    email = models.EmailField(max_length = 150)
    mobile_number = models.CharField(max_length = 14)
    address = models.TextField()
    city = models.CharField(max_length = 50)
    state = models.CharField(max_length = 50)
    country = models.CharField(max_length = 50)
    zip_code = models.CharField(max_length = 50)
    total_price = models.IntegerField(null = False)
    coupon = models.CharField(max_length=150, blank= True, null= True)
    payment_method = models.CharField(max_length=150, null=False)
    payment_id = models.CharField(max_length=200, null=True, blank = True)
    payment_status_choices = (
        ('Not Paid', 'Not Paid'),
        ('Paid', 'Paid'),
    )
    payment_status = models.CharField(max_length=250 , choices=payment_status_choices, default='Not Paid')
    payable_amount = models.CharField(max_length=250, blank= True, null= True)
    orderstatus = (
        ('Pending','Pending'),
        ('Order Confirmed', 'Order Confirmed'),
        ('Out for Delivery','Out For Delivery'),
        ('Delivered', 'Delivered'),
        ('Canceled', 'Canceled')
    )
    status  = models.CharField(max_length=250 , choices=orderstatus, default='Pending')
    tracking_no = ShortUUIDField(
        length=10,
        max_length=40,
        alphabet="1234567890",
    )
    # date and time of the order placement
    created_at = models.DateTimeField(auto_now_add= True)
    updated_at = models.DateTimeField(auto_now = True)
    
    class Meta:
        ordering = ['-id']
        verbose_name_plural = 'Orders'
    def __str__(self) -> str:
        return "{} - {}".format(self.first_name, self.tracking_no)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name = 'orderitems', on_delete = models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(null=False)
    price = models.IntegerField(null = False)
    size = models.CharField(max_length=50, default='no size')
    color = models.CharField(max_length=50, default='no color')

    class Meta:
        ordering = ['-id']
        verbose_name_plural = 'Order Items'
    def __str__(self) -> str:
        return "{} {}".format(self.order.id , self.order.tracking_no)