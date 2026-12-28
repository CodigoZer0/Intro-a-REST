from django.urls import path
from .views import ProductsAPIView

urlpatterns = [
    path("products/", ProductsAPIView.as_view(), name="product-list-create"),
    path("products/<slug:slug>/", ProductsAPIView.as_view(), name="product-detail"),
]