from django.db import models
from apps.category.models import Sub_Category
from shortuuid.django_fields import ShortUUIDField
from ckeditor.fields import RichTextField
from taggit.managers import TaggableManager
from django.utils.safestring import mark_safe
# Create your models here.
DESIGNATION_CHOICES = [
        ('Mall', 'Mall'),
        ('HOT', 'HOT'),
        ('SALE', 'SALE'),
        ('NEW', 'NEW'),
    ]
class Sections(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
class Product(models.Model):
    category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE, related_name="products")
    brand = models.CharField(max_length=100,null = True, blank = True)

    title = models.CharField(max_length=250)
    slug= models.SlugField(max_length=250,unique=True)
    thumbnail = models.URLField()
    description = RichTextField(blank=True, null= True, default="N/A")
    price = models.IntegerField(default="0")
    old_price = models.IntegerField(default="0",blank = True)
    featured = models.BooleanField(default=False)
    designation = models.CharField(max_length=20, choices=DESIGNATION_CHOICES, blank =True)
    tags = TaggableManager(blank=True)
    
    section = models.ForeignKey(Sections, on_delete=models.CASCADE, blank=True, null=True)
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

    def product_thumbnail(self):
        return mark_safe('<img src="/media/%s" width = "70" height = "70" />' % (self.thumbnail))

    def __str__(self) -> str:
        return self.title
    
    @property
    def related(self):
        return self.category.products.all().exclude(pk=self.pk)