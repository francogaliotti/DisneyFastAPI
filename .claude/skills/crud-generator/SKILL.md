---
name: crud-generator
description: Generates CRUD (list, show, create, update, delete) for a model in a
  FastAPI or Django project, creating the model if it doesn't exist and skipping
  any operation that already exists. Use when the user asks to create a CRUD,
  endpoints or views for a model or resource.
argument-hint: "<ModelName> [attributes] [relations]"
---

# CRUD generator

Create the 5 CRUD operations for a model: **list, show, create, update, delete**.
Never overwrite existing code: skip what exists and create only what is missing.

Request from the user: $ARGUMENTS

## Step 1: Detect the project

Run `python .claude/skills/crud-generator/scripts/detect_project.py` from the
project root. It prints the framework (`fastapi` or `django`), the ORM and
the main folders it found.

- If it detects neither framework, or both, ask the user which one to use.
- Then read the matching reference file and follow its patterns:
  - FastAPI: `references/fastapi.md`
  - Django: `references/django.md`
- If the project already has CRUDs for other models, copy their style
  (file layout, naming, response format) over the reference file.

## Step 2: The model

1. Search the project for a model with the requested name.
2. **If it exists:** don't modify it. Ignore the attributes and relations the
   user passed, and tell them you are using the existing model. Read its
   fields to build the schemas/serializers/forms.
3. **If it doesn't exist:** create it with the attributes and relations from
   the request.
   - If the user gave no attributes, ask for them before continuing.
   - If a relation points to a model that doesn't exist, stop and ask.
   - Create the migration (see the reference file).

## Step 3: The 5 operations

For each operation, check first whether it already exists for this model
(route/endpoint, view, URL, schema, serializer):

| Operation | Typical HTTP route |
| - | - |
| list | `GET /<resources>` |
| show | `GET /<resources>/{id}` |
| create | `POST /<resources>` |
| update | `PUT/PATCH /<resources>/{id}` |
| delete | `DELETE /<resources>/{id}` |

- If it exists: skip it, don't change it, and continue with the next one.
- If it doesn't exist: create it following the reference file.
- If an existing implementation is only partial (e.g. a route with no logic),
  don't touch it; mention it in the final report.

## Step 4: Tests

Write a test for each operation you created (not for skipped ones), including
the "not found" case for show, update and delete. Run the tests and fix any
failures in the code you created.

## Step 5: Report

End with a short summary:

- Model: created / already existed (and any migration created).
- Operations: a table with each of the 5 operations as **created** or
  **skipped (already existed)**.
- Files created or changed.
- Anything the user should review (partial implementations, assumptions).

## Rules

- Never delete or rewrite existing code to make room for the new CRUD.
- Don't change the existing model, even if the user's attributes differ.
- Validate input with the framework's tools (Pydantic schemas, serializers,
  forms), never by hand.
- Return the correct status codes: 200, 201 on create, 204 on delete, 404 when
  the object doesn't exist, 422/400 on invalid data.
