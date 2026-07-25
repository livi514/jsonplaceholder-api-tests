# JSONPlaceholder API tests

A test suite using the pytest and request libraries in Python to build a test suite against the JSONPlaceholder mock API (https://jsonplaceholder.typicode.com/).

## Quick summary

- Language: Python (3.13+)
- Test runner: pytest
- Libraries used: requests
- Tests: under /tests
- Pytest configuration: pyproject.toml

## What's included

/tests:
- test_users.py: testing the /users endpoint. Full CRUD coverage, validating status codes and JSON structure, as well as negative tests.
- test_posts.py: testing the /posts endpoint: full CRUD coverage, validating status codes and JSON structure. Also includes validating the relationship between users and posts. Includes negative tests.
- test_performance.py: testing that the performance time of crucial endpoints does not exceed 1.0 second.
- test_security.py: testing that the API uses the HTTPS protocol, as well as the presence and values of security-related response headers.

pyproject.toml: pytest configuration (testpaths and addopts).

## Prerequisites 

- Python 3.13 or later
- pip
- Internet access to install dependencies

## Installation

1. Clone the repository: git clone https://github.com/livi514/jsonplaceholder-api-tests
2. Create and activate a virtual environment (recommended): 
python -m venv .venv
Windows
`..venv\Scripts\activate`
macOS/Linux
`source .venv/bin/activate`

3. Install dependencies 
`pip install -r requirements.txt`

## Running tests 

Run the full test suite: `pytest`
Run a single test: `pytest tests/test_users/test_get_list_of_users`

