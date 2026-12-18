from django.test import TestCase
from decimal import Decimal
from io import StringIO
from asgiref.sync import async_to_sync
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from alerts.models import PriceAlert
from alerts.forms import PriceAlertForm
from alerts.tasks import check_price_alerts
from catalog.models import Product, Category
from prices.models import StorePrice
from stores.models import Store
# Create your tests here.


User = get_user_model()


class PriceAlertTests(TestCase):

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

        cls.store = Store.objects.create(
            name='Mlechen Dar Shop',
        )

        cls.alert = PriceAlert.objects.create(
            owner=cls.user,
            product=cls.product,
            target_price=Decimal('2.00'),
        )

    def test_invalid_target_price(self):
        form = PriceAlertForm(data={
            'product': self.product.pk,
            'target_price': '0',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('target_price', form.errors)

    def test_alert_triggers_at_target_price(self):
        StorePrice.objects.create(
            product=self.product,
            store=self.store,
            price=Decimal('2.00'),
        )

        async_to_sync(check_price_alerts)()

        self.alert.refresh_from_db()

        self.assertTrue(self.alert.is_triggered)

    def test_alert_does_not_trigger_at_higher_price(self):
        StorePrice.objects.create(
            product=self.product,
            store=self.store,
            price=Decimal('2.50'),
        )

        async_to_sync(check_price_alerts)()

        self.alert.refresh_from_db()

        self.assertFalse(self.alert.is_triggered)

    def test_alert_without_prices(self):
        async_to_sync(check_price_alerts)()

        self.alert.refresh_from_db()

        self.assertFalse(self.alert.is_triggered)

    def test_other_user_cannot_edit_alert(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse('alert_edit', args=[self.alert.pk])
        )

        self.assertEqual(response.status_code, 404)