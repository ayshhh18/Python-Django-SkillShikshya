"""Verify ten operations against PostgreSQL using a rolled-back demo record.

Run with: python verify_api_showcase.py
This uses Django's request client, not a running HTTP server or Postman.
PostgreSQL may advance its ID sequence even though the demo changes roll back.
"""

import os

import django


def expect(response, status, label):
    if response.status_code != status:
        raise AssertionError((label, response.status_code, response.content[:300]))
    print(f'{label}: {status} PASS', flush=True)
    return response


def verify():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learning.settings')
    django.setup()

    from django.db import connection, transaction
    from rest_framework.test import APIClient

    from organization.models import Organization

    connection.settings_dict.setdefault('OPTIONS', {})['connect_timeout'] = 5
    client = APIClient(HTTP_HOST='localhost')
    assert connection.vendor == 'postgresql'
    before = Organization.objects.count()

    with transaction.atomic():
        created = expect(client.post('/api/organizations/', {
            'name': 'Showcase Verification', 'description': 'Temporary demo record',
        }, format='json'), 201, '01 POST create').json()
        record_id = created['organization_id']
        detail = f'/api/organizations/{record_id}/'

        rows = expect(client.get('/api/organizations/'), 200, '02 GET list').json()['organizations']
        assert any(row['id'] == record_id for row in rows)
        expect(client.get(detail), 200, '03 GET detail')

        updated = expect(client.put(detail, {
            'name': 'Showcase Verification Updated', 'description': 'PUT description',
        }, format='json'), 200, '04 PUT update').json()
        assert updated['name'] == 'Showcase Verification Updated'
        patched = expect(client.patch(detail, {
            'description': 'PATCH description',
        }, format='json'), 200, '05 PATCH partial update').json()
        assert patched['name'] == updated['name']
        assert patched['description'] == 'PATCH description'

        rows = expect(client.get('/api/organizations/search/', {
            'name': 'showcase verification',
        }), 200, '06 GET search').json()['organizations']
        assert any(row['id'] == record_id for row in rows)
        assert expect(client.get('/api/organizations/count/'), 200, '07 GET count').json()['count'] == before + 1
        assert expect(client.get('/api/organizations/latest/'), 200, '08 GET latest').json()['id'] == record_id
        rows = expect(client.get('/api/organizations/today/'), 200, '09 GET today').json()['organizations']
        assert any(row['id'] == record_id for row in rows)

        expect(client.delete(detail), 204, '10 DELETE demo record')
        assert not Organization.objects.filter(pk=record_id).exists()
        assert Organization.objects.count() == before
        transaction.set_rollback(True)

    assert Organization.objects.count() == before
    print('All ten operations verified against PostgreSQL; existing records retained.')


if __name__ == '__main__':
    verify()
