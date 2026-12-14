from rest_framework import serializers
from .models import Operation, Role


class OperationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Operation
        fields = ['id', 'name']


class RoleSerializer(serializers.ModelSerializer):
    # Read: the role's operations as [{id, name}]
    operations = OperationSerializer(many=True, read_only=True)
    # Write: the ids to give the role, e.g. [1, 2, 5]
    operation_ids = serializers.PrimaryKeyRelatedField(
        source='operations', queryset=Operation.objects.all(),
        many=True, write_only=True, required=False,
    )

    class Meta:
        model = Role
        fields = ['id', 'name', 'description', 'is_active', 'operations', 'operation_ids']
