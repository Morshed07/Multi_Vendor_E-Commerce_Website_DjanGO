from django.contrib import admin
from .models import User , Profile
# Register your models here.

class ProfileAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name', 'mobile_number','city','Zip_code']
    search_fields = ['mobile_number']


admin.site.register(User)
admin.site.register(Profile, ProfileAdmin)