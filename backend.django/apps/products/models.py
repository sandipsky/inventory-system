from django.db import models
from apps.masters.category.models import Category
from apps.masters.packings.models import Packing
from apps.masters.taxtype.models import TaxType
from apps.masters.units.models import Unit


class Product(models.Model):
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=50, blank=True)
    barcode = models.CharField(max_length=50, blank=True)
    remarks = models.TextField(blank=True)

    cost_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    selling_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    mrp = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    max_stock = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    min_stock = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    valuation_method = models.CharField(max_length=30, default='FIFO')

    # PROTECT: a unit/category/... in use by a product can't be deleted
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=True, blank=True)
    packing = models.ForeignKey(Packing, on_delete=models.PROTECT, null=True, blank=True)
    tax_type = models.ForeignKey(TaxType, on_delete=models.PROTECT, null=True, blank=True)

    # Named like the API's JSON: the type flags have no is_ prefix
    is_active = models.BooleanField(default=True)
    purchasable = models.BooleanField(default=True)
    sellable = models.BooleanField(default=True)
    service_item = models.BooleanField(default=False)
    is_batch_available = models.BooleanField(default=False)
    has_expiry_date = models.BooleanField(default=False)
    has_manufacturing_date = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'products'
        ordering = ['id']


class BonusInfo(models.Model):
    """Buy at least min_quantity, get bonus_quantity free."""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='bonus_infos')
    min_quantity = models.DecimalField(max_digits=12, decimal_places=2)
    bonus_quantity = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'product_bonus_infos'
        ordering = ['id']