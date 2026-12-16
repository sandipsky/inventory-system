from django.db import migrations

OPERATIONS = [
    'ViewAccountMaster', 'CreateAccountMaster', 'EditAccountMaster', 'DeleteAccountMaster',
]


def seed(apps, schema_editor):
    Operation = apps.get_model('roles', 'Operation')
    for name in OPERATIONS:
        Operation.objects.get_or_create(name=name)


class Migration(migrations.Migration):

    dependencies = [
        ('roles', '0006_seed_product_operations'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
