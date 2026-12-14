from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from common.permissions import HasOperation
from .models import Operation, Role
from .serializers import OperationSerializer, RoleSerializer


class RoleViewSet(viewsets.ModelViewSet):
    # prefetch_related: load every role's operations in one extra query
    queryset = Role.objects.prefetch_related('operations')
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    operations = {
        'list': 'ViewRole',
        'retrieve': 'ViewRole',
        'all_operations': 'ViewRole',
        'create': 'CreateRole',
        'update': 'EditRole',
        'partial_update': 'EditRole',
        'destroy': 'DeleteRole',
    }

    filterset_fields = ['is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['id', 'name', 'is_active']

    def destroy(self, request, *args, **kwargs):
        role = self.get_object()
        if role.users.exists():
            return Response(
                {'detail': 'This role is assigned to users and cannot be deleted.'},
                status=409,
            )
        role.delete()
        return Response(status=204)

    # GET /api/roles/operations/ : every operation, for the permission checkboxes
    @action(detail=False, url_path='operations', pagination_class=None,
            filter_backends=[])
    def all_operations(self, request):
        return Response(OperationSerializer(Operation.objects.all(), many=True).data)
