from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from common.permissions import HasOperation
from .models import Unit
from .serializers import UnitSerializer

# Create your views here.
class UnitViewSet(viewsets.ModelViewSet):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    # The operation each action needs
    operations = {
        'list': 'ViewUnit',
        'retrieve': 'ViewUnit',
        'create': 'CreateUnit',
        'update': 'EditUnit',
        'partial_update': 'EditUnit',
        'destroy': 'DeleteUnit',
    }

    # Filtering
    filterset_fields = ['is_active']

    # Searching
    search_fields = ['name']

    # Sorting
    ordering_fields = ['id', 'name', 'is_active']
