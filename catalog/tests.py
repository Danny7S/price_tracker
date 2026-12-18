from django.test import TestCase
from io import StringIO
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from catalog.models import Product, Category
from catalog.forms import ProductForm
# Create your tests here.


User = get_user_model()


class CatalogTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        call_command('setup_groups', stdout=StringIO())

        cls.owner = User.objects.create_user(
            username='userovTest',
            email='test@userov.com',
            first_name='Test',
            last_name='Userov',
            city='Peturch',
            password='FileElena123!',
        )

        cls.customer = User.objects.create_user(
            username='userovCustomer',
            email='customer@userov.com',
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

        contributor = Group.objects.get(name='Contributor')

        cls.owner.groups.add(contributor)
        cls.other_user.groups.add(contributor)

        cls.customer.groups.add(
            Group.objects.get(name='Customer')
        )

        cls.category = Category.objects.create(
            name='Млечни продукти',
            slug='dairy-products',
        )

        cls.product = Product.objects.create(
            name='Прясно мляко 3,6%',
            brand='Mlechen Dar',
            description='Прясно краве мляко с масленост 3,6%.',
            owner=cls.owner,
        )

        cls.product.category.add(cls.category)

    def test_public_product_list(self):
        response = self.client.get(reverse('product_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Прясно мляко 3,6%')

    def test_invalid_product_name(self):
        form = ProductForm(data={
            'name': 'AB',
            'category': [self.category.pk],
        })

        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_customer_cannot_create_product(self):
        self.client.force_login(self.customer)

        response = self.client.get(reverse('product_create'))

        self.assertEqual(response.status_code, 403)

    def test_contributor_creates_product(self):
        self.client.force_login(self.owner)

        response = self.client.post(reverse('product_create'), {
            'name': 'Кисело мляко 4%',
            'brand': 'Mlechen Dar',
            'description': 'Българско кисело мляко с масленост 4%.',
            'category': [self.category.pk],
        })

        self.assertEqual(response.status_code, 302)

        product = Product.objects.get(name='Кисело мляко 4%')

        self.assertEqual(product.owner, self.owner)

    def test_other_user_cannot_edit_product(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse('product_edit', args=[self.product.pk])
        )

        self.assertEqual(response.status_code, 404)