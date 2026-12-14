from django.db import models


class Operation(models.Model):
    """One permission, e.g. 'ViewUnit'. The list is seeded by migrations."""
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'operations'
        ordering = ['id']


class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    operations = models.ManyToManyField(Operation, blank=True, db_table='role_operations')

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'roles'
        ordering = ['id']
