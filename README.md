# JSONPlaceholder API Tests

An automated API test suite built with Python, pytest, and requests, testing the JSONPlaceholder mock API (https://jsonplaceholder.typicode.com/).

## CI

Linting and tests run automatically on every push and pull request via GitHub Actions. Tests only run once linting passes, and run across Ubuntu, Windows, and macOS to catch OS-specific issues.

![Lint and Test](https://github.com/livi514/jsonplaceholder-api-tests/actions/workflows/lint_and_test.yml/badge.svg)

## Quick Summary

- Language: Python (3.13+)
- Test runner: pytest + pytest-xdist
- Libraries: requests
- Tests: under `tests/`
- pytest configuration: `pyproject.toml` (testpaths, parallel execution)

## What's Included

- `tests/`
  - `test_users.py` — full CRUD coverage for `/users`, validating status codes, JSON structure, and field values. Includes negative tests and edge cases.
  - `test_posts.py` — full CRUD coverage for `/posts`, including relationship testing between users and posts via nested URLs and query parameters. Includes negative tests and edge cases.
  - `test_performance.py` — parametrised response time checks across key endpoints, asserting responses complete within 1.5 seconds.
  - `test_security.py` — verifies HTTPS usage and checks for the presence and values of security-related response headers.
- `.github/workflows/` — GitHub Actions workflow for CI (linting and cross-platform testing)
- `pyproject.toml` — pytest configuration (testpaths and addopts including parallel execution with `-n auto`)
- `requirements.txt` — project dependencies

## Prerequisites

- Python 3.13 or later
- pip
- Internet access to reach the JSONPlaceholder API

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/livi514/jsonplaceholder-api-tests.git
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   ```
   Windows:
   ```
   .venv\Scripts\activate
   ```
   macOS/Linux:
   ```
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running Tests

Run the full suite:
```
pytest
```

Run a specific test file:
```
pytest tests/test_users.py
```

Run a single test:
```
pytest tests/test_users.py::test_get_list_of_users
```

Run with verbose output:
```
pytest -v
```

## Notes

- Tests run in parallel by default (`-n auto` via `pyproject.toml`). If you experience issues, run with `-n 0` to disable parallelism.
- JSONPlaceholder does not persist any changes — POST, PUT, PATCH, and DELETE operations are simulated. Some tests are skipped with explanations where the API's behaviour differs from a real production API.
- Response time thresholds in `test_performance.py` assume a stable internet connection.

## Troubleshooting

- **Tests fail with connection errors** — check your internet connection, as the tests require access to `jsonplaceholder.typicode.com`.
- **Unexpected status codes** — JSONPlaceholder occasionally returns unexpected responses (e.g. 500 for PUT to a non-existent resource). This is documented in the relevant tests.
