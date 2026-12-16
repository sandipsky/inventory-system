from rest_framework import serializers
from .models import Account, AccountType


class ParentIdField(serializers.PrimaryKeyRelatedField):
    """The parent account's id. 0 means no parent, as in the Java API."""

    def to_internal_value(self, data):
        if data in (0, '0'):
            return None
        return super().to_internal_value(data)


class AccountSerializer(serializers.ModelSerializer):
    # Sent and returned as the type's name: "account_type": "Payables"
    account_type = serializers.SlugRelatedField(slug_field='name', queryset=AccountType.objects.all())
    parent_id = ParentIdField(source='parent', queryset=Account.objects.all(),
                              required=False, allow_null=True)
    parent_account_name = serializers.CharField(source='parent.account_name', read_only=True,
                                                allow_null=True)

    class Meta:
        model = Account
        fields = [
            'id', 'account_code', 'account_name', 'account_type',
            'parent_id', 'parent_account_name',
            'is_active', 'is_system_generated', 'deletable', 'remarks',
        ]
        # Set by the seed data only: a client can't make a system account deletable
        read_only_fields = ['is_system_generated', 'deletable']

    def to_representation(self, account):
        data = super().to_representation(account)
        data['parent_id'] = data['parent_id'] or 0
        return data

    def validate_account_code(self, value):
        # Store a blank code as NULL, so many accounts can have none
        return value or None

    def validate(self, attrs):
        account = self.instance
        account_type = attrs.get('account_type', account.account_type if account else None)
        parent = attrs.get('parent', account.parent if account else None)

        # Purchases, sales and payments find system accounts by name and type
        if account and account.is_system_generated:
            for field, label in (('account_name', 'name'), ('account_type', 'type'), ('parent', 'parent')):
                if field in attrs and attrs[field] != getattr(account, field):
                    raise serializers.ValidationError(f'A system account keeps its {label}')

        if parent is not None:
            if account and parent.pk == account.pk:
                raise serializers.ValidationError({'parent_id': 'An account cannot be its own parent'})
            if parent.account_type_id != account_type.id:
                raise serializers.ValidationError(
                    {'parent_id': 'The parent account must be of the same type'})
        return attrs
