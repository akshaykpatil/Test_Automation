from collections.abc import Iterator
import base64
from pathlib import Path
import re
from uuid import uuid4
import warnings

import pytest
from pytest_html import extras
from playwright.sync_api import APIRequestContext, Browser, Page, Playwright, sync_playwright

from framework.config import ARTIFACT_DIR, BASE_URL, HEADLESS

_artifact_path = pytest.StashKey[Path]()
_failed = pytest.StashKey[bool]()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in {"setup", "call"}:
        item.stash[_failed] = True
        page = item.funcargs.get("page")
        if page is not None and _artifact_path in item.stash:
            try:
                folder = item.stash[_artifact_path]
                folder.mkdir(parents=True, exist_ok=True)
                image = page.screenshot(
                    path=str(folder / "failure.png"), full_page=True, timeout=5_000
                )
                report.extras = [
                    *getattr(report, "extras", []),
                    extras.png(base64.b64encode(image).decode("ascii"), name="Failure screenshot"),
                ]
            except Exception as exc:
                warnings.warn(f"Could not save failure screenshot: {exc}", stacklevel=1)


@pytest.fixture(scope="session")
def playwright_instance() -> Iterator[Playwright]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Iterator[Browser]:
    browser = playwright_instance.chromium.launch(headless=HEADLESS)
    yield browser
    browser.close()


@pytest.fixture
def page(browser: Browser, request: pytest.FixtureRequest) -> Iterator[Page]:
    context = browser.new_context()
    name = re.sub(r"[^a-zA-Z0-9_.-]+", "_", request.node.nodeid)[:100]
    folder = ARTIFACT_DIR / f"{name}-{uuid4().hex[:8]}"
    request.node.stash[_artifact_path] = folder
    try:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        page.set_default_timeout(10_000)
        yield page
    finally:
        try:
            if request.node.stash.get(_failed, False):
                folder.mkdir(parents=True, exist_ok=True)
                context.tracing.stop(path=str(folder / "trace.zip"))
            else:
                context.tracing.stop()
        except Exception as exc:
            warnings.warn(f"Could not save or stop Playwright trace: {exc}", stacklevel=1)
        finally:
            context.close()


@pytest.fixture(scope="session")
def api_request(playwright_instance: Playwright) -> Iterator[APIRequestContext]:
    request = playwright_instance.request.new_context(base_url=BASE_URL)
    yield request
    request.dispose()
