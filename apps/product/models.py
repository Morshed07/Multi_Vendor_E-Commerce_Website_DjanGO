from django.db import models
from apps.category.models import Sub_Category
from shortuuid.django_fields import ShortUUIDField
from django_ckeditor_5.fields import CKEditor5Field
from taggit.managers import TaggableManager
from django.utils.safestring import mark_safe
from django.core.validators import MaxValueValidator, MinValueValidator
from apps.authentication.models import User
# Create your models here.
LABEL_CHOICES = [
        ('Mall', 'Mall'),
        ('Hot', 'Hot'),
        ('Sale', 'Sale'),
        ('New', 'New'),
    ]
class Section(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
class Color(models.Model):
    title = models.CharField(max_length=25)
    color_code = models.CharField(max_length=10)
    class Meta:
        verbose_name_plural='Colores'
    
    def product_color(self):
        return mark_safe('<div style="background-color:%s; width:50px; height:20px;"></div>' % (self.color_code))

    def __str__(self):
        return self.title
        
class Size(models.Model):
    size = models.CharField(max_length=20)

    class Meta:
        verbose_name_plural = 'Sizes'
    def __str__(self) -> str:
        return self.size
    
class Brand(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    icons = models.ImageField(upload_to='brand_icons')
    featured = models.BooleanField(default=True)
    class Meta:
        verbose_name_plural = 'Brands'
    
    def brand_icons(self):
        return mark_safe('<img src="/media/%s" width = "50" height = "50" />' % (self.icons))

    def __str__(self) -> str:
        return self.title
    
# class Vendor(models.Model):
#     title = models.CharField(max_length=100)
#     slug = models.SlugField(max_length=100)
#     image = models.ImageField(upload_to='vendor_images',null=True,blank=True)
#     address = models.CharField(max_length=250)
#     phone = models.CharField(max_length=100)
#     email = models.EmailField(max_length=100)
#     website = models.URLField(max_length=100,null=True,blank=True)
#     featured = models.BooleanField(default=True)
#     varified = models.BooleanField(default=False)
#     class Meta:
#         verbose_name_plural = 'Vendors'

#     def vendor_image(self):
#         return mark_safe('<img src="/media/%s" width = "50" height = "50" />' % (self.image))
 
#     def __str__(self) -> str:
#         return self.title

class Product(models.Model):
    category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="products",null=True,blank=True)
    # vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name="products",blank=True,null=True)

    title = models.CharField(max_length=250)
    slug= models.SlugField(max_length=250,unique=True)
    thumbnail = models.URLField()
    description = CKEditor5Field(blank=True, null= True, default="N/A",config_name='extends')
    price = models.IntegerField(default="0")
    old_price = models.IntegerField(default="0",blank = True)
    featured = models.BooleanField(default=False)
    label = models.CharField(max_length=20, choices=LABEL_CHOICES, blank =True)
    tags = TaggableManager(blank=True)
    color = models.ManyToManyField(Color,related_name="product_colors",blank=True)
    sizes = models.ManyToManyField(Size, blank=True)
    section = models.ManyToManyField(Section, blank=True)
    quantity = models.PositiveIntegerField(default = 100)
    in_stock = models.BooleanField(default=True)

    sku = ShortUUIDField(
        length=8,
        max_length=10,
        alphabet="12345ABCDEFGH",
        unique = True,
    )

    creatd_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True,blank=True)

    class Meta:
        ordering = ['-id']
        verbose_name_plural = "Products"
    def product_thumbnail(self):
        return mark_safe('<img src="/media/%s" width = "70" height = "70" />' % (self.thumbnail))

    def __str__(self) -> str:
        return self.title
    
    
    def get_percentage(self):
        new_price = ( (self.old_price-self.price) / self.old_price ) * 100 
        return new_price
    
    @property
    def related(self):
        return self.category.products.all().exclude(pk=self.pk)
    
class AdditionalImages(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='additional_images')

    images = models.URLField()
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Additional Images'

    

class AdditionalInformations(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    
    specifications = models.CharField(max_length=100,null=True,blank=True)
    details = models.CharField(max_length=100,null=True,blank=True)
    class Meta:
        verbose_name_plural = 'Additional Informations'

class ProductReview(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.product.title} - {self.rating} by {self.user.username}'