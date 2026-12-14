from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from common.permissions import HasOperation
from .models import Category
from .serializers import CategorySerializer

# Create your views here.
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, HasOperation]

    # The operation each action needs
    operations = {
        'list': 'ViewCategory',
        'retrieve': 'ViewCategory',
        'create': 'CreateCategory',
        'update': 'EditCategory',
        'partial_update': 'EditCategory',
        'destroy': 'DeleteCategory',
    }

    # Filtering
    filterset_fields = ['is_active']

    # Searching
    search_fields = ['name']

    # Sorting
    ordering_fields = ['id', 'name', 'is_active']
