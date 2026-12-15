from django.db import transaction
from rest_framework import serializers
from apps.masters.category.models import Category
from apps.masters.packings.models import Packing
from apps.masters.taxtype.models import TaxType
from apps.masters.units.models import Unit
from .models import BonusInfo, Product


class BonusInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = BonusInfo
        fields = ['id', 'min_quantity', 'bonus_quantity']


class ProductSerializer(serializers.ModelSerializer):
    # Sent and returned as ids: "unit_id": 6
    unit_id = serializers.PrimaryKeyRelatedField(source='unit', queryset=Unit.objects.all())
    category_id = serializers.PrimaryKeyRelatedField(
        source='category', queryset=Category.objects.all(), required=False, allow_null=True)
    packing_id = serializers.PrimaryKeyRelatedField(
        source='packing', queryset=Packing.objects.all(), required=False, allow_null=True)
    tax_type_id = serializers.PrimaryKeyRelatedField(
        source='tax_type', queryset=TaxType.objects.all(), required=False, allow_null=True)

    # Returned only: the linked records' names
    unit_name = serializers.CharField(source='unit.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True, allow_null=True)
    packing_name = serializers.CharField(source='packing.name', read_only=True, allow_null=True)
    tax_type_name = serializers.CharField(source='tax_type.name', read_only=True, allow_null=True)
    tax_rate = serializers.SerializerMethodField()
    product_types = serializers.SerializerMethodField()

    bonus_infos = BonusInfoSerializer(many=True, required=False)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'code', 'barcode', 'remarks',
            'cost_price', 'selling_price', 'mrp', 'max_stock', 'min_stock', 'valuation_method',
            'unit_id', 'unit_name', 'category_id', 'category_name',
            'packing_id', 'packing_name', 'tax_type_id', 'tax_type_name', 'tax_rate',
            'is_active', 'purchasable', 'sellable', 'service_item', 'product_types',
            'is_batch_available', 'has_expiry_date', 'has_manufacturing_date',
            'bonus_infos',
        ]

    def get_tax_rate(self, product):
        return product.tax_type.tax_rate if product.tax_type else 0

    def get_product_types(self, product):
        types = []
        if product.purchasable:
            types.append('Purchasable')
        if product.sellable:
            types.append('Sellable')
        return types

    # DRF doesn't save nested lists, so take bonus_infos out and save them here
    @transaction.atomic
    def create(self, validated_data):
        bonus_infos = validated_data.pop('bonus_infos', [])
        product = Product.objects.create(**validated_data)
        for bonus in bonus_infos:
            BonusInfo.objects.create(product=product, **bonus)
        return product

    @transaction.atomic
    def update(self, product, validated_data):
        bonus_infos = validated_data.pop('bonus_infos', None)
        product = super().update(product, validated_data)
        if bonus_infos is not None:  # a sent list replaces the old one
            product.bonus_infos.all().delete()
            for bonus in bonus_infos:
                BonusInfo.objects.create(product=product, **bonus)
        return product