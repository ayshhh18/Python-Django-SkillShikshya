from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from student_management.models import Department


class LessonCRUDTests(TestCase):
    def test_parent_teacher_and_student_crud(self):
        client = APIClient()
        parent_url = reverse('parent_list')
        self.assertEqual(client.get(parent_url).status_code, 403)
        client.force_authenticate(get_user_model().objects.create_user('student-tester'))
        department = Department.objects.create(name='Computing')

        for resource, data, change in (
            ('parent', {'first_name': 'Alex', 'last_name': 'Doe',
                        'address': 'Kathmandu', 'student_name': 'Jane Doe'}, {'address': 'Patan'}),
            ('teaching', {'name': 'Sam', 'faculty': 'Science', 'shift': 'Day'}, {'shift': 'Evening'}),
            ('student_enrollment', {'name': 'Jane Doe', 'age': 19, 'department': department.pk},
             {'grade': 12}),
        ):
            with self.subTest(resource=resource):
                url = reverse(f'{resource}_list')
                created = client.post(url, data, format='json')
                self.assertEqual(created.status_code, 201)
                pk = created.json()['id']
                self.assertEqual(client.get(url).json()[0]['id'], pk)
                detail = reverse(f'{resource}_detail', args=[pk])
                self.assertEqual(client.patch(detail, change, format='json').status_code, 200)
                key, value = next(iter(change.items()))
                self.assertEqual(client.get(detail).json()[key], value)
                self.assertEqual(client.delete(detail).status_code, 204)
                self.assertEqual(client.get(detail).status_code, 404)
