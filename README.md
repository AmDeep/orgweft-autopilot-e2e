# OrgWeft disposable lifecycle fixture

This public repository is a disposable test target for the OrgWeft isolated
implementation, review, and native auto-merge pipeline. It contains no
production code, publishing credentials, or user data.

## Local checks

```sh
python -m pip install -e ".[dev,shacl,api]"
python -m pytest -q
python -m ruff check .
python -m mypy src/orgweft
python -m build
python -m twine check dist/*
```

## Current task

The arithmetic module currently provides `add`. The lifecycle test issue asks
for a documented, typed `subtract` helper and focused tests.
