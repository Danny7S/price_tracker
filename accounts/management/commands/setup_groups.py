from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):

    def handle(self, *args, **options):

        customer, _ = Group.objects.get_or_create(
            name='Customer'
        )

        contributor, _ = Group.objects.get_or_create(
            name='Contributor'
        )

        models = [
            ('catalog', 'product'),
            ('stores', 'store'),
            ('prices', 'storeprice'),
        ]

        category_permission = Permission.objects.get(
            content_type__app_label='catalog',
            content_type__model='category',
            codename='view_category',
        )

        customer_permissions = [category_permission]
        contributor_permissions = [category_permission]

        for app_label, model_name in models:

            permissions = Permission.objects.filter(
                content_type__app_label=app_label,
                content_type__model=model_name,
            )

            customer_permissions.extend(
                permissions.filter(
                    codename=f'view_{model_name}'
                )
            )

            contributor_permissions.extend(
                permissions.filter(
                    codename__in=[
                        f'view_{model_name}',
                        f'add_{model_name}',
                        f'change_{model_name}',
                        f'delete_{model_name}',
                    ]
                )
            )

        alert_permissions = Permission.objects.filter(
            content_type__app_label='alerts',
            content_type__model='pricealert',
        )
        customer_permissions.extend(alert_permissions)
        contributor_permissions.extend(alert_permissions)

        customer.permissions.set(customer_permissions)
        contributor.permissions.set(contributor_permissions)

        self.stdout.write(
            self.style.SUCCESS('Groups configured successfully.')
        )