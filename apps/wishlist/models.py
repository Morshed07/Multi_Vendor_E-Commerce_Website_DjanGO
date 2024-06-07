from django.db import models
from apps.authentication.models import User
from apps.product.models import Product
# Create your models here.

class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete= models.CASCADE)
    product = models.ForeignKey(Product, on_delete= models.CASCADE, related_name="wishlist")
    created_at = models.DateTimeField(auto_now_add= True)
    class Meta:
        unique_together = ('user', 'product')
        verbose_name_plural = 'Wish List'
        def __str__(self) -> str:
            return self.product.title