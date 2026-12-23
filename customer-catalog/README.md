# Customer Catalog — Django Local MVP

**Status:** Local prototype with fabricated data. No connection to the production AppSheet/Google Sheets system.

## Architecture

```text
Browser GET / or GET /api/products/?q=nissan
             |
        Django urls.py
             |
        catalog/views.py
             |
        Django ORM (catalog/models.py)
             |
        SQLite (local db.sqlite3, git-ignored)
             |
  HTML template OR JSON response
```

The home page is **server-rendered**; it does not call its own JSON API from browser JavaScript.

## Local setup (Windows PowerShell)

From the `customer-catalog/` folder:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver
```

If `catalog/migrations/0001_initial.py` is absent in a fresh checkout, run `python manage.py makemigrations catalog` **before** `migrate`. Commit migration files after verifying them. No script activation is required.

- Website: `http://127.0.0.1:8000/`
- Search: `http://127.0.0.1:8000/?q=nissan`
- JSON API: `http://127.0.0.1:8000/api/products/?q=nissan`

## Important files

| File | Purpose |
|---|---|
| `catalog/models.py` | `Product` relational model |
| `catalog/views.py` | Search query, HTML render, JSON serialization |
| `customer_catalog/urls.py` | HTTP routing |
| `customer_catalog/settings.py` | Database and Django settings |
| `catalog/templates/catalog/index.html` | Server-rendered HTML |
| `catalog/static/catalog/style.css` | Styles |
| `catalog/tests.py` | Five Django tests |
| `catalog/management/commands/seed_demo.py` | Six fictitious products |
| `catalog/migrations/` | Versioned DB schema operations |

## Query example

```python
from catalog.models import Product
queryset = Product.objects.filter(vehicle__icontains="Nissan", is_published=True)
print(queryset.query)  # Inspect generated SQL
```

## Test result

On 2026-12-22, `python manage.py test` returned **5 tests passed** in the developer's local environment. Tests run against a temporary test database. This is not a claim of full production coverage.

## Limitations

- Fabricated prices and availability; do not use for commercial quotes.
- No live inventory synchronization or authentication for customers.
- Local development server only; not appropriate as a production deployment.
- The PDF extraction script, if added, is a **separate offline ETL utility** and does not run when serving the site.

## Data safety

Do not commit `db.sqlite3`, `.venv/`, `.env`, real CSV/XLSX/PDF catalogs, customer records, costs or credentials. Review all screenshots before publishing.
