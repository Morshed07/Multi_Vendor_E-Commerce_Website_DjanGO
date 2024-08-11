from django.contrib import admin
from .models import *
# Register your models here.

class SliderAdmin(admin.ModelAdmin):
    list_display = ['heading', 'slider_image','title','is_active','created_at',]

class TopadbannerAdmin(admin.ModelAdmin):
    list_display = ['product', 'category','topadv_image','title','is_active']

class LeftadbannerAdmin(admin.ModelAdmin):
    list_display = ['product', 'title','leftadv_image','is_active']


admin.site.register(Slider, SliderAdmin)
admin.site.register(TopAdBanner, TopadbannerAdmin)
admin.site.register(LeftAdBanner, LeftadbannerAdmin)
admin.site.register(SpecialOffer)