from django.urls import path
from .views import ProductListView, home

urlpatterns = [
    path('', home, name='home'),  # This maps the root URL to the home view
    path('api/products/', ProductListView.as_view(), name='product-list'),
]