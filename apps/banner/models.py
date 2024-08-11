from django.db import models
from apps.product.models import *
from apps.category.models import *
# Create your models here.


class Slider(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True,blank=True)
    main_category = models.ForeignKey(Main_Category, on_delete= models.CASCADE,null=True,blank=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE,null=True,blank=True)
    # vendor  =  models.ForeignKey(Vendor, on_delete=models.CASCADE,null=True,blank=True)
    category = models.CharField(max_length=50,null= True, blank= True)
    heading = models.CharField(max_length= 100)
    title = models.CharField(max_length=150,null=True,blank=True)
    image = models.ImageField(upload_to='banner_images')
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Sliders"

    def slider_image(self):
        return mark_safe('<img src="/media/%s" width = "150" height = "60" />' % (self.image))

    def __str__(self):
        return self.heading
    
class TopAdBanner(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    category = models.CharField(max_length=50,null= True, blank= True)
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='topadbanner_images')
    is_active = models.BooleanField(default=False)

    class Meta :
        verbose_name_plural = "Top Advertisement Banners"

    def topadv_image(self):
        return mark_safe('<img src="/media/%s" width = "100" height = "60" />' % (self.image))

    def __str__(self):
        return self.title

class LeftAdBanner(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='leftadbanner_images')
    is_active = models.BooleanField(default=False)

    class Meta :
        verbose_name_plural = "Left Advertisement Banners"

    def leftadv_image(self):
        return mark_safe('<img src="/media/%s" width = "100" height = "60" />' % (self.image))

    def __str__(self):
        return self.title
    
class SpecialOffer(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='specialoffer_images')
    discount_parcentage_image = models.ImageField(upload_to='offer_parcent_image')
    timer = models.CharField(max_length=155,help_text='Y-M-D')
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Special Offers'

    def __str__(self) -> str:
        return f'{self.product.title} title:{self.title}'
