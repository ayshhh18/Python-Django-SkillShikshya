"""Isolated API tests: use a temporary SQLite database, not learning in PostgreSQL.

Run from the learning folder:
python manage.py test organization --settings=learning.test_settings
"""

from .settings import *  # noqa: F403

ALLOWED_HOSTS = ['testserver', 'localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}
