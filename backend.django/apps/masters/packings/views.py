from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from common.permissions import HasOperation
from .models import Packing
from .serializers import PackingSerializer

# Create your views here.
class PackingViewSet(viewsets.ModelViewSet):
    queryset = Packing.objects.all()
    serializer_class = PackingSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    # The operation each action needs
    operations = {
        'list': 'ViewPacking',
        'retrieve': 'ViewPacking',
        'create': 'CreatePacking',
        'update': 'EditPacking',
        'partial_update': 'EditPacking',
        'destroy': 'DeletePacking',
    }

    # Filtering
    filterset_fields = ['is_active']

    # Searching
    search_fields = ['name']

    # Sorting
    ordering_fields = ['id', 'name', 'is_active']
