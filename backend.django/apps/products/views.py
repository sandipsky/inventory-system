from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from common.permissions import HasOperation
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    # Load the linked records in the same query instead of one query per row
    queryset = (Product.objects
                .select_related('unit', 'category', 'packing', 'tax_type')
                .prefetch_related('bonus_infos'))
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    operations = {
        'list': 'ViewProduct',
        'retrieve': 'ViewProduct',
        'create': 'CreateProduct',
        'update': 'EditProduct',
        'partial_update': 'EditProduct',
        'destroy': 'DeleteProduct',
    }

    filterset_fields = ['is_active', 'category', 'unit', 'purchasable', 'sellable', 'service_item']
    search_fields = ['name', 'code', 'barcode', 'category__name']
    ordering_fields = ['id', 'name', 'code', 'cost_price', 'selling_price', 'mrp']