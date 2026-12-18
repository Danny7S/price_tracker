from django.test import TestCase
from io import StringIO
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from accounts.forms import CustomUserEditForm
# Create your tests here.


User = get_user_model()


class AccountsTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        call_command('setup_groups', stdout=StringIO())

        cls.user = User.objects.create_user(
            username='userovTestLogin',
            email='login@userov.com',
            first_name='Test',
            last_name='Userov',
            city='Peturch',
            password='FileElena123!',
        )

    def test_registration(self):
        response = self.client.post(reverse('register'), {
            'username': 'userovTest',
            'email': 'test@userov.com',
            'first_name': 'Test',
            'last_name': 'Userov',
            'city': 'Peturch',
            'password1': 'FileElena123!',
            'password2': 'FileElena123!',
        })

        self.assertEqual(response.status_code, 302)

        user = User.objects.get(username='userovTest')

        self.assertTrue(
            user.groups.filter(name='Customer').exists()
        )

        self.assertTrue(user.check_password('FileElena123!'))

    def test_successful_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'userovTestLogin',
            'password': 'FileElena123!',
        })

        self.assertEqual(response.status_code, 302)

    def test_invalid_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'userovTestLogin',
            'password': 'wrongpassword',
        })

        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_profile_requires_login(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 302)

    def test_username_is_disabled(self):
        form = CustomUserEditForm(instance=self.user)

        self.assertTrue(form.fields['username'].disabled)