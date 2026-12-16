import asyncio

from django.core.management.base import BaseCommand

from alerts.tasks import check_price_alerts


class Command(BaseCommand):
    help = 'Check price alerts asynchronously'

    def add_arguments(self, parser):
        parser.add_argument(
            '--watch',
            action='store_true',
        )

    def handle(self, *args, **options):
        try:
            asyncio.run(
                self.run_worker(options['watch'])
            )
        except KeyboardInterrupt:
            self.stdout.write('Worker stopped.')

    async def run_worker(self, watch):
        while True:
            updated = await check_price_alerts()

            self.stdout.write(
                self.style.SUCCESS(
                    f'{updated} alerts triggered.'
                )
            )

            if not watch:
                break

            await asyncio.sleep(60)