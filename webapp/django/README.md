# Django Web Application scaffold

## Installation
To install Django and create a `mysite` project:

```sh
uv init --bare mysite django
cd django
uv add django
uv run django-admin startproject mysite .
```

## Run it

```sh
uv run manage.py runserver
```

## Create a Django app

```sh
uv run manage.py startapp myapp
# and visit http://127.0.0.1:8000/myapp/
```

## Files/folders

```
├── db.sqlite3
├── manage.py
├── myapp
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py             # Configures the index view url
│   └── views.py            # The 'Hello World!' view
├── mysite
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py             # Exposes myapp url configuration
│   └── wsgi.py
├── pyproject.toml
├── README.md
└── uv.lock
```

"An app is a web application that does something". A project (`mysite`) can host multiple apps.

## Reference

https://docs.djangoproject.com