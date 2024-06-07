from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
   
    ###added manually###
    path("ckeditor5/", include('django_ckeditor_5.urls')),
    
    
    path('', include('apps.authentication.urls')),
    path('', include('apps.core.urls')),
    path('', include('apps.banner.urls')),
    path('', include('apps.product.urls')),
    path('', include('apps.category.urls')),
    path('', include('apps.cart.urls')),
    path('', include('apps.order.urls')),
    path('', include('apps.wishlist.urls')),
    
    


]+ static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
