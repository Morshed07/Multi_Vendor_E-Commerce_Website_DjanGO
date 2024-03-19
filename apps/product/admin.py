from django.contrib import admin
from .models import *
# Register your models here.

class ColorAdmin(admin.ModelAdmin):
    list_display = ['title', 'product_color']

class SizeAdmin(admin.ModelAdmin):
    list_display = ['size']
class AdditionalImagesAdmin(admin.TabularInline):
    model = AdditionalImages

class AdditionalInformationAdmin(admin.TabularInline):
    model=AdditionalInformations

class ProductAdmin(admin.ModelAdmin):
    inlines=[
        AdditionalImagesAdmin,
        AdditionalInformationAdmin
    ]
    prepopulated_fields = {"slug": ('title',)}
    list_display = ['title','price','in_stock','section','featured']
    

class SectionAdmin(admin.ModelAdmin):
    list_display = ['title']

admin.site.register(Product, ProductAdmin)
admin.site.register(Section, SectionAdmin)
admin.site.register(Size, SizeAdmin)
admin.site.register(Color, ColorAdmin)