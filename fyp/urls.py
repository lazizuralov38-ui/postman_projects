from django.urls import path
from .views import ProductViewSet

urlpatterns = [
    # GET va POST uchun
    path('products/', ProductViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='product-list'),

    # GET, PUT, PATCH va DELETE uchun
    path('products/<int:pk>/', ProductViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='product-detail'),
]