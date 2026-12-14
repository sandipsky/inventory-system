from django.db import migrations

OPERATIONS = [
    'ViewRole', 'CreateRole', 'EditRole', 'DeleteRole',
    'ViewUser', 'CreateUser', 'EditUser', 'DeleteUser',
]


def seed(apps, schema_editor):
    Operation = apps.get_model('roles', 'Operation')
    for name in OPERATIONS:
        Operation.objects.get_or_create(name=name)


class Migration(migrations.Migration):

    dependencies = [
        ('roles', '0003_role_description'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
