from rest_framework import serializers
from .models import TaxType


class TaxTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = TaxType
        fields = ['id', 'name', 'tax_rate', 'is_active']
        # Return the rate as a number (13.0), not a string ("13.00")
        extra_kwargs = {'tax_rate': {'coerce_to_string': False}}
