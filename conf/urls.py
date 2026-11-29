from django.contrib import admin
from django.urls import path, include
from catalog.views import about
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("about/", about, name="about"),
    path("", include("catalog.urls")),
    path("", include("shop_admin.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
