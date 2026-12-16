from django.db import models


class AccountType(models.Model):
    """A fixed list, seeded by migration: e.g. 'Payables' under the heading 'Liability'."""
    heading = models.CharField(max_length=100)
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'account_types'
        ordering = ['id']


class Account(models.Model):
    """One account of the chart of accounts."""
    account_code = models.CharField(max_length=50, unique=True, null=True, blank=True,
                                    error_messages={'unique': 'Duplicate account code'})
    account_name = models.CharField(max_length=100)
    account_type = models.ForeignKey(AccountType, on_delete=models.PROTECT, related_name='accounts')
    # PROTECT: an account with sub-accounts can't be deleted
    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True,
                               related_name='children')
    is_active = models.BooleanField(default=True)
    # Seeded accounts (Cash, Sales, VAT Purchase, ...) that purchases and sales post to
    is_system_generated = models.BooleanField(default=False)
    deletable = models.BooleanField(default=True)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return self.account_name

    class Meta:
        db_table = 'accounts'
        ordering = ['id']
