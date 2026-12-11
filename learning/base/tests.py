from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.core.cache import cache
from django.urls import reverse
from rest_framework.response import Response
from rest_framework.test import APIClient, APIRequestFactory
from rest_framework.views import APIView

from .models import Author, Genre, Record
from .views import AuthorRateThrottle, AuthorViewSet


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


class AuthorClassworkTests(TestCase):
    password = 'Practice-only-Study42!'

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        users = User.objects
        self.alice = users.create_user(username='alice', password=self.password)
        self.bob = users.create_user(username='bob', password=self.password)
        self.url = reverse('author-list')

    def token_pair(self, username):
        response = self.client.post(reverse('token_obtain_pair'), {
            'username': username, 'password': self.password,
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        return response.json()

    def test_status_predictions(self):
        client = APIClient()
        self.assertEqual(client.get(self.url).status_code, 200)
        self.assertEqual(client.post(self.url, {'name': 'A'}, format='json').status_code, 401)
        client.credentials(HTTP_AUTHORIZATION='Bearer invalid-token')
        self.assertEqual(client.post(self.url, {'name': 'A'}, format='json').status_code, 401)
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token_pair('alice')['access'])
        self.assertEqual(client.delete(self.url).status_code, 405)
        self.assertEqual(client.post(self.url, {}, format='json').status_code, 400)
        self.assertEqual(client.get(self.url, HTTP_ACCEPT='application/xml').status_code, 406)
        malformed = client.post(self.url, '{broken', content_type='application/json')
        self.assertEqual(malformed.status_code, 400)
        self.assertIn('errors', malformed.json())

    def test_owner_is_set_by_server_and_only_owner_can_delete(self):
        pair = self.token_pair('alice')
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + pair['access'])
        created = client.post(self.url, {'name': 'Maya', 'created_by': 'bob'}, format='json')
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.json()['created_by'], 'alice')
        detail = reverse('author-detail', args=[created.json()['id']])
        self.assertEqual(APIClient().get(detail).status_code, 200)
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token_pair('bob')['access'])
        self.assertEqual(client.delete(detail).status_code, 403)
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + pair['access'])
        self.assertEqual(client.delete(detail).status_code, 204)
        self.assertEqual(APIClient().get(detail).status_code, 404)

    def test_refresh_issues_access_and_refresh_token_cannot_authorize(self):
        pair = self.token_pair('alice')
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + pair['refresh'])
        self.assertEqual(client.post(self.url, {'name': 'A'}, format='json').status_code, 401)
        client.credentials()
        refresh = reverse('token_refresh')
        response = client.post(refresh, {'refresh': pair['refresh']}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.json()), {'access'})
        self.assertEqual(client.post(refresh, {'refresh': pair['refresh']}, format='json').status_code, 200)
        client.credentials(HTTP_AUTHORIZATION='Bearer ' + response.json()['access'])
        self.assertEqual(client.post(self.url, {'name': 'A'}, format='json').status_code, 201)

    def test_rotation_returns_a_replacement_refresh_token(self):
        pair = self.token_pair('alice')
        with patch('rest_framework_simplejwt.serializers.api_settings.ROTATE_REFRESH_TOKENS', True):
            response = APIClient().post(
                reverse('token_refresh'), {'refresh': pair['refresh']}, format='json'
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.json()), {'access', 'refresh'})
        self.assertNotEqual(response.json()['refresh'], pair['refresh'])

    def test_reserved_name_and_throttle(self):
        client = APIClient()
        client.force_authenticate(self.alice)
        result = client.post(self.url, {'name': ' AdMiN '}, format='json')
        self.assertEqual(result.status_code, 400)
        self.assertIn('name', result.json()['errors'])
        cache.clear()
        with patch.object(AuthorRateThrottle, 'rate', '1/minute'):
            self.assertEqual(client.get(self.url).status_code, 200)
            self.assertEqual(client.get(self.url).status_code, 429)

    def test_paginated_list_uses_one_count_and_one_data_query(self):
        Author.objects.create(name='A', created_by=self.alice)
        Author.objects.create(name='B', created_by=self.bob)
        request = APIRequestFactory().get(self.url, HTTP_ACCEPT='application/json')
        with self.assertNumQueries(2):
            response = AuthorViewSet.as_view({'get': 'list'})(request)
            response.render()
        self.assertEqual([row['name'] for row in response.data['results']], ['A', 'B'])


    def test_router_owner_update_and_feature(self):
        client = APIClient()
        author = Author.objects.create(name='Original', created_by=self.alice)
        detail = reverse('author-detail', args=[author.pk])
        feature = reverse('author-feature', args=[author.pk])
        self.assertIn('authors', client.get(reverse('api-root')).json())
        self.assertEqual(client.get(detail).json()['created_by'], 'alice')
        self.assertEqual(client.post(feature).status_code, 401)
        client.force_authenticate(self.bob)
        self.assertEqual(client.patch(detail, {'name': 'Wrong'}, format='json').status_code, 403)
        self.assertEqual(client.post(feature).status_code, 403)
        client.force_authenticate(self.alice)
        updated = client.patch(detail, {'name': 'Updated', 'featured': True}, format='json')
        self.assertEqual(updated.status_code, 200)
        self.assertFalse(updated.json()['featured'])
        self.assertTrue(client.post(feature).json()['featured'])
        author.refresh_from_db()
        self.assertEqual(author.name, 'Updated')
        self.assertTrue(author.featured)

    def test_my_authors_search_pagination_and_read_only_genres(self):
        client = APIClient()
        Author.objects.bulk_create([Author(name=f'River {i}', created_by=self.alice) for i in range(11)])
        Author.objects.create(name='Forest', created_by=self.bob)
        mine = reverse('my-author-list')
        self.assertEqual(client.get(mine).status_code, 401)
        client.force_authenticate(self.bob)
        result = client.get(mine).json()
        self.assertEqual(result['count'], 1)
        self.assertEqual(result['results'][0]['name'], 'Forest')
        filtered = client.get(self.url, {'search': 'River'}).json()
        self.assertEqual(filtered['count'], 11)
        self.assertEqual(len(filtered['results']), 10)
        self.assertEqual(set(filtered['results'][0]), {'id', 'name'})
        self.assertTrue(filtered['next'])
        Genre.objects.create(name='Mystery')
        genres = reverse('genre-list')
        self.assertEqual(client.get(genres).json()['results'][0]['name'], 'Mystery')
        self.assertEqual(client.post(genres, {'name': 'Adventure'}, format='json').status_code, 405)


class RequestPipelineHomeworkTests(TestCase):
    def test_as_view_instances_json_put_and_content_negotiation(self):
        instances = []

        class Probe(APIView):
            def put(self, request):
                instances.append(self)
                return Response({'drf': request.data, 'django_post': request._request.POST.dict()})

        callback = Probe.as_view()
        factory = APIRequestFactory()
        for accept, content_type in (
            ('application/json', 'application/json'),
            ('text/html', 'text/html'),
        ):
            request = factory.put('/probe/', {'name': 'Maya'}, format='json', HTTP_ACCEPT=accept)
            response = callback(request)
            self.assertEqual(response.data, {'drf': {'name': 'Maya'}, 'django_post': {}})
            self.assertEqual(response.accepted_renderer.media_type, content_type)
        self.assertIsNot(instances[0], instances[1])
