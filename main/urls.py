from django.urls import path
from .views import ProductListView, ProductCreateView, search_products

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('create/', ProductCreateView.as_view(), name='product_create'),
    path('search/', search_products, name='search_products'),
]
