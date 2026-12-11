from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from generic.models import Book


class Command(BaseCommand):
    help = 'Create 100 pagination practice books without editing existing books.'

    @transaction.atomic
    def handle(self, *args, **options):
        genres = ('tech', 'fiction', 'history', 'science')
        created_count = 0
        for number in range(1, 101):
            genre = genres[(number - 1) % len(genres)]
            topic = 'Python' if genre == 'tech' else genre.title()
            _, created = Book.objects.get_or_create(
                title=f'Pagination Practice {number:03d} - {topic}',
                defaults={
                    'pages': 100 + number,
                    'genre': genre,
                    'price': Decimal(100 + 10 * number),
                },
            )
            created_count += int(created)
        self.stdout.write(self.style.SUCCESS(
            f'Created {created_count} practice books. Existing books were kept.'
        ))
