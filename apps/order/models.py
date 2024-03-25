from django.db import models
from shortuuid.django_fields import ShortUUIDField
from apps.authentication.models  import User
from apps.product.models import Product
# Create your models here.


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
   
    first_name = models.CharField(max_length = 150)
    last_name = models.CharField(max_length = 150)
    mobile_number = models.CharField(max_length = 14)
    address = models.TextField()
    city = models.CharField(max_length = 50)
    state = models.CharField(max_length = 50)
    country = models.CharField(max_length = 50)
    zip_code = models.CharField(max_length = 50)
    total_price = models.IntegerField(null = False)
    payment_mode = models.CharField(max_length=150, null=False)
    payment_id = models.CharField(max_length=200, null=True)
    
    orderstatus = (
        ('Received','Received'),
        ('Processing', 'Processing'),
        ('Out for Delivery','Out For Delivery'),
        ('Delivered', 'Delivered')
    )
    status  = models.CharField(max_length=10 , choices=orderstatus, default='Received')
    tracking_no = ShortUUIDField(
        length=10,
        max_length=40,
        prefix="AMRT-BDTCN-",
        alphabet="1234567890",
    )
    # date and time of the order placement
    created_at = models.DateTimeField(auto_now_add= True)
    updated_at = models.DateTimeField(auto_now = True)
    
    def __str__(self) -> str:
        return "{} - {}".format(self.id, self.tracking_no)