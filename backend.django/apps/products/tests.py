from rest_framework.test import APITestCase

from apps.masters.category.models import Category
from apps.masters.taxtype.models import TaxType
from apps.masters.units.models import Unit
from apps.roles.models import Operation, Role
from apps.users.models import User
from .models import Product


class ProductApiTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@example.com', 'pass')
        self.client.force_authenticate(self.admin)
        self.unit = Unit.objects.create(name='Pcs')
        self.category = Category.objects.create(name='Beverages')
        self.tax = TaxType.objects.create(name='VAT 13%', tax_rate=13)

    def payload(self, **changes):
        data = {
            'name': 'Coca-Cola 500ml', 'code': 'BEV-001',
            'cost_price': 40, 'selling_price': 50, 'mrp': 55,
            'unit_id': self.unit.id, 'category_id': self.category.id, 'tax_type_id': self.tax.id,
            'purchasable': True, 'sellable': True,
            'bonus_infos': [{'min_quantity': 24, 'bonus_quantity': 1}],
        }
        data.update(changes)
        return data

    def test_create_returns_names_types_and_bonuses(self):
        response = self.client.post('/api/products/', self.payload(), format='json')

        self.assertEqual(response.status_code, 201, response.data)
        body = response.json()
        self.assertEqual(body['unit_name'], 'Pcs')
        self.assertEqual(body['category_name'], 'Beverages')
        self.assertIsNone(body['packing_id'])
        self.assertIsNone(body['packing_name'])
        self.assertEqual(body['tax_rate'], 13.0)
        self.assertEqual(body['cost_price'], 40.0)  # a number, not "40.00"
        self.assertEqual(body['product_types'], ['Purchasable', 'Sellable'])
        self.assertEqual(len(body['bonus_infos']), 1)
        self.assertEqual(body['bonus_infos'][0]['min_quantity'], 24.0)

    def test_unit_is_required(self):
        response = self.client.post('/api/products/', self.payload(unit_id=None), format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('unit_id', response.data)

    def test_without_tax_type_rate_is_zero(self):
        response = self.client.post('/api/products/', self.payload(tax_type_id=None), format='json')
        self.assertEqual(response.json()['tax_rate'], 0)

    def test_update_replaces_bonus_list(self):
        product_id = self.client.post('/api/products/', self.payload(), format='json').data['id']

        response = self.client.put(f'/api/products/{product_id}/', self.payload(
            name='Coke 500ml',
            bonus_infos=[{'min_quantity': 12, 'bonus_quantity': 1}, {'min_quantity': 48, 'bonus_quantity': 3}],
        ), format='json')

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(response.data['name'], 'Coke 500ml')
        self.assertEqual([b['min_quantity'] for b in response.json()['bonus_infos']], [12.0, 48.0])

    def test_patch_without_bonus_list_keeps_it(self):
        product_id = self.client.post('/api/products/', self.payload(), format='json').data['id']

        response = self.client.patch(f'/api/products/{product_id}/', {'mrp': 60}, format='json')

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data['bonus_infos']), 1)

    def test_list_search_and_filter(self):
        self.client.post('/api/products/', self.payload(), format='json')
        self.client.post('/api/products/', self.payload(name='Pepsi 500ml', code='BEV-002',
                                                        is_active=False), format='json')

        self.assertEqual(self.client.get('/api/products/?search=coca').data['count'], 1)
        self.assertEqual(self.client.get('/api/products/?is_active=false').data['count'], 1)

    def test_delete_removes_product_and_bonuses(self):
        product_id = self.client.post('/api/products/', self.payload(), format='json').data['id']

        self.assertEqual(self.client.delete(f'/api/products/{product_id}/').status_code, 204)
        self.assertFalse(Product.objects.exists())

    def test_deleting_a_unit_in_use_is_409(self):
        self.client.post('/api/products/', self.payload(), format='json')

        response = self.client.delete(f'/api/masters/units/{self.unit.id}/')

        self.assertEqual(response.status_code, 409)
        self.assertTrue(Unit.objects.filter(id=self.unit.id).exists())

    def test_role_needs_the_operation(self):
        role = Role.objects.create(name='Viewer')
        role.operations.add(Operation.objects.get(name='ViewProduct'))
        viewer = User.objects.create_user('viewer', 'viewer@example.com', 'pass', role=role)
        self.client.force_authenticate(viewer)

        self.assertEqual(self.client.get('/api/products/').status_code, 200)
        self.assertEqual(self.client.post('/api/products/', self.payload(), format='json').status_code, 403)
