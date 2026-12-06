from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Organization


class OrganizationAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.organization = Organization.objects.create(
            name='SkillShikshya', description='A training organization'
        )
        self.list_url = reverse('organization_list')
        self.detail_url = reverse('organization_detail', args=[self.organization.pk])

    def test_post_creates_database_record(self):
        response = self.client.post(self.list_url, {
            'name': 'New organization', 'description': 'New description',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        saved = Organization.objects.get(pk=response.json()['organization_id'])
        self.assertEqual(saved.name, 'New organization')

    def test_get_lists_organizations(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['organizations'][0]['id'], self.organization.pk)

    def test_get_one_organization(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['name'], 'SkillShikshya')

    def test_put_updates_both_fields_in_database(self):
        response = self.client.put(self.detail_url, {
            'name': 'Updated', 'description': 'Updated description',
        }, format='json')
        self.assertEqual(response.status_code, 200)
        self.organization.refresh_from_db()
        self.assertEqual(self.organization.name, 'Updated')
        self.assertEqual(self.organization.description, 'Updated description')

    def test_patch_preserves_unspecified_fields(self):
        response = self.client.patch(self.detail_url, {'name': 'New name'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.organization.refresh_from_db()
        self.assertEqual(self.organization.name, 'New name')
        self.assertEqual(self.organization.description, 'A training organization')

    def test_search_matches_part_of_name_without_case_sensitivity(self):
        response = self.client.get(reverse('organization_search'), {'name': 'SKILL'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()['organizations']), 1)
        response = self.client.get(reverse('organization_search'), {'name': 'missing'})
        self.assertEqual(response.json()['organizations'], [])

    def test_count_matches_database(self):
        response = self.client.get(reverse('organization_count'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['count'], 1)

    def test_latest_uses_creation_time_not_update_time(self):
        newer = Organization.objects.create(name='Newer', description='New record')
        Organization.objects.filter(pk=self.organization.pk).update(
            created_at=timezone.now() - timedelta(days=2)
        )
        self.organization.name = 'Old record updated now'
        self.organization.save()
        response = self.client.get(reverse('organization_latest'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['id'], newer.pk)

    def test_today_excludes_older_records(self):
        older = Organization.objects.create(name='Yesterday', description='Old record')
        Organization.objects.filter(pk=older.pk).update(
            created_at=timezone.now() - timedelta(days=2)
        )
        response = self.client.get(reverse('organization_today'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['date'], timezone.localdate().isoformat())
        self.assertEqual(
            [org['id'] for org in response.json()['organizations']],
            [self.organization.pk],
        )

    def test_delete_removes_only_requested_record_and_has_no_body(self):
        other = Organization.objects.create(name='Keep this', description='Keep this')
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b'')
        self.assertFalse(Organization.objects.filter(pk=self.organization.pk).exists())
        self.assertTrue(Organization.objects.filter(pk=other.pk).exists())
        self.assertEqual(self.client.get(self.detail_url).status_code, 404)

    def test_missing_record_returns_404_for_all_detail_methods(self):
        url = reverse('organization_detail', args=[999999])
        for method in ('get', 'put', 'patch', 'delete'):
            with self.subTest(method=method):
                self.assertEqual(getattr(self.client, method)(url).status_code, 404)

    def test_invalid_create_does_not_write_to_database(self):
        for data in ({}, {'name': 'Only name'}, {'name': ' ', 'description': 'x'},
                     {'name': 123, 'description': 'x'},
                     {'name': 'x' * 101, 'description': 'x'},
                     {'name': 'Valid', 'description': None}, []):
            with self.subTest(data=data):
                response = self.client.post(self.list_url, data, format='json')
                self.assertEqual(response.status_code, 400)
        self.assertEqual(Organization.objects.count(), 1)

    def test_invalid_update_preserves_saved_values(self):
        for method, data in (('put', {'name': 'Missing description'}),
                             ('patch', {}), ('patch', {'description': ''}),
                             ('patch', {'name': 'x' * 101})):
            with self.subTest(method=method, data=data):
                response = getattr(self.client, method)(self.detail_url, data, format='json')
                self.assertEqual(response.status_code, 400)
        self.organization.refresh_from_db()
        self.assertEqual(self.organization.name, 'SkillShikshya')
        self.assertEqual(self.organization.description, 'A training organization')

    def test_empty_database_responses(self):
        Organization.objects.all().delete()
        self.assertEqual(self.client.get(self.list_url).json()['organizations'], [])
        self.assertEqual(self.client.get(reverse('organization_count')).json()['count'], 0)
        self.assertEqual(self.client.get(reverse('organization_latest')).status_code, 404)
        self.assertEqual(self.client.get(reverse('organization_today')).json()['organizations'], [])

    def test_search_requires_name(self):
        self.assertEqual(self.client.get(reverse('organization_search')).status_code, 400)

    def test_unsupported_method_returns_405(self):
        self.assertEqual(self.client.delete(self.list_url).status_code, 405)

    def test_malformed_json_returns_400(self):
        response = self.client.post(self.list_url, '{broken', content_type='application/json')
        self.assertEqual(response.status_code, 400)


class CourseAndInstructorAPITests(TestCase):
    def test_course_validation_and_relationship(self):
        client = APIClient()
        organization = Organization.objects.create(name='Training', description='Classes')
        instructor = client.post(reverse('instructor_list'), {
            'name': 'Course Instructor', 'email': 'teacher@example.com',
            'organization': organization.pk,
        }, format='json')
        self.assertEqual(instructor.status_code, 201)
        instructor_id = instructor.json()['id']

        courses = reverse('course_list')
        data = {
            'title': 'Django', 'description': 'REST APIs', 'duration_weeks': 4,
            'fee': '100.00', 'start_date': '2027-01-10', 'instructor': instructor_id,
        }
        for field, value in (('start_date', 'invalid'), ('fee', 'invalid'),
                             ('duration_weeks', -1), ('instructor', 999999)):
            with self.subTest(field=field):
                self.assertEqual(client.post(courses, {**data, field: value}, format='json').status_code, 400)
        self.assertEqual(client.get(courses).json()['courses'], [])

        course = client.post(courses, data, format='json')
        self.assertEqual(course.status_code, 201)
        detail = reverse('course_detail', args=[course.json()['course_id']])
        self.assertEqual(client.get(detail).json()['instructor'], instructor_id)
        nested = client.get(reverse('organization_detail_view', args=[organization.pk]))
        self.assertEqual(nested.json()['instructors'][0]['id'], instructor_id)
        self.assertEqual(client.delete(reverse('instructor_detail', args=[instructor_id])).status_code, 204)
        self.assertIsNone(client.get(detail).json()['instructor'])
