from django.db import migrations

OPERATIONS = [
    'ViewCategory', 'CreateCategory', 'EditCategory', 'DeleteCategory',
    'ViewPacking', 'CreatePacking', 'EditPacking', 'DeletePacking',
    'ViewTaxType', 'CreateTaxType', 'EditTaxType', 'DeleteTaxType',
]


def seed(apps, schema_editor):
    Operation = apps.get_model('roles', 'Operation')
    for name in OPERATIONS:
        Operation.objects.get_or_create(name=name)


class Migration(migrations.Migration):

    dependencies = [
        ('roles', '0004_seed_user_role_operations'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
