"""Detect whether the current project uses FastAPI or Django, and which ORM.

Run from the project root:
    python .claude/skills/crud-generator/scripts/detect_project.py

Prints a JSON summary. It only reads files; it never changes anything.
"""
import json
from pathlib import Path

SKIP_DIRS = {".venv", "venv", "env", "node_modules", ".git", "__pycache__", "site-packages"}


def python_files(root: Path):
    for path in root.rglob("*.py"):
        if not SKIP_DIRS.intersection(path.parts):
            yield path


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def main() -> None:
    root = Path.cwd()
    found = {
        "fastapi": False,
        "django": False,
        "drf": False,
        "sqlalchemy": False,
        "sqlmodel": False,
        "alembic": (root / "alembic.ini").exists(),
        "manage_py": (root / "manage.py").exists(),
    }
    router_files, model_files = [], []

    for path in python_files(root):
        text = read(path)
        rel = str(path.relative_to(root))
        if "from fastapi" in text or "import fastapi" in text:
            found["fastapi"] = True
        if "from django" in text:
            found["django"] = True
        if "rest_framework" in text:
            found["drf"] = True
        if "sqlalchemy" in text:
            found["sqlalchemy"] = True
        if "sqlmodel" in text:
            found["sqlmodel"] = True
        if "APIRouter(" in text or "urlpatterns" in text:
            router_files.append(rel)
        if path.name == "models.py" or path.parent.name == "models":
            model_files.append(rel)

    if found["django"] or found["manage_py"]:
        framework = "django"
    else:
        framework = None
    if found["fastapi"]:
        framework = "both" if framework else "fastapi"

    orm = None
    if framework == "fastapi":
        orm = "sqlmodel" if found["sqlmodel"] else "sqlalchemy" if found["sqlalchemy"] else None
    elif framework == "django":
        orm = "django-orm"

    print(json.dumps({
        "framework": framework,
        "orm": orm,
        "django_rest_framework": found["drf"],
        "alembic": found["alembic"],
        "model_files": sorted(model_files),
        "router_or_url_files": sorted(router_files),
    }, indent=2))


if __name__ == "__main__":
    main()
