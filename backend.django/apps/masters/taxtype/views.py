from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from common.permissions import HasOperation
from .models import TaxType
from .serializers import TaxTypeSerializer

# Create your views here.
class TaxTypeViewSet(viewsets.ModelViewSet):
    queryset = TaxType.objects.all()
    serializer_class = TaxTypeSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    # The operation each action needs
    operations = {
        'list': 'ViewTaxType',
        'retrieve': 'ViewTaxType',
        'create': 'CreateTaxType',
        'update': 'EditTaxType',
        'partial_update': 'EditTaxType',
        'destroy': 'DeleteTaxType',
    }

    # Filtering
    filterset_fields = ['is_active']

    # Searching
    search_fields = ['name']

    # Sorting
    ordering_fields = ['id', 'name', 'tax_rate', 'is_active']
