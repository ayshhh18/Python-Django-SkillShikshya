from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient


class AuthenticationLessonTests(TestCase):
    def test_session_login_and_create_own_profile(self):
        client = APIClient(enforce_csrf_checks=True)
        credentials = {'username': 'lesson-student', 'password': 'Course-demo-test_42'}
        response = client.post(reverse('create_user'), credentials, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.json())
        user = get_user_model().objects.get(username=credentials['username'])
        self.assertTrue(user.check_password(credentials['password']))

        login = reverse('login')
        self.assertEqual(client.post(login, credentials, format='json').status_code, 403)
        client.get(reverse('greeting'))
        csrf = client.cookies['csrftoken'].value
        failed = client.post(
            login, {**credentials, 'password': 'incorrect'}, format='json', HTTP_X_CSRFTOKEN=csrf
        )
        self.assertEqual(failed.status_code, 401)
        response = client.post(login, credentials, format='json', HTTP_X_CSRFTOKEN=csrf)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(client.session['_auth_user_id'], str(user.pk))

        csrf = client.cookies['csrftoken'].value
        profile = reverse('create_profile')
        response = client.post(
            profile, {'bio': 'Learning Django'}, format='json', HTTP_X_CSRFTOKEN=csrf
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['user'], user.pk)
        self.assertEqual(client.post(profile, {}, format='json', HTTP_X_CSRFTOKEN=csrf).status_code, 409)
