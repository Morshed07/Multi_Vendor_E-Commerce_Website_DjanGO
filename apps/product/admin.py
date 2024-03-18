from django.contrib import admin
from .models import *
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ('title',)}
    list_display = ['title','price','in_stock','section','featured']

admin.site.register(Product, ProductAdmin)