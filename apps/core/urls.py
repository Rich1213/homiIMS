from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("health", views.health_check, name="health"),
    path("sales-live/", views.sales_live, name="sales_live"),
    path("settings/", views.settings_page, name="settings"),
]
