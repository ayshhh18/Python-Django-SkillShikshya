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


## Class-based views homework

Open the `learning` folder and run `python manage.py migrate` before practicing
against your PostgreSQL database. Create two local practice accounts, Alice and
Bob, using Django admin or `POST /api/createuser/`. Send username and password
as JSON to `POST /api/token/`. Send the refresh token in a JSON `refresh` field
to `POST /api/token/refresh/` to get a new access token. Set Postman's
Authorization tab to Bearer Token and paste the access token for protected calls.

### Classwork 1 and 2

Slide 13 uses a Book API. Predict the same outcomes with the Author API in
this project. Use the JWT `Bearer` scheme and omit `name` for the validation case.

| Request | Expected result |
| --- | --- |
| POST `/api/authors/` without a token | 401 |
| POST with an invalid Bearer token | 401 |
| DELETE `/api/authors/` with a valid access token | 405 |
| POST with valid credentials and no `name` | 400 |
| GET with `Accept: application/xml` | 406 |
| Delete another user's record | 403 |

For the slide's original book example, an authenticated write can succeed when
the view skips the object permission check. The Author detail view explicitly
checks the object after fetching it. A valid `POST /api/authors/` uses
`{"name":"Maya"}` and returns 201. An anonymous GET returns 200.

### Classwork 3

Create an author as Alice and save the ID. GET `/api/authors/<id>/` is public.
Send DELETE to that URL as Bob and expect 403. Repeat as Alice and expect 204.
The server takes `created_by` from `request.user`. Auth, parsers, and renderers
are inherited from DRF settings. The permissions are defined at the view level.

### Homework experiments

1. `base/tests.py` saves the two instances created by a single `as_view()`
   callback and verifies that each request gets its own instance. To see this
   live in a scratch copy, add a print before `AuthorList.as_view()` in the
   URL module and a print of `id(self)` inside `get()`. Try omitting
   `.as_view()` (Django receives the class), omitting its parentheses
   (Django receives a method that builds a view), or calling its returned
   callback with no request (Python raises a missing-argument error).
2. That same test sends a JSON PUT. `request.data` contains the name, while
   the original Django request's `POST` form dictionary is empty.
3. Try `Accept: application/json`, `text/html`, and `application/xml`.
   DRF selects its JSON or browsable HTML renderer for the first two
   and returns 406 for XML because there is no XML renderer.
4. The Author API accepts 100 requests per hour per user or anonymous client
   IP. It fetches authors and owners with one joined query and rejects `admin`
   as a name, regardless of capitalization. The bonus exercise wraps handled
   DRF errors from Author views under `errors` while preserving status and
   headers.

Use a disposable JWT when inspecting `token_type`, `user_id`, and `exp` in
a debugger. Inspecting claims is separate from validating the signature.
Refresh rotation is off in this project, so the original refresh token can be
reused until it expires.


## Generic views and user roles

Apply migrations before using these routes with PostgreSQL. The generic lesson
uses the existing Django user model. Assign users to the `admin`, `doctor`,
`nurse`, or `lab` group in Django admin as needed. Superusers have lesson admin
access. Creating a doctor through the API creates an account in the `doctor`
group and links it to the doctor profile in one transaction.

| Route | Lesson |
| --- | --- |
| `/generic/customers/` and `/generic/customers/<id>/` | Generic create/list and retrieve/update/soft-delete. |
| `/generic/orders/` and `/generic/orders/<id>/` | Writes accept a customer ID. Reads show nested customer details. Use `?customer=<id>` to filter the list. |
| `/generic/doctors/` | Sign in to list doctors. Admins can create a doctor with `name`, `specialization`, `email`, and `account: {username, password}`. |
| `/generic/patients/` | Admins see all patients. Doctors see their own and can only create patients assigned to themselves. Other users cannot create patients. |
| `/base/records/` and `/base/records/<id>/` | JWT or session authenticated CRUD for soft-delete records. Deleted records can be restored in Django admin. |
| `/organization/org/list/` | Practice a public GET and an authenticated POST. |
| `/auth/jwt/login/` | Obtain an `access` and `refresh` token using username and password. The existing session login also remains available. |


## Day 33: Generic views and ModelViewSet

### Classwork 1: Replace the manual APIViews with generics

This is the intermediate solution tested before switching to the router.
Try it in a scratch copy with the same URLs and full AuthorSerializer.

```python
class AuthorList(generics.ListCreateAPIView):
    queryset = Author.objects.order_by("pk")
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class AuthorDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
```

DRF supplies the HTTP handlers. Its `get_object()` looks up `pk`, returns 404
for a missing row, and runs the object permission check. Verify a public GET
(200), Alice creating an author (201), Bob deleting it (403), and Alice
deleting it (204). This intermediate example uses the same imports and owner
permission as the final version.

### Classwork 2 and homework: Use the final router

Run `python manage.py migrate` in `learning` to create Genre and add the
`featured` field. Start the server and use two practice accounts. Get their
tokens from `POST /api/token/`.

| Request | What to check |
| --- | --- |
| GET `/api/` | The router root lists authors and genres. |
| POST `/api/authors/` as Alice with `{"name":"Maya"}` | 201 and `created_by: "alice"`. Keep the returned ID. |
| PATCH `/api/authors/<id>/` as Bob, then Alice | 403 for Bob. 200 for Alice with the new name. |
| GET `/api/authors/` and `/api/authors/<id>/` | List items show `id` and `name`. Detail includes owner and featured status. |
| GET `/api/my-authors/` as each user | Each list only contains that user's rows. |
| POST `/api/authors/<id>/feature/` as Bob, then Alice | 403 for Bob. 200 for Alice with `featured: true`. Use an empty body. |
| GET `/api/genres/`, then POST to it | 200 for reads and 405 for POST. Add a practice genre in Django admin. |
| GET `/api/authors/?search=may&page=1` | Case-insensitive name search and up to 10 results per page. Check `count`, `next`, `previous`, and `results`. |

The existing Author throttle and error format also apply to the final
AuthorViewSet. The list does a count query for pagination and a data query
for the page. Authentication, parsers, and renderers still come from settings.


## Pagination and filtering practice

The Book model has genre, price and an optional foreign key to an Author.
Existing Book rows keep their titles and pages. New fields default to an
empty genre, zero price and no author for those rows.

Run `python manage.py migrate generic` and `python manage.py seed_pagination_books`
from `learning`. The seed command creates 100 named practice books on the
first run and keeps existing records. Sign in through `/api/token/`, and use
the access token as a Bearer token on these GET requests.

| Exercise | Postman request |
| --- | --- |
| Global default | `/generic/books/?limit=5&offset=5` |
| Custom page number | `/generic/books/page/?page=2&page_size=5` |
| Custom limit/offset | `/generic/books/limit/?limit=5&offset=5` |
| Manual cursor pagination in APIView | `/generic/books/cursor/` and then the full `next` URL |
| Filter by genre in a function view | `/generic/books/genre/function/?genre=tech` |
| Filter by genre in a class view | `/generic/books/genre/class/?genre=tech` |
| Combine range, search, sorting and page number | `/generic/books/page/?genre=tech&min_price=400&max_price=1000&search=python&ordering=-price,pk&page=2&page_size=5` |

The combined request produces a COUNT for matching rows, then a page query.
The captured SQLite SQL selected the Book fields from `generic_book` and
joined `base_author` so it could search the author's name. Its final clauses
were `ORDER BY "generic_book"."price" DESC, "generic_book"."id" ASC LIMIT 5 OFFSET 5`.
The same WHERE conditions were used by both queries: exact genre, inclusive
price range, and a partial match on either title or author name.
