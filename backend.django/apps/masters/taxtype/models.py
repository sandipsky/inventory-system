from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# Create your models here.
class TaxType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    # A percent, e.g. 13.00
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0,
                                   validators=[MinValueValidator(0), MaxValueValidator(100)])
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'tax_types'
        ordering = ['id']
