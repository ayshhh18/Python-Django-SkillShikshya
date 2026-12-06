from django.test import TestCase

from .models import Record


class SoftDeleteTests(TestCase):
    def test_instance_and_bulk_delete_can_be_restored(self):
        first = Record.objects.create(title='Instance')
        second = Record.objects.create(title='Bulk')
        self.assertEqual(first.delete()[0], 1)
        self.assertIsNotNone(first.deleted_at)
        self.assertEqual(Record.objects.filter(pk=second.pk).delete()[0], 1)
        self.assertFalse(Record.objects.exists())
        self.assertEqual(Record.all_objects.count(), 2)
        first.restore()
        self.assertIsNone(first.deleted_at)
        self.assertEqual(Record.objects.get(), first)
        second.hard_delete()
        self.assertEqual(Record.all_objects.count(), 1)
