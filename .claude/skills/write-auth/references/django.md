# Django patterns

Use these only if the project has no authentication of its own.
Django's built-in `User` model (or the project's custom one via
`get_user_model()`) is always used; never create a second user model.

Pick the section that matches the project:

- `rest_framework` in `INSTALLED_APPS` → API with DRF (section A)
- No DRF → HTML pages with class-based views (section B)

## A. API with Django REST Framework

### Permission: exactly the rule we need

DRF already has `IsAuthenticatedOrReadOnly`: safe methods (GET, HEAD,
OPTIONS) are allowed for everyone; POST, PUT, PATCH and DELETE require an
authenticated user. Apply it per view:

```python
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
```

For function views: `@permission_classes([IsAuthenticatedOrReadOnly])`.

### Token authentication (only if no auth is configured)

`settings.py`:

```python
INSTALLED_APPS += ["rest_framework.authtoken"]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
}
```

If `REST_FRAMEWORK` already exists, merge into it; don't replace it.
Then run `python manage.py migrate`.

Login endpoint in `urls.py`:

```python
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns += [path("api/auth/token/", obtain_auth_token)]
```

Clients send: `Authorization: Token <token>`.

If the project already uses `djangorestframework-simplejwt`, keep it.

### Detecting existing protection

A view is already protected if it sets `permission_classes` (or
`get_permissions`) or if `DEFAULT_PERMISSION_CLASSES` is set in settings.
If a global `IsAuthenticated` default exists, read actions are NOT public:
report it and ask before changing anything.

### Tests

Use `APITestCase`: anonymous GET → 200, anonymous POST/PUT/PATCH/DELETE → 401,
then `self.client.force_authenticate(user)` → 201/200/204.

## B. HTML pages with class-based views

Add `LoginRequiredMixin` **first** in the bases of the write views only:

```python
from django.contrib.auth.mixins import LoginRequiredMixin

class BookListView(ListView):                          # public
    model = Book

class BookDetailView(DetailView):                      # public
    model = Book

class BookCreateView(LoginRequiredMixin, CreateView):  # protected
    ...

class BookUpdateView(LoginRequiredMixin, UpdateView):  # protected
    ...

class BookDeleteView(LoginRequiredMixin, DeleteView):  # protected
    ...
```

For function views: `@login_required`.

### Login/logout (only if not configured)

`urls.py`:

```python
urlpatterns += [path("accounts/", include("django.contrib.auth.urls"))]
```

`settings.py`:

```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"
```

Create `templates/registration/login.html` with a form that includes
`{% csrf_token %}`. Logout must be a POST form.

### Templates

Hide links to write actions for anonymous users:

```django
{% if user.is_authenticated %}
  <a href="{% url 'book-create' %}">New book</a>
{% endif %}
```

This is only cosmetic; the mixin is what actually protects the view.

### Tests

Anonymous GET of list/detail → 200; anonymous access to create/update/delete
→ 302 redirect to the login URL; after `self.client.force_login(user)` the
write actions work.

## Creating the first user

`python manage.py createsuperuser` (or `User.objects.create_user(...)` in a
data migration or management command if non-admin users are needed).
