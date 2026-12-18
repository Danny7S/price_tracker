from django.test import TestCase
from decimal import Decimal
from io import StringIO
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.urls import reverse
from rest_framework.test import APITestCase
from catalog.models import Product, Category
from alerts.models import PriceAlert
# Create your tests here.


User = get_user_model()


class APITests(APITestCase):

    @classmethod
    def setUpTestData(cls):
        call_command('setup_groups', stdout=StringIO())

        cls.user = User.objects.create_user(
            username='userovTest',
            email='test@userov.com',
            first_name='Test',
            last_name='Userov',
            city='Peturch',
            password='FileElena123!',
        )

        cls.other_user = User.objects.create_user(
            username='userovOther',
            email='other@userov.com',
            first_name='Test',
            last_name='Userov',
            city='Peturch',
            password='FileElena123!',
        )

        cls.no_permission_user = User.objects.create_user(
            username='userovGuest',
            email='guest@userov.com',
            first_name='Test',
            last_name='Userov',
            city='Peturch',
            password='FileElena123!',
        )

        group = Group.objects.get(name='Customer')

        cls.user.groups.add(group)
        cls.other_user.groups.add(group)

        cls.category = Category.objects.create(
            name='Млечни продукти',
            slug='dairy-products',
        )

        cls.product = Product.objects.create(
            name='Прясно мляко 3,6%',
            brand='Mlechen Dar',
            description='Прясно краве мляко с масленост 3,6%.',
        )

        cls.product.category.add(cls.category)

        cls.alert = PriceAlert.objects.create(
            owner=cls.user,
            product=cls.product,
            target_price=Decimal('2.00'),
        )

        cls.other_alert = PriceAlert.objects.create(
            owner=cls.other_user,
            product=cls.product,
            target_price=Decimal('2.50'),
        )

    def test_products_api_is_public(self):
        response = self.client.get(reverse('api_products'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data[0]['name'],
            'Прясно мляко 3,6%',
        )

    def test_alerts_api_requires_authentication(self):
        response = self.client.get(reverse('api_alerts'))

        self.assertIn(response.status_code, [401, 403])

    def test_alerts_api_requires_permission(self):
        self.client.force_authenticate(
            user=self.no_permission_user
        )

        response = self.client.get(reverse('api_alerts'))

        self.assertEqual(response.status_code, 403)

    def test_api_returns_only_own_alerts(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(reverse('api_alerts'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['id'], self.alert.pk)

    def test_products_api_is_read_only(self):
        response = self.client.post(reverse('api_products'), {
            'name': 'Кисело мляко 4%',
        })

        self.assertEqual(response.status_code, 405)