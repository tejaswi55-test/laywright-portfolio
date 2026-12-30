# Playwright Python QA Automation Framework

Portfolio-style sample framework using Python, Playwright, Pytest and Page Object Model. It demonstrates UI automation, API testing, reusable fixtures, environment configuration, logging, failure screenshots, HTML reports and GitHub Actions CI.

> Demo targets: SauceDemo UI and JSONPlaceholder public API. These are practice services, not a production system. The SQLite helper is a starter example only; it is not connected to either demo application.

## Framework capabilities

- UI automation: login, invalid login, add-to-cart and sorting
- API automation: GET single post, GET collection and POST create
- Page Object Model for maintainable UI tests
- Reusable pytest fixtures and API client
- Environment-based URLs and timeout configuration
- Failure screenshots and file logging
- HTML report and GitHub Actions workflow
- Test markers for smoke, regression, UI and API

## Setup

Python 3.10+ and Git are recommended.

```bash
git clone <YOUR_REPOSITORY_URL>
cd playwright-python-qa-portfolio
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

Copy `.env.example` to `.env` if you need to change the URLs or timeout.

## Execute tests

```bash
pytest
pytest -m smoke
pytest -m regression
pytest -m api
pytest -m ui
pytest tests/ui/test_login.py
pytest -n 2
```

Note: `pytest -n` requires `pytest-xdist`; install it separately with `pip install pytest-xdist` if you want parallel execution.

HTML report: `reports/report.html`. Failure screenshots: `reports/screenshots/`.

## Project structure

```text
playwright-python-qa-portfolio/
├── .github/workflows/tests.yml
├── api/api_client.py
├── config/settings.py
├── pages/login_page.py
├── pages/inventory_page.py
├── tests/ui/test_login.py
├── tests/ui/test_cart.py
├── tests/api/test_posts_api.py
├── test_data/users.json
├── utils/logger.py
├── utils/db_helper.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Demo credentials

SauceDemo practice account:
- Username: `standard_user`
- Password: `secret_sauce`

## Publish to GitHub

1. Create a new empty GitHub repository named `playwright-python-qa-portfolio`.
2. Extract this ZIP and open terminal in the project directory.
3. Run:

```bash
git init
git add .
git commit -m "Build Playwright Python QA automation framework"
git branch -M main
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/playwright-python-qa-portfolio.git
git push -u origin main
```

Replace the username placeholder with your GitHub username. GitHub Actions will run tests on pushes and pull requests to `main`.

## Important interview explanation

This framework uses Playwright's synchronous Python API with Pytest. UI page classes keep locators and actions separate from test cases. API tests use Playwright's APIRequestContext. Pytest fixtures provide shared setup, while the report and screenshot hook help with failure analysis.

## Next improvements for a real client project

Add authentication token handling, schema validation, database access for the actual test environment, test data factories, role-based access scenarios, trace/video retention, parallel execution, secrets management and environment-specific CI pipelines. Never commit real credentials or production data.
