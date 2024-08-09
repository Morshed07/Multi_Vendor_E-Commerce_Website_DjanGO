from django.db import models
from apps.product.models import Product
from apps.category.models import Category
# Create your models here.
class Coupon(models.Model):
    code = models.CharField(max_length=50, unique=True)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField()
    discount = models.IntegerField()
    active = models.BooleanField(default=True)
    minimum_buy_to_use =models.FloatField( blank=True, null= True )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Coupons"
    def __str__(self):
        return self.code
    
