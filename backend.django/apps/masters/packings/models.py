from django.db import models

# Create your models here.
class Packing(models.Model):
    name = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'packings'
        ordering = ['id']
