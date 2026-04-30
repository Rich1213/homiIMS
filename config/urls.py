from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("products/", include("apps.catalog.urls")),
    path("upload/", include("apps.sales.urls")),
    path("inventory/", include("apps.inventory.urls")),
    path("forecast/", include("apps.forecast.urls")),
    path("promotions/", include("apps.promotions.urls")),
    path("analytics/", include("apps.analytics.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
