from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),


    path('ckeditor/', include('ckeditor_uploader.urls')),
    
    path('',include('apps.userauths.urls')),
    path('',include('apps.core.urls')),
    path('',include('apps.category.urls')),
    path('',include('apps.product.urls')),
    path('',include('apps.vendor.urls')),
    




] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

