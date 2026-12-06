# Organization API showcase

This project provides **10 API operations**, counted as HTTP method + URL.
There are six URL patterns because methods share URLs. Confirm this counting
with your teacher if the assignment requires ten separate URL paths.

## Start the project

In the activated SkillShikshyaDjango terminal, go to the folder containing manage.py:

```powershell
cd D:\Python-Django-SkillShikshya\learning
python manage.py runserver
```

Keep this terminal running. The existing Organization model and migration are
unchanged, so these new views do not need a new migration. PostgreSQL must be running.

## Import the prepared Postman collection

1. In Postman choose **Import**, then select `Organization-10-APIs.postman_collection.json` from this folder.
2. Open **Learning - 10 Organization API Operations** in Collections.
3. Send requests **01 to 10 in order**, or run the collection with one iteration.
4. Check each request's status, response body and Test Results.

The collection variable `base_url` is `http://127.0.0.1:8000`.
Request 01 saves the newly created record's ID in `organization_id` automatically.
Later requests use that ID, rather than assuming ID 1 exists. Send request 01
before requests that use this variable. A successful DELETE response has no body.

Request 10 deletes that demo record. Pause before sending it if you want to
show the saved record in pgAdmin. Running the collection again creates a new demo
record with a new ID. A run interrupted before DELETE can leave that demo record behind.

## The ten operations, in demo order

All URLs below start with `http://127.0.0.1:8000`. Replace `<id>` with a real ID.

| # | Method | Path | Purpose | Success |
|---|---|---|---|---|
| 1 | POST | `/api/organizations/` | Create an organization | 201 |
| 2 | GET | `/api/organizations/` | List all organizations | 200 |
| 3 | GET | `/api/organizations/<id>/` | Retrieve one organization | 200 |
| 4 | PUT | `/api/organizations/<id>/` | Update both name and description | 200 |
| 5 | PATCH | `/api/organizations/<id>/` | Update only supplied fields | 200 |
| 6 | GET | `/api/organizations/search/?name=Demo` | Search part of a name, ignoring case | 200 |
| 7 | GET | `/api/organizations/count/` | Count saved organizations | 200 |
| 8 | GET | `/api/organizations/latest/` | Get most recently created organization | 200 |
| 9 | GET | `/api/organizations/today/` | List organizations created today | 200 |
| 10 | DELETE | `/api/organizations/<id>/` | Delete one organization | 204 |

Keep the trailing slash before any query string. Today uses `TIME_ZONE` from
settings.py, currently UTC. Latest means latest creation time, not latest update.
The latest endpoint returns 404 if the database is empty. Empty lists return 200.

POST and PUT need both fields:

```json
{
  "name": "Demo Organization",
  "description": "Created for my API showcase"
}
```

PATCH can send just one field:

```json
{
  "description": "Only description updated with PATCH"
}
```

In Postman, bodies use **Body > raw > JSON**. GET and DELETE need no body.
Invalid fields return 400; a missing record returns 404; a disallowed method
returns 405. POST, PUT and PATCH check that field values are non-empty strings
and that name has at most 100 characters. PATCH must include at least one editable field.

## Show the database in pgAdmin

Open the `learning` database's Query Tool and run:

```sql
SELECT id, name, description, created_at, updated_at
FROM public.organization_organization
ORDER BY id;
```

Run it after POST to show the added row, after PUT/PATCH to show its changed
values, and after DELETE to show that only the demo row disappeared. GET only
reads data. The ten operations all use this one table.

## Explain the code to your teacher

The request flow is:

```text
Postman -> learning/urls.py -> organization/urls.py
        -> organization/views.py -> Organization model -> PostgreSQL
        <- JSON response and HTTP status
```

- `urls.py` connects the list and detail routes through `.as_view()`. The `<int:pk>` converter passes a numeric ID to the detail view.
- `OrganizationList` implements `get()` and `post()`. `OrganizationDetail` implements `get()`, `put()`, `patch()`, and `delete()`.
- `OrganizationSerializer` validates writes and converts model instances to response data. `partial=True` allows PATCH to update only the fields supplied.
- Search, count, latest, and today are function-based views. They use Django querysets for filtering and ordering.

A short presentation script:

> I built ten organization API operations using Django REST Framework.
> PostgreSQL stores the data, and Postman sends HTTP requests to my views.
> I will create a demo organization, retrieve it, update it with PUT and PATCH,
> search and filter records, then delete the demo organization.
> PUT needs both fields; PATCH changes only the fields I provide.

Also demonstrate a missing ID returning 404 and a PUT body missing description
returning 400. Then explain that validation prevents invalid data from being saved.

## Automated checks

From the learning folder:

```powershell
python manage.py check
python manage.py test --settings=learning.test_settings
```

The organization tests cover all ten operations, database changes, partial-update
behavior, search, date filtering, missing records, invalid inputs, empty data,
malformed JSON and disallowed methods. They use a temporary SQLite test database
so the existing PostgreSQL learning records are not used as test data.

For a separate verification using PostgreSQL itself:

```powershell
python verify_api_showcase.py
```

This runs requests through Django's request client, creates its own temporary
record inside a transaction and rolls back the demonstration changes. Existing
records remain intact. PostgreSQL can advance its ID sequence during this check,
so gaps in IDs are normal. It does not require runserver.

Verified on November 24, 2026: Django system check passed, all 17 automated tests
passed, and all ten operations returned the expected statuses against local
PostgreSQL. The Postman collection JSON was validated; import and run it in your
own Postman app to demonstrate the HTTP requests.


## Django lessons through Day 31

| Lesson | Where to practice |
| --- | --- |
| HTTP requests | `19th day/django_request.py` handles a GitHub request, status code, JSON, and failures. |
| URL parameters and first views | GET `/api/first/`, `/api/first/1/`, and `/api/greeting/`. |
| Model serializers and class-based views | `/api/organizations/` and `/api/organizations/<id>/` show explicit method handlers. `/organization/org/` shows DRF generic views and nested instructors. |
| Foreign keys and validation | `/api/instructors/` and `/api/courses/` support creation and listing. Append an ID for record operations. A course can point to an instructor and an instructor can point to an organization. |
| Student enrollment and many-to-many relationships | `/student/std/` and `/student/std/<id>/` manage authenticated student records. Use the existing `/api/students/` endpoints for filters, course lists, department counts, and average age. |
| Parent and teacher CRUD | `/parent/` and `/teacher/` support collection and detail requests. Parent routes require login. |
| One-to-one profiles | POST to `/api/createuser/` with a username and password. GET `/api/greeting/` for a CSRF cookie, then POST credentials to `/api/login/` with the cookie value in `X-CSRFToken`. Login rotates that cookie. Send its new value with your session cookie when posting to `/api/profile/create/`. Each account can create one profile. |
| Soft deletion | In Django admin, use **Records** to create, delete, and restore records. `Record.objects` lists active records, and `Record.all_objects` includes deleted records. |

The project uses PostgreSQL. Run `python manage.py migrate` in the `learning` folder to apply the new migrations to your local database. Existing course rows receive a migration-time creation timestamp, and their instructor field starts empty. Connection settings come from the gitignored `learning/.env.django.json` file or the `DJANGO_DB_NAME`, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`, and `DJANGO_DB_PORT` environment variables. Set `DJANGO_SECRET_KEY` for a stable key when running without the local configuration file.
