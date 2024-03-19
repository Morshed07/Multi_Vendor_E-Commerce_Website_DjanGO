from django.db import models
from shortuuid.django_fields import ShortUUIDField
from django.utils.safestring import mark_safe
# Create your models here.

class Category(models.Model):
    cid = ShortUUIDField(
        length=12,
        max_length=20,
        prefix="cat_",
        alphabet="abcdefg1234",
        unique = True
    )
    parent = models.ForeignKey('self', related_name='children', on_delete=models.CASCADE, blank=True, null=True)
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, unique=True)
    icon = models.ImageField(upload_to='category_icons', blank=True, null=True)
    featured = models.BooleanField(default=False)
    
    class Meta:
        verbose_name_plural = 'Categories'

    def category_icon(self):
        return mark_safe('<img src="/media/%s" width = "50" height = "50" />' % (self.icon))
    

    def __str__(self) -> str:
        return self.title