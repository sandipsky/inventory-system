from rest_framework import serializers
from .models import Packing


class PackingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Packing
        fields = ['id', 'name', 'is_active']
