from django.db import migrations

# The fixed list of permissions. For a new module, add another migration like this one.
OPERATIONS = ['ViewUnit', 'CreateUnit', 'EditUnit', 'DeleteUnit']


def seed(apps, schema_editor):
    Operation = apps.get_model('roles', 'Operation')
    for name in OPERATIONS:
        Operation.objects.get_or_create(name=name)


class Migration(migrations.Migration):

    dependencies = [
        ('roles', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
