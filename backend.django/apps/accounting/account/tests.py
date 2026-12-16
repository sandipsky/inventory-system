from rest_framework.test import APITestCase

from apps.roles.models import Role
from apps.users.models import User
from .models import Account

URL = '/api/accounting/accounts/'


class AccountApiTests(APITestCase):
    """The seed migration has run, so the system accounts exist."""

    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@example.com', 'pass')
        self.client.force_authenticate(self.admin)

    def account(self, name):
        return Account.objects.get(account_name=name)

    def create(self, **changes):
        data = {'account_code': 'B-001', 'account_name': 'Nabil Bank',
                'account_type': 'Cash & Cash Equivalents', 'parent_id': 0,
                'is_active': True, 'remarks': 'Main business account'}
        data.update(changes)
        return self.client.post(URL, data, format='json')

    def test_seeded_system_accounts(self):
        self.assertEqual(Account.objects.filter(is_system_generated=True, deletable=False).count(), 24)
        self.assertEqual(self.account('Cash').parent, self.account('Cash In Hand'))

    def test_types_are_grouped_by_heading(self):
        body = self.client.get(f'{URL}types/').json()

        self.assertEqual([g['heading'] for g in body], ['Assets', 'Liability', 'Equity', 'Income', 'Expenses'])
        self.assertEqual(body[0]['types'][0], 'Cash & Cash Equivalents')

    def test_parents_lists_active_system_accounts_of_the_type(self):
        response = self.client.get(f'{URL}parents/Cash%20%26%20Cash%20Equivalents/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual([a['name'] for a in response.json()], ['Cash In Hand', 'Cash', 'Petty Cash'])

    def test_create_without_parent(self):
        response = self.create(deletable=False)  # deletable is read-only: ignored

        self.assertEqual(response.status_code, 201, response.data)
        body = response.json()
        self.assertEqual(body['account_type'], 'Cash & Cash Equivalents')
        self.assertEqual(body['parent_id'], 0)
        self.assertIsNone(body['parent_account_name'])
        self.assertTrue(body['deletable'])
        self.assertFalse(body['is_system_generated'])

    def test_create_with_parent_returns_its_name(self):
        response = self.create(parent_id=self.account('Cash In Hand').id)

        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(response.data['parent_account_name'], 'Cash In Hand')

    def test_parent_must_have_the_same_type(self):
        response = self.create(parent_id=self.account('Sales').id)

        self.assertEqual(response.status_code, 400)
        self.assertIn('parent_id', response.data)

    def test_unknown_type_is_rejected(self):
        self.assertEqual(self.create(account_type='Nope').status_code, 400)

    def test_codes_are_unique_but_may_be_blank(self):
        self.create()
        self.assertEqual(self.create(account_name='Other Bank').status_code, 400)

        self.assertEqual(self.create(account_code='', account_name='Bank A').status_code, 201)
        self.assertEqual(self.create(account_code='', account_name='Bank B').status_code, 201)
        self.assertEqual(Account.objects.filter(account_code__isnull=True,
                                                account_name__in=['Bank A', 'Bank B']).count(), 2)

    def test_type_filter_matches_the_whole_name(self):
        names = [a['account_name'] for a in
                 self.client.get(f'{URL}?account_type=payables&page_size=100').data['results']]

        self.assertIn('Trader Payable', names)   # Payables
        self.assertNotIn('Tax Payable', names)   # Other Payables

    def test_system_account_keeps_its_name_but_takes_other_changes(self):
        cash = self.account('Cash')

        renamed = self.client.patch(f'{URL}{cash.id}/', {'account_name': 'Money'}, format='json')
        remarks = self.client.patch(f'{URL}{cash.id}/', {'remarks': 'Till'}, format='json')

        self.assertEqual(renamed.status_code, 400)
        self.assertEqual(remarks.status_code, 200, remarks.data)

    def test_system_account_cannot_be_deleted(self):
        response = self.client.delete(f'{URL}{self.account("Cash").id}/')

        self.assertEqual(response.status_code, 400)
        self.assertTrue(Account.objects.filter(account_name='Cash').exists())

    def test_delete_own_account(self):
        account_id = self.create().data['id']

        self.assertEqual(self.client.delete(f'{URL}{account_id}/').status_code, 204)

    def test_account_with_sub_accounts_cannot_be_deleted(self):
        parent_id = self.create().data['id']
        self.create(account_code='B-002', account_name='Nabil Savings', parent_id=parent_id)

        self.assertEqual(self.client.delete(f'{URL}{parent_id}/').status_code, 409)

    def test_role_without_the_operation_is_refused(self):
        user = User.objects.create_user('clerk', 'clerk@example.com', 'pass',
                                        role=Role.objects.create(name='Clerk'))
        self.client.force_authenticate(user)

        self.assertEqual(self.client.get(f'{URL}types/').status_code, 403)
        self.assertEqual(self.client.get(URL).status_code, 403)
