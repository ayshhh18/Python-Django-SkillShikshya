# Project guide

Inventory checked on November 24, 2026. This repository contains earlier Python
lessons and the current Django project, sharing one virtual environment.

## Folder map

```text
Python-Django-SkillShikshya/
|-- .vscode/settings.json       Editor, interpreter and new-terminal defaults
|-- 1st day/ ... 23rd day/      Earlier lesson folders (some are empty)
|-- SkillShikshyaDjango/        Virtual environment: Python and installed packages
|-- learning/                  Django project working directory
|   |-- manage.py              Run Django commands from here
|   |-- learning/              Project configuration package
|   |   |-- settings.py        Database, apps, static files and other settings
|   |   |-- urls.py            Main URL routing
|   |   |-- asgi.py, wsgi.py    Application entry points
|   |-- authentication/        App for authentication-related practice
|   |-- organization/          App containing the Organization model and APIs
|   |   |-- models.py          Database fields
|   |   |-- views.py           Request-handling functions
|   |   |-- urls.py            Organization routes
|   |   |-- admin.py           Admin registrations
|   |   |-- migrations/        Recorded database structure changes
|   |   |-- tests.py           API checks
|   |-- requirements.txt       Dependency list
|   |-- API_SHOWCASE.md        Ten-operation demo instructions
|   |-- Organization-10-APIs.postman_collection.json
|   |-- verify_api_showcase.py PostgreSQL verification
|   |-- staticfiles/           Generated collected static assets
|   |-- db.sqlite3             Earlier SQLite database; currently not used by settings
|-- README.md
|-- PROJECT_GUIDE.md
```

The two `learning` folders are normal Django structure. The outer folder is
the project directory containing manage.py; the inner folder is an importable
Python package containing the project's configuration. Authentication and
organization are separate apps beside that configuration package. Their admin.py,
tests.py and migration files may initially be empty starter files, which is normal.
An empty admin.py means your app's models have not been registered there yet.

Keep these names for now: renaming Django packages would require updating imports
and settings. You do not put your own code inside the virtual environment.

## VS Code interpreter and terminal

Open `D:\Python-Django-SkillShikshya` as the workspace folder. New terminals use
the workspace profile **SkillShikshya Django**, which activates the existing venv
and starts in `learning/`. Existing terminals are not reset by settings changes.
Use the terminal trash icon to close an old terminal, then **Terminal > New Terminal**.
If VS Code has not reloaded the profile list, run **Developer: Reload Window**.

The expected prompt is:

```text
(SkillShikshyaDjango) PS D:\Python-Django-SkillShikshya\learning>
```

The Python interpreter for editing and debugging is a separate selection. Once,
press **Ctrl+Shift+P > Python: Select Interpreter > Enter interpreter path** and select:

```text
D:\Python-Django-SkillShikshya\SkillShikshyaDjango\Scripts\python.exe
```

The workspace already has this default path, but an interpreter previously
selected by VS Code can take precedence over a default. Choosing it explicitly
aligns editor features with the terminal. Installing packages uses the selected
terminal's Python; use `python -m pip` to avoid a different pip.

Verify the terminal:

```powershell
python -c "import sys; print(sys.executable)"
Get-Location
```

Python should resolve to `SkillShikshyaDjango\Scripts\python.exe`, and the current
folder should end in `\learning`. The virtual environment and current folder are
different concepts: activation chooses Python; cd chooses the working directory.

Manual setup from any folder in PowerShell:

```powershell
& 'D:\Python-Django-SkillShikshya\SkillShikshyaDjango\Scripts\Activate.ps1'
Set-Location 'D:\Python-Django-SkillShikshya\learning'
python manage.py runserver
```

If you do not want to activate the environment, use its Python directly:

```powershell
& 'D:\Python-Django-SkillShikshya\SkillShikshyaDjango\Scripts\python.exe' 'D:\Python-Django-SkillShikshya\learning\manage.py' runserver
```

Keep the server terminal running. Open a second terminal to run other commands.
For an earlier lesson, cd into that lesson's folder (or run its full file path).

## Less visual clutter

The Explorer exclusions added during the organization pass have been removed
at your request. The virtual environment, Python caches, temporary Code Runner
files and collected `learning/staticfiles` remain on disk and are no longer
hidden by workspace settings. You can collapse their folders to reduce clutter.

The new `.gitignore` prevents adding these generated files in the future.
Files Git already tracks or has staged remain tracked/staged; ignore rules do
not remove them from history. No lesson folders, database files or migrations
were deleted or moved during this organization pass.

Empty lesson folders currently are: **12th day, 13th day, 20th day, 21st day,
22nd day and 23rd day**. They can remain as placeholders. Git does not track
empty directories, so these can exist on this computer without appearing in a clone.

## When did I write each lesson?

