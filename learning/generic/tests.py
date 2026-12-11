from django.contrib.auth.models import User
from django.test import TestCase
from django.core.management import call_command
from io import StringIO
from rest_framework.test import APIClient

from base.models import Author, Record
from .models import Book, Customer, Doctor, Patient


class GenericLessonTests(TestCase):
    def setUp(self):
        users = User.objects
        self.admin = users.create_superuser('lesson-admin', email='', password='Admin-study_test42!')
        self.other = users.create_user('ordinary')
        self.api_client = APIClient()

    def create_doctor(self, username):
        self.api_client.force_authenticate(self.admin)
        response = self.api_client.post('/generic/doctors/', {
            'name': username, 'email': f'{username}@example.com',
            'specialization': 'General practice',
            'account': {'username': username, 'password': 'Doctor-study_test42!'},
        }, format='json')
        self.assertEqual(response.status_code, 201, response.json())
        self.assertNotIn('account', response.json())
        return Doctor.objects.get(pk=response.json()['id'])

    def test_doctor_jwt_and_patient_scope(self):
        first = self.create_doctor('first-doctor')
        second = self.create_doctor('second-doctor')
        self.api_client.force_authenticate(user=None)
        tokens = self.api_client.post('/auth/jwt/login/', {
            'username': first.user.username, 'password': 'Doctor-study_test42!',
        }, format='json')
        self.assertEqual(tokens.status_code, 200)
        self.api_client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens.json()['access'])
        patient = {'name': 'Demo Patient', 'age': 20, 'gender': 'Other', 'email': 'patient@example.com'}
        forbidden = self.api_client.post('/generic/patients/', {**patient, 'doctor': second.pk}, format='json')
        self.assertEqual(forbidden.status_code, 403)
        created = self.api_client.post('/generic/patients/', patient, format='json')
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.json()['doctor'], first.pk)
        self.assertEqual(len(self.api_client.get('/generic/patients/').json()['results']), 1)
        self.api_client.force_authenticate(second.user)
        self.assertEqual(self.api_client.get('/generic/patients/').json()['results'], [])
        self.api_client.force_authenticate(self.other)
        self.assertEqual(self.api_client.post('/generic/patients/', patient, format='json').status_code, 403)

    def test_orders_use_dynamic_serializers_and_query_filters(self):
        self.api_client.force_authenticate(self.other)
        customers = '/generic/customers/'
        customer = self.api_client.post(customers, {'name': 'Demo', 'email': 'demo@example.com'}, format='json')
        self.assertEqual(customer.status_code, 201)
        pk = customer.json()['id']
        orders = '/generic/orders/'
        order = self.api_client.post(orders, {'customer': pk, 'total_amount': '12.00'}, format='json')
        self.assertEqual(order.status_code, 201)
        self.assertEqual(order.json()['customer'], pk)
        result = self.api_client.get(orders, {'customer': pk})
        self.assertEqual(result.json()['results'][0]['customer']['id'], pk)
        self.assertEqual(self.api_client.get(orders, {'customer': 'invalid'}).status_code, 400)
        self.assertEqual(self.api_client.delete(f'{customers}{pk}/').status_code, 204)
        self.assertEqual(self.api_client.get(orders).json()['results'], [])

    def test_global_page_size_and_author_override(self):
        Customer.objects.bulk_create([
            Customer(name=f'Customer {i}', email=f'customer{i}@example.com') for i in range(101)
        ])
        Patient.objects.bulk_create([
            Patient(name=f'Patient {i}', age=20, gender='Other', email=f'patient{i}@example.com')
            for i in range(101)
        ])
        Book.objects.bulk_create([Book(title=f'Book {i}', pages=120) for i in range(101)])
        Author.objects.bulk_create([
            Author(name=f'Author {i}', created_by=self.admin) for i in range(101)
        ])
        self.api_client.force_authenticate(self.admin)
        for url, size in (
            ('/generic/patients/', 10),
            ('/generic/customers/', 100),
            ('/generic/books/', 100),
            ('/api/authors/', 10),
        ):
            with self.subTest(url=url):
                response = self.api_client.get(url)
                self.assertEqual(response.status_code, 200)
                first = response.json()
                self.assertEqual(first['count'], 101)
                self.assertEqual(len(first['results']), size)
                self.assertIsNotNone(first['next'])
                params = {'page': 2} if url == '/api/authors/' else {'offset': size}
                response = self.api_client.get(url, params)
                self.assertEqual(response.status_code, 200)
                second = response.json()
                self.assertEqual(len(second['results']), min(size, 101 - size))
                self.assertIsNotNone(second['previous'])
                if size == 100:
                    self.assertIsNone(second['next'])
                self.assertNotEqual(first['results'][-1]['id'], second['results'][0]['id'])

    def test_record_delete_hides_the_row(self):
        self.api_client.force_authenticate(self.other)
        result = self.api_client.post('/base/records/', {'title': 'Practice'}, format='json')
        self.assertEqual(result.status_code, 201)
        pk = result.json()['id']
        detail = f'/base/records/{pk}/'
        self.assertEqual(self.api_client.delete(detail).status_code, 204)
        self.assertEqual(self.api_client.get(detail).status_code, 404)
        self.assertTrue(Record.all_objects.get(pk=pk).is_deleted)



