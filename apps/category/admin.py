from django.contrib import admin
from .models import *
# Register your models here.

class Main_CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'mcategory_icon', 'title' )


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','title')


class Sub_CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','scategory_image','title')

admin.site.register(Main_Category, Main_CategoryAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Sub_Category, Sub_CategoryAdmin)