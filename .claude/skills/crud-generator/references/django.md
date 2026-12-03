# Django patterns

Use these patterns only when the project has no CRUD of its own to copy.

First decide the type of CRUD:

- **Django REST Framework installed** (`rest_framework` in `INSTALLED_APPS`):
  build an API with DRF (section A).
- **No DRF:** build HTML pages with class-based views and templates (section B).
- If unsure what the user wants, ask.

## Model (both cases)

In `<app>/models.py`:

```python
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey("Author", on_delete=models.CASCADE, related_name="books")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

Relations: `ForeignKey` (many-to-one), `ManyToManyField`, `OneToOneField`.
Migration: `python manage.py makemigrations <app>` then `python manage.py migrate`.

## A. API with Django REST Framework

`<app>/serializers.py`:

```python
from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ["id", "title", "author", "created_at"]
        read_only_fields = ["id", "created_at"]
```

`<app>/views.py`: if no operation exists yet, a `ModelViewSet` covers all 5:

```python
from rest_framework import viewsets

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
```

`<app>/urls.py`:

```python
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("books", BookViewSet)
urlpatterns = router.urls
```

If **some** operations already exist, don't use `ModelViewSet` (it would
duplicate them). Combine only the missing mixins in a `GenericViewSet`:
`ListModelMixin` (list), `RetrieveModelMixin` (show), `CreateModelMixin`
(create), `UpdateModelMixin` (update), `DestroyModelMixin` (delete).

## B. HTML pages with class-based views

`<app>/views.py`:

```python
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

class BookListView(ListView):
    model = Book

class BookDetailView(DetailView):
    model = Book

class BookCreateView(CreateView):
    model = Book
    fields = ["title", "author"]
    success_url = reverse_lazy("book-list")

class BookUpdateView(UpdateView):
    model = Book
    fields = ["title", "author"]
    success_url = reverse_lazy("book-list")

class BookDeleteView(DeleteView):
    model = Book
    success_url = reverse_lazy("book-list")
```

`<app>/urls.py`:

```python
urlpatterns = [
    path("books/", BookListView.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetailView.as_view(), name="book-detail"),
    path("books/new/", BookCreateView.as_view(), name="book-create"),
    path("books/<int:pk>/edit/", BookUpdateView.as_view(), name="book-update"),
    path("books/<int:pk>/delete/", BookDeleteView.as_view(), name="book-delete"),
]
```

Templates in `<app>/templates/<app>/`: `book_list.html`, `book_detail.html`,
`book_form.html` (create and update), `book_confirm_delete.html`.

## How to detect existing operations

Search `views.py` and `urls.py` for views of the model (`ListView`,
`DetailView`, `CreateView`, `UpdateView`, `DeleteView`, `ViewSet`, mixins) and
for URL names like `book-list`, `book-detail`.

## Tests

Use `django.test.TestCase` (or DRF's `APITestCase`) in `<app>/tests.py` or
`<app>/tests/test_<model>.py`.
