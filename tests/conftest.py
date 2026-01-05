"""
Pytest Configuration and Fixtures.
Provides shared fixtures for browser setup, page objects, and Allure hooks.
"""
import pytest
import allure
from datetime import datetime
from selenium.common.exceptions import TimeoutException

from utils.driver_factory import DriverFactory
from config.settings import settings
from pages.base_page import BasePage
from pages.components.cookie_banner import CookieBanner
from pages.components.header import Header
from pages.components.footer import Footer


# ==================== Browser Fixtures ====================

@pytest.fixture(scope="function")
def driver():
    """
    Create a fresh browser instance for each test.
    Automatically quits the browser after test completion.
    
    Yields:
        WebDriver: Configured browser instance
    """
    _driver = DriverFactory.create_driver()
    yield _driver
    try:
        _driver.quit()
    except Exception:
        pass


@pytest.fixture(scope="function")
def driver_at_home(driver):
    """
    Navigate to home page and handle cookie banner.
    Use this fixture when tests need a clean starting point.
    
    Args:
        driver: WebDriver fixture
        
    Yields:
        WebDriver: Browser at home page with cookies accepted
    """
    driver.get(settings.base_url)
    
    # Try to dismiss cookie banner, but don't fail if it doesn't appear
    try:
        cookie_banner = CookieBanner(driver)
        cookie_banner.dismiss_if_present(action="accept")
    except Exception:
        # Cookie banner may not appear (already accepted in previous session)
        pass
    
    yield driver


# ==================== Component Fixtures ====================

@pytest.fixture
def base_page(driver_at_home):
    """
    Get BasePage instance at home page.
    
    Args:
        driver_at_home: WebDriver at home page
        
    Returns:
        BasePage: Base page object
    """
    return BasePage(driver_at_home)


@pytest.fixture
def cookie_banner(driver):
    """
    Get CookieBanner component (fresh page, banner not dismissed).
    Note: Uses raw driver, not driver_at_home, to test banner.
    
    Args:
        driver: WebDriver fixture
        
    Returns:
        CookieBanner: Cookie banner component
    """
    driver.get(settings.base_url)
    return CookieBanner(driver)


@pytest.fixture
def header(driver_at_home):
    """
    Get Header component.
    
    Args:
        driver_at_home: WebDriver at home page
        
    Returns:
        Header: Header component
    """
    return Header(driver_at_home)


@pytest.fixture
def footer(driver_at_home):
    """
    Get Footer component.
    
    Args:
        driver_at_home: WebDriver at home page
        
    Returns:
        Footer: Footer component
    """
    return Footer(driver_at_home)


# ==================== Allure Hooks ====================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to take screenshot on test failure and attach to Allure report.
    """
    outcome = yield
    report = outcome.get_result()
    
    # Capture on both call failures and setup failures
    if report.failed:
        # Try to get driver from the test fixtures
        _driver = None
        for fixture_name in ["driver", "driver_at_home"]:
            if fixture_name in item.funcargs:
                _driver = item.funcargs[fixture_name]
                break
        
        if _driver:
            # Take screenshot
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"failure_{item.name}_{timestamp}"
            
            try:
                screenshot_path = settings.screenshot_path / f"{screenshot_name}.png"
                _driver.save_screenshot(str(screenshot_path))
                
                # Attach to Allure
                allure.attach.file(
                    str(screenshot_path),
                    name=screenshot_name,
                    attachment_type=allure.attachment_type.PNG
                )
                
                # Also attach page source for debugging
                allure.attach(
                    _driver.page_source,
                    name="page_source",
                    attachment_type=allure.attachment_type.HTML
                )
            except Exception as e:
                print(f"Failed to capture screenshot: {e}")


# ==================== Session Fixtures ====================

@pytest.fixture(scope="session", autouse=True)
def ensure_directories():
    """
    Ensure required directories exist before running tests.
    """
    settings.screenshot_path.mkdir(parents=True, exist_ok=True)
    settings.allure_results_path.mkdir(parents=True, exist_ok=True)
