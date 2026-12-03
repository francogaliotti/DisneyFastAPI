---
name: write-auth
description: Adds authentication to a FastAPI or Django project so that write
  actions (create, update, delete) require a logged-in user while read actions
  (list, show) stay public. Reuses any auth already in the project. Use when the
  user asks to add authentication, login, tokens or to protect endpoints/views.
argument-hint: "[resources to protect, e.g. Book Author] (default: all)"
---

# Authentication for write actions

Goal: **read actions are public, write actions require authentication.**

| Action | HTTP | Access |
| - | - | - |
| list | `GET /<resources>` | public |
| show | `GET /<resources>/{id}` | public |
| create | `POST` | authenticated |
| update | `PUT` / `PATCH` | authenticated |
| delete | `DELETE` | authenticated |

Request from the user: $ARGUMENTS

Never overwrite existing code: reuse what exists and add only what is missing.

## Step 1: Detect the project

Run `python .claude/skills/write-auth/scripts/detect_project.py` from the
project root. It prints the framework, whether Django REST Framework is used,
and any authentication already present.

- If it detects neither framework, or both, ask the user which one to use.
- Read only the matching reference file:
  - FastAPI: `references/fastapi.md`
  - Django: `references/django.md`

## Step 2: The authentication mechanism

**If the project already has authentication** (a user model, a login or token
endpoint, a `get_current_user` dependency, DRF authentication classes, Django
auth URLs…): reuse it as it is. Don't add a second mechanism and don't change
the existing one. Tell the user which one you are reusing.

**If it has none:** set it up following the reference file:

- FastAPI: OAuth2 password flow with JWT tokens.
- Django + DRF: token authentication.
- Django without DRF (HTML pages): Django's built-in session login.

Before creating anything, ask the user whether they want a public sign-up
endpoint/page. Default: no, users are created with a command (see reference).

## Step 3: Protect the write actions

1. Find the resources to protect: the ones in the request, or all resources
   with CRUD operations if none were given. List them before changing code.
2. For each resource, go through the 5 actions:
   - **Write action without auth:** add the protection.
   - **Write action already protected:** skip it, don't change it.
   - **Read action that is public:** leave it as it is.
   - **Read action that currently requires auth:** don't remove the
     protection on your own (it may be intentional). Report it and ask.
3. Apply the protection per view/endpoint, not as a global default, so other
   parts of the app (e.g. an existing public form) don't break.

## Step 4: Tests

For each protected resource, write tests that check:

- list and show work **without** credentials (200).
- create, update and delete **without** credentials are rejected
  (401/403 for APIs, redirect to login for HTML pages).
- create, update and delete **with** valid credentials work (201/200/204).

Run the tests and fix any failure in the code you added.

## Step 5: Report

End with a short summary:

- Auth mechanism: reused (which one) / created (which one).
- A table per resource with the 5 actions: **public**, **protected (added)**,
  **protected (already existed)**, or **needs review**.
- New settings or environment variables the user must set.
- Files created or changed, and how to create a first user and get a token
  or log in.

## Security rules

- Never hardcode secrets: read `SECRET_KEY` / `JWT_SECRET_KEY` from
  environment variables, and add them to `.env.example` (not `.env`).
- Always store hashed passwords, never plain text.
- Tokens must expire (JWT) and invalid or expired tokens must return 401.
- Don't log tokens or passwords.
- Don't disable CSRF protection in Django.
