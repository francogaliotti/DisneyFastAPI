"""Detect the framework and any authentication already present in the project.

Run from the project root:
    python .claude/skills/write-auth/scripts/detect_project.py

Prints a JSON summary. It only reads files; it never changes anything.
"""
import json
from pathlib import Path

SKIP_DIRS = {".venv", "venv", "env", "node_modules", ".git", "__pycache__", "site-packages"}

# marker text -> label reported in the output
AUTH_MARKERS = {
    "OAuth2PasswordBearer": "fastapi: OAuth2PasswordBearer",
    "HTTPBearer": "fastapi: HTTPBearer",
    "get_current_user": "fastapi: get_current_user dependency",
    "fastapi_users": "fastapi: fastapi-users",
    "import jwt": "jwt library (PyJWT)",
    "from jose": "jwt library (python-jose)",
    "rest_framework.authtoken": "drf: TokenAuthentication",
    "rest_framework_simplejwt": "drf: simplejwt",
    "DEFAULT_AUTHENTICATION_CLASSES": "drf: authentication classes in settings",
    "DEFAULT_PERMISSION_CLASSES": "drf: default permission classes in settings",
    "permission_classes": "drf: per-view permission_classes",
    "LoginRequiredMixin": "django: LoginRequiredMixin",
    "login_required": "django: @login_required",
    "django.contrib.auth.urls": "django: auth URLs (login/logout)",
    "AUTH_USER_MODEL": "django: custom user model",
}


def python_files(root: Path):
    for path in root.rglob("*.py"):
        if not SKIP_DIRS.intersection(path.parts):
            yield path


def main() -> None:
    root = Path.cwd()
    has_fastapi = has_django = has_drf = False
    auth_found: dict[str, set[str]] = {}

    for path in python_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(path.relative_to(root))
        has_fastapi |= "from fastapi" in text or "import fastapi" in text
        has_django |= "from django" in text
        has_drf |= "rest_framework" in text
        for marker, label in AUTH_MARKERS.items():
            if marker in text:
                auth_found.setdefault(label, set()).add(rel)

    has_django |= (root / "manage.py").exists()
    if has_fastapi and has_django:
        framework = "both"
    elif has_fastapi:
        framework = "fastapi"
    elif has_django:
        framework = "django"
    else:
        framework = None

    print(json.dumps({
        "framework": framework,
        "django_rest_framework": has_drf,
        "existing_auth": {label: sorted(files) for label, files in sorted(auth_found.items())},
        "has_existing_auth": bool(auth_found),
    }, indent=2))


if __name__ == "__main__":
    main()
