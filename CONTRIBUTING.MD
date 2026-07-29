# Contributing

Thanks for wanting to contribute! This file explains how to set up the project, run tests locally, how the code is organized, and what's expected from pull requests.

## Table of contents

- Getting started
- Running tests locally
- Repository structure and conventions
- Writing tests
- Test data and fixtures
- Code style and linting
- Dealing with flaky tests
- Pull request process
- CI with GitHub Actions

## Getting started

1. Fork the repository and clone your fork:
```bash
git clone https://github.com/YOUR-USERNAME/jsonplaceholder-api-tests.git
cd jsonplaceholder-api-tests
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. Install dependencies (includes linters and formatters):
```bash
pip install -r requirements.txt
```

4. Set up pre-commit hooks (optional but recommended):
```bash
pip install pre-commit
pre-commit install
```

## Running tests locally

This project uses pytest configured in `pyproject.toml`. Tests run in parallel by default via pytest-xdist.

**Common commands:**

- Run all tests:
```bash
pytest
```

- Run a specific test file:
```bash
pytest tests/test_users.py
```

- Run a specific test:
```bash
pytest tests/test_users.py::test_get_list_of_users -q
```

- Run with verbose output:
```bash
pytest -v
```

- Disable parallel execution (useful for debugging flaky failures):
```bash
pytest -n 0
```

**Notes:**
- Tests require internet access, since they hit the live JSONPlaceholder API (`https://jsonplaceholder.typicode.com/`).
- JSONPlaceholder does not persist changes — POST, PUT, PATCH, and DELETE are simulated. Some tests are skipped with explanations where its behaviour differs from a real production API.

## Repository structure and conventions

- `tests/` — Test modules, one file per API resource or concern.
  - `test_users.py` — CRUD coverage for `/users`
  - `test_posts.py` — CRUD coverage for `/posts`, including user-post relationships
  - `test_performance.py` — response time checks
  - `test_security.py` — HTTPS and security header checks
- `pyproject.toml` — pytest configuration (testpaths, `-n auto` for parallel execution)
- `requirements.txt` — pinned dependencies, including linters and formatters
- `.github/workflows/` — GitHub Actions workflow for CI (linting and cross-platform testing)

**Naming conventions:**
- Test files: `test_<resource_or_concern>.py` (e.g., `test_users.py`, `test_performance.py`)
- Test functions: `snake_case` with descriptive names (e.g., `test_get_list_of_users`).

## Writing tests

Tests should be focused and check one behavior at a time. 

**Guidelines:**
- Cover the happy path, then add negative tests (invalid IDs, malformed payloads, missing fields)
- Assert on status code *and* response structure/values — a 200 alone doesn't confirm correct behaviour
- Where JSONPlaceholder's simulated behaviour differs from a real API (e.g. DELETE not actually removing the resource), document this in the test docstring or a comment rather than silently asserting the "wrong" thing
- Keep endpoint URLs and shared config (like `BASE_URL`) in one place rather than hardcoding across test files

## Code style and linting

This project uses automated linting to keep code consistent and catch potential issues.

**Linting tools:**
- **`black`** — Auto-formats code for consistency
- **`isort`** — Sorts and organizes imports
- **`flake8`** — Checks for style issues and potential bugs

**Running linters manually:**

Format code with Black:
```bash
black .
```

Sort imports with isort:
```bash
isort .
```

Check for issues with flake8:
```bash
flake8 .
```

Run all at once:
```bash
black . && isort . && flake8 .
```

If linters find issues, they'll either fix them automatically (Black and isort) or report them for you to fix (flake8). You can then stage and commit the changes.

## Dealing with flaky tests

Since these tests hit a live external API, some flakiness sources differ from UI testing:

- **Network variability:** if a test fails intermittently on a timing assertion, check whether it's a genuine regression or just network latency — see `test_performance.py`'s thresholds
- **Shared external state:** JSONPlaceholder is a shared public mock API; avoid tests that assume exclusive access to specific IDs where possible
- **Isolate tests:** each test should be independent; avoid relying on the order tests run in
- **Retry sparingly:** prefer fixing a genuinely brittle assertion over adding retries to mask it

## Pull request process

1. **Create a feature branch** with a descriptive name:
```bash
git checkout -b feat/add-comments-endpoint-tests
git checkout -b fix/user-negative-test-assertion
```

2. **Keep changes focused and small** — One feature or fix per PR

3. **Write tests for new coverage** and update existing tests as necessary

4. **Run linters** before pushing:
```bash
black . && isort . && flake8 .
```

5. **Run tests locally** to make sure everything works:
```bash
pytest -q
```

6. **Write a clear PR description** including:
   - What you changed and why
   - Any test prerequisites or setup steps
   - Files that reviewers should focus on

7. **Push to your fork and open a PR** against the main repository

## CI with GitHub Actions

This repo uses GitHub Actions (`.github/workflows/lint_and_test.yml`) to run linting and tests automatically on every push and pull request.

The workflow has two jobs:
- **lint** — runs Black, isort, and flake8
- **test** — runs the pytest suite across Ubuntu, Windows, and macOS (matrix strategy), and only runs if linting passes (`needs: lint`)

You don't need to replicate this locally, but if you're debugging a CI failure, running the same linters and tests locally first (see "Running tests locally" and "Code style and linting" above) will usually reproduce the issue faster than waiting on CI.

## Questions?

Not sure where to add something or how to structure a test? Open a draft PR or issue and ask for help. Happy to iterate on design and answer questions!