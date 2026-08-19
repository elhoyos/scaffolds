# Python CLI scaffold

## Installing

```sh
$ uv sync
$ uv add PACKAGE
```

## Run

```sh
$ uv run myapp
```

## Test

```sh
$ uv run pytest -k do_thing
```

## Files/folders organization

```
myapp/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── myapp/
│       ├── __init__.py
│       ├── __main__.py       # enables `python -m myapp`
│       ├── cli.py            # argument parsing / entry point
│       └── core.py           # actual logic, separate from CLI plumbing
└── tests/
    ├── __init__.py
    └── test_core.py
```

`src/` (instead of `myapp/` at root) avoids accidentally importing from the working dir instead of the installed version. Skip if a pet project that is not meant to be installed.

`pyproject.toml` has become in a convention for the Python ecosystem.

`__main__.py` is useful to run the package with `python -m myapp`, i.e. makes the package callable like a module.

`__init__.py` converts the folder into importable packages and serves as entrypoint.