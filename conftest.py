import pytest
from playwright.sync_api import Page
from config.settings import BASE_URL, API_BASE_URL, HEADLESS, DEFAULT_TIMEOUT
from api.api_client import APIClient
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session")
def api_base_url():
    return API_BASE_URL

@pytest.fixture
def app_page(page: Page, base_url: str):
    page.set_default_timeout(DEFAULT_TIMEOUT)
    page.goto(base_url)
    yield page

@pytest.fixture
def api_client(playwright, api_base_url):
    request = playwright.request.new_context(extra_http_headers={"Accept": "application/json"})
    yield APIClient(request, api_base_url)
    request.dispose()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("app_page")
        if page:
            from pathlib import Path
            Path("reports/screenshots").mkdir(parents=True, exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.name)
            page.screenshot(path=f"reports/screenshots/{safe_name}.png", full_page=True)
            logger.error("Screenshot saved for failed test: %s", item.name)
