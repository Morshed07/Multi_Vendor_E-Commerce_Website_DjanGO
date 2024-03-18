from django.db import models
from django.utils.safestring import mark_safe
# Create your models here.
class Main_Category(models.Model):
    title  =  models.CharField(max_length= 150, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    icon = models.ImageField(upload_to='main_category_icons',null=True, blank=True)
    class Meta:
        ordering = ['title']
        verbose_name_plural =  'Main Categories'

    def mcategory_icon(self):
        return mark_safe('<img src="/media/%s" width = "50" height = "50" />' % (self.icon))
    
    def __str__(self) -> str:
        return self.title
    
class Category(models.Model):
    m_cat = models.ForeignKey(Main_Category, related_name='main_category', on_delete = models.CASCADE, null=True)
    title  = models.CharField(max_length = 150, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    class Meta:
        ordering = ['title']
        verbose_name_plural =  'Categories'

    def __str__(self) -> str:
        return self.title + "<<" + self.m_cat.title
    
class Sub_Category(models.Model):
    cat = models.ForeignKey(Category, related_name='category', on_delete = models.CASCADE, null=True, blank = True)
    title = models.CharField(max_length = 150, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    image = models.ImageField(upload_to='sub_category_images', null=True, blank=True)
    is_featured = models.BooleanField(default=True)
    class Meta:
        ordering = ['title']
        verbose_name_plural =  'Sub Categories'

    def scategory_image(self):
        return mark_safe('<img src="/media/%s" width = "70" height = "70" />' % (self.image))

    def __str__(self) -> str:
        # return self.cat.m_cat.title + ">>" + self.cat.title + ">>" + self.title
        return self.title