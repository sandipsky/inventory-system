from django.db import migrations

OPERATIONS = [
    'ViewProduct', 'CreateProduct', 'EditProduct', 'DeleteProduct',
]


def seed(apps, schema_editor):
    Operation = apps.get_model('roles', 'Operation')
    for name in OPERATIONS:
        Operation.objects.get_or_create(name=name)


class Migration(migrations.Migration):

    dependencies = [
        ('roles', '0005_seed_master_operations'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