class BookPaginationLessonTests(TestCase):
    def setUp(self):
        self.api_client = APIClient()
        self.user = User.objects.create_user('book-reader')
        self.api_client.force_authenticate(self.user)

    def test_three_styles_and_repeatable_practice_data(self):
        call_command('seed_pagination_books', stdout=StringIO())
        call_command('seed_pagination_books', stdout=StringIO())
        self.assertEqual(Book.objects.count(), 100)
        page = self.api_client.get('/generic/books/page/', {'page': 2, 'page_size': 3})
        self.assertEqual(page.status_code, 200)
        page_data = page.json()
        self.assertEqual(page_data['count'], 100)
        self.assertEqual(len(page_data['results']), 3)
        sliced = self.api_client.get('/generic/books/limit/', {'limit': 3, 'offset': 3}).json()
        self.assertEqual(sliced['results'], page_data['results'])
        self.assertEqual(len(self.api_client.get('/generic/books/page/', {'page_size': 500}).json()['results']), 100)
        self.assertEqual(len(self.api_client.get('/generic/books/limit/', {'limit': 500}).json()['results']), 100)
        cursor = self.api_client.get('/generic/books/cursor/').json()
        self.assertNotIn('count', cursor)
        self.assertEqual(len(cursor['results']), 1)
        next_cursor = self.api_client.get(cursor['next']).json()
        self.assertEqual(len(next_cursor['results']), 1)
        self.assertNotEqual(cursor['results'][0]['id'], next_cursor['results'][0]['id'])

    def test_manual_filters_and_backend_combination(self):
        author = Author.objects.create(name='Python Tutor', created_by=self.user)
        Book.objects.create(title='Basics', pages=100, genre='tech', price=450, author=author)
        Book.objects.create(title='Python Projects', pages=120, genre='tech', price=800)
        Book.objects.create(title='Python Intro', pages=100, genre='tech', price=200)
        Book.objects.create(title='Python Stories', pages=100, genre='fiction', price=600)
        for url in ('/generic/books/genre/function/', '/generic/books/genre/class/'):
            with self.subTest(url=url):
                result = self.api_client.get(url, {'genre': 'tech'})
                self.assertEqual(result.status_code, 200)
                self.assertEqual(result.json()['count'], 3)
                self.assertTrue(all(row['genre'] == 'tech' for row in result.json()['results']))
        result = self.api_client.get('/generic/books/page/', {
            'genre': 'tech', 'search': 'python', 'min_price': 400, 'max_price': 1000,
            'ordering': '-price', 'page': 1,
        })
        self.assertEqual(result.status_code, 200)
        self.assertEqual([row['title'] for row in result.json()['results']], ['Python Projects', 'Basics'])
