from django.urls import path

from . import views

urlpatterns = [
    path("", views.inventory_page, name="inventory"),
    path("purchase/", views.purchase_page, name="purchase"),
]
