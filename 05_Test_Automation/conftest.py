from pathlib import Path

import pytest
from selenium import webdriver

SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "07_Screenshots"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless=new")  # uncomment to run without a window
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(2)
    drv.set_window_size(1366, 768)
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot into 07_Screenshots when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in item.name)
            drv.save_screenshot(str(SCREENSHOT_DIR / f"AUTO_FAIL_{safe}.png"))
