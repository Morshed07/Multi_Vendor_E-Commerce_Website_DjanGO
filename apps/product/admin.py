from django.contrib import admin
from .models import *
# Register your models here.

class ColorAdmin(admin.ModelAdmin):
    list_display = ['title', 'product_color']

class BrandAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ('title',)}
    list_display = ['title','brand_icons','featured']

# class VendorAdmin(admin.ModelAdmin):
#     prepopulated_fields = {"slug": ('title',)}
#     list_display = ['title','vendor_image','varified','featured','phone','email']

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
    list_display = ['title','price','in_stock','featured']

class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at', 'product')
    search_fields = ('product__name', 'user__username', 'review_text')

class SectionAdmin(admin.ModelAdmin):
    list_display = ['title']

admin.site.register(Product, ProductAdmin)
admin.site.register(Section, SectionAdmin)
admin.site.register(Size, SizeAdmin)
admin.site.register(Color, ColorAdmin)
admin.site.register(Brand, BrandAdmin)
# admin.site.register(Vendor, VendorAdmin)
admin.site.register(ProductReview, ProductReviewAdmin)