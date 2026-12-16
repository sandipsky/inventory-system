import django_filters
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from common.permissions import HasOperation
from .models import Account, AccountType
from .serializers import AccountSerializer


class AccountFilter(django_filters.FilterSet):
    # The whole type name, any case: "Payables" doesn't match "Other Payables"
    account_type = django_filters.CharFilter(field_name='account_type__name', lookup_expr='iexact')

    class Meta:
        model = Account
        fields = ['account_type', 'is_active', 'is_system_generated']


class AccountViewSet(viewsets.ModelViewSet):
    queryset = Account.objects.select_related('account_type', 'parent')
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated, HasOperation]

    # The operation each action needs
    operations = {
        'list': 'ViewAccountMaster',
        'retrieve': 'ViewAccountMaster',
        'types': 'ViewAccountMaster',
        'parents': 'ViewAccountMaster',
        'create': 'CreateAccountMaster',
        'update': 'EditAccountMaster',
        'partial_update': 'EditAccountMaster',
        'destroy': 'DeleteAccountMaster',
    }

    # Filtering
    filterset_class = AccountFilter

    # Searching
    search_fields = ['account_name', 'account_code']

    # Sorting
    ordering_fields = ['id', 'account_code', 'account_name', 'account_type__name', 'is_active']

    @action(detail=False)
    def types(self, request):
        """GET types/: the type names under each heading (Assets, Liability, ...)."""
        groups = {}
        for account_type in AccountType.objects.all():
            groups.setdefault(account_type.heading, []).append(account_type.name)
        return Response([{'heading': heading, 'types': names} for heading, names in groups.items()])

    @action(detail=False, url_path=r'parents/(?P<account_type>[^/]+)')
    def parents(self, request, account_type):
        """GET parents/<type>/: the accounts that can parent one of this type."""
        accounts = Account.objects.filter(account_type__name=account_type,
                                          is_active=True, is_system_generated=True)
        return Response([{'id': account.id, 'name': account.account_name} for account in accounts])

    def destroy(self, request, *args, **kwargs):
        if not self.get_object().deletable:
            return Response({'detail': 'Selected Account cannot be deleted'}, status=400)
        return super().destroy(request, *args, **kwargs)
