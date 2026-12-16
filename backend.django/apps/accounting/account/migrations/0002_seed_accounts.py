from django.db import migrations

# (heading, name), as in the Java backend's database.sql
ACCOUNT_TYPES = [
    ('Assets', 'Cash & Cash Equivalents'),
    ('Assets', 'Other Current Assets'),
    ('Assets', 'Receivables'),
    ('Assets', 'Other Receivables'),
    ('Assets', 'Non-Current Assets'),
    ('Liability', 'Other Payables'),
    ('Liability', 'Statutory Payables'),
    ('Liability', 'Secured Loan'),
    ('Liability', 'Unsecured Loan'),
    ('Liability', 'Payables'),
    ('Equity', 'Capital Account'),
    ('Equity', 'Retained Earning'),
    ('Income', 'Direct Income'),
    ('Income', 'Indirect Income'),
    ('Expenses', 'Administrative Expenses'),
    ('Expenses', 'Sales & Marketing Expenses'),
    ('Expenses', 'Other Indirect Expenses'),
    ('Expenses', 'Cost of Goods Sold'),
]

# (code, name, type, parent name): the system accounts purchases, sales and
# payments post to. A parent comes before its children. On a new database they
# get ids 1-24, the same as in the Java backend.
SYSTEM_ACCOUNTS = [
    ('C-000', 'Cash In Hand', 'Cash & Cash Equivalents', None),
    ('S-000', 'Sales', 'Direct Income', None),
    ('C-001', 'Cash', 'Cash & Cash Equivalents', 'Cash In Hand'),
    ('P-001', 'Purchase', 'Cost of Goods Sold', None),
    ('S-001', 'VAT Sales', 'Direct Income', 'Sales'),
    ('C-002', 'Petty Cash', 'Cash & Cash Equivalents', 'Cash In Hand'),
    ('VP-001', 'VAT Purchase', 'Cost of Goods Sold', 'Purchase'),
    ('E-002', 'Printing and Stationary', 'Administrative Expenses', None),
    ('E-003', 'Fuel Expenses', 'Administrative Expenses', None),
    ('VFP-001', 'VAT Free Purchase', 'Cost of Goods Sold', 'Purchase'),
    ('FA-001', 'Fixed Assets', 'Non-Current Assets', None),
    (None, 'Plant and Machinery', 'Non-Current Assets', 'Fixed Assets'),
    (None, 'Debtors', 'Receivables', None),
    ('TP-001', 'Tax Payable', 'Other Payables', None),
    ('T-001', 'Tax', 'Other Payables', 'Tax Payable'),
    ('OE-001', 'Other Expenses', 'Administrative Expenses', None),
    ('A-001', 'Adjustment', 'Administrative Expenses', 'Other Expenses'),
    ('TP-002', 'Trader Payable', 'Payables', None),
    (None, 'In. Direct', 'Indirect Income', None),
    (None, 'Interest', 'Indirect Income', 'In. Direct'),
    (None, 'In. Expenses', 'Other Indirect Expenses', None),
    (None, 'Bank Charge', 'Other Indirect Expenses', 'In. Expenses'),
    (None, 'Trade Receivables', 'Receivables', None),
    (None, 'VAT Free Sales', 'Direct Income', 'Sales'),
]


def seed(apps, schema_editor):
    AccountType = apps.get_model('account', 'AccountType')
    Account = apps.get_model('account', 'Account')

    types = {}
    for heading, name in ACCOUNT_TYPES:
        types[name], _ = AccountType.objects.get_or_create(name=name, defaults={'heading': heading})

    accounts = {}
    for code, name, type_name, parent_name in SYSTEM_ACCOUNTS:
        accounts[name], _ = Account.objects.get_or_create(
            account_name=name,
            is_system_generated=True,
            defaults={
                'account_code': code,
                'account_type': types[type_name],
                'parent': accounts.get(parent_name),
                'deletable': False,
            },
        )


class Migration(migrations.Migration):

    dependencies = [
        ('account', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