The day numbers below are folder labels, not verified calendar dates. The
available Git history has two commits, both dated November 4, 2026, so it does
not establish a complete day-by-day edit history. File modified times can change
when copying files and are not reliable evidence of the original lesson date.

From now on, add a dated entry here or in a lesson note after each class, and
save a Git commit with a meaningful message. The current uncommitted work is
preserved; this organization pass does not create a commit.

Example future entry:

```text
Date: YYYY-MM-DD
Topic: Partial updates with PATCH
Files: learning/organization/views.py, learning/organization/urls.py
Learned: PATCH changes only the fields sent in the request body.
```

## Lesson-file index

See the table below for files currently present in each numbered day folder.
This excludes generated caches and temporary Code Runner files.

| Lesson folder | Files |
|---|---|
| 1st day | [builltins.py](<1st day/builltins.py>), [calculator.py](<1st day/calculator.py>), [first_program.py](<1st day/first_program.py>), [help.py](<1st day/help.py>) |
| 2nd day | [assignment.py](<2nd day/assignment.py>), [classwork.py](<2nd day/classwork.py>) |
| 3rd Day | [3rd-day.py](<3rd Day/3rd-day.py>), [assignment.py](<3rd Day/assignment.py>), [classwork-2.py](<3rd Day/classwork-2.py>), [classwork.py](<3rd Day/classwork.py>) |
| 4th day | [classwork.py](<4th day/classwork.py>), [for_loops.py](<4th day/for_loops.py>), [list.py](<4th day/list.py>), [list_methods.py](<4th day/list_methods.py>), [while_loops.py](<4th day/while_loops.py>) |
| 5th day | [classwork.py](<5th day/classwork.py>) |
| 6th day | [break.py](<6th day/break.py>), [classwork.py](<6th day/classwork.py>), [continue.py](<6th day/continue.py>), [prime_num.py](<6th day/prime_num.py>) |
| 7th day | [classwork-2.py](<7th day/classwork-2.py>), [classwork-3.py](<7th day/classwork-3.py>), [classwork-5.py](<7th day/classwork-5.py>), [dictionary.py](<7th day/dictionary.py>), [tuple-1.py](<7th day/tuple-1.py>), [tuple-2.py](<7th day/tuple-2.py>) |
| 8th day | [dictionary.py](<8th day/dictionary.py>), [function.py](<8th day/function.py>), [round.py](<8th day/round.py>) |
| 9th day | [empty_list_get_time.py](<9th day/empty_list_get_time.py>), [empty_set&list_gettime.py](<9th day/empty_set&list_gettime.py>), [set.py](<9th day/set.py>) |
| 10th day | [function_calculator.py](<10th day/function_calculator.py>), [function_call_try.py](<10th day/function_call_try.py>), [set_time.py](<10th day/set_time.py>) |
| 11th day | [higher-order_function.py](<11th day/higher-order_function.py>), [nested_function.py](<11th day/nested_function.py>), [recursive_function.py](<11th day/recursive_function.py>) |
| 12th day | **Empty placeholder** |
| 13th day | **Empty placeholder** |
| 14th day | [1positional_args_keyword_args.py](<14th day/1positional_args_keyword_args.py>), [2default_paramters.py](<14th day/2default_paramters.py>), [3classwork.py](<14th day/3classwork.py>), [4multiple_args.py](<14th day/4multiple_args.py>), [5conditions_in_arguments.py](<14th day/5conditions_in_arguments.py>), [6packing_unpacking.py](<14th day/6packing_unpacking.py>), [7generators.py](<14th day/7generators.py>), [8classwork.py](<14th day/8classwork.py>) |
| 15th day | [1oops_class.py](<15th day/1oops_class.py>), [2first_class.py](<15th day/2first_class.py>), [3class.py](<15th day/3class.py>), [4bank_class.py](<15th day/4bank_class.py>) |
| 16th day | [1_encapsulation_oop.py](<16th day/1_encapsulation_oop.py>), [2_getter-setter_@property.py](<16th day/2_getter-setter_@property.py>), [3_inheritance.py](<16th day/3_inheritance.py>), [4_override_inheritance.py](<16th day/4_override_inheritance.py>) |
| 17th day | [1_polymorphism.py](<17th day/1_polymorphism.py>), [2_overriding.py](<17th day/2_overriding.py>), [3_special_built-in_functions.py](<17th day/3_special_built-in_functions.py>), [4_duck_typing.py](<17th day/4_duck_typing.py>), [5_payment.py](<17th day/5_payment.py>), [6_abstraction.py](<17th day/6_abstraction.py>), [7_method.py](<17th day/7_method.py>) |
| 18th day | [git.py](<18th day/git.py>) |
| 19th day | [django_request.py](<19th day/django_request.py>) |
| 20th day | **Empty placeholder** |
| 21st day | **Empty placeholder** |
| 22nd day | **Empty placeholder** |
| 23rd day | **Empty placeholder** |
