from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    """
    Bu ViewSet avtomatik ravishda barcha HTTP metodlarini ta'minlaydi:
    - GET (Ro'yxatni olish / Bitta obyektni olish)
    - POST (Yangi yaratish)
    - PUT (To'liq yangilash)
    - PATCH (Qisman yangilash)
    - DELETE (O'chirish)
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
