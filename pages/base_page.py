"""
BasePage - Foundation class for all Page Objects.
Provides safe, deterministic interaction methods using WebDriverWait.
NO time.sleep() allowed - all waits are condition-based.
"""
import os
from datetime import datetime
from typing import List, Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    StaleElementReferenceException
)

from config.settings import settings


class BasePage:
    """
    Base class for all Page Objects.
    Provides safe element interaction with explicit waits.
    """
    
    def __init__(self, driver: WebDriver):
        """
        Initialize BasePage with WebDriver instance.
        
        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(
            driver, 
            settings.explicit_wait,
            ignored_exceptions=[StaleElementReferenceException]
        )
        self.actions = ActionChains(driver)
    
    # ==================== Navigation ====================
    
    def navigate_to(self, url: str) -> None:
        """Navigate to a URL."""
        self.driver.get(url)
    
    def navigate_to_base(self) -> None:
        """Navigate to the base URL from settings."""
        self.driver.get(settings.base_url)
    
    def get_current_url(self) -> str:
        """Get current page URL."""
        return self.driver.current_url
    
    def get_page_title(self) -> str:
        """Get current page title."""
        return self.driver.title
    
    def refresh_page(self) -> None:
        """Refresh the current page."""
        self.driver.refresh()
    
    def go_back(self) -> None:
        """Navigate back in browser history."""
        self.driver.back()
    
    # ==================== Element Waits ====================
    
    def wait_for_element(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait for element to be present in DOM.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            WebElement once found
            
        Raises:
            TimeoutException: If element not found within timeout
        """
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def wait_for_visible(self, locator: Tuple[str, str], timeout: int = None) -> WebElement:
        """
        Wait for element to be visible.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            timeout: Optional custom timeout in seconds
            
        Returns:
            WebElement once visible
        """
        if timeout:
            wait = WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException])
            return wait.until(EC.visibility_of_element_located(locator))
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_clickable(self, locator: Tuple[str, str], timeout: int = None) -> WebElement:
        """
        Wait for element to be clickable.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            timeout: Optional custom timeout in seconds
            
        Returns:
            WebElement once clickable
        """
        if timeout:
            wait = WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException])
            return wait.until(EC.element_to_be_clickable(locator))
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_invisible(self, locator: Tuple[str, str]) -> bool:
        """
        Wait for element to become invisible or not present.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            True once element is invisible
        """
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def wait_for_text_in_element(
        self, 
        locator: Tuple[str, str], 
        text: str
    ) -> bool:
        """
        Wait for element to contain specific text.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            text: Text to wait for
            
        Returns:
            True once text is present
        """
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))
    
    def wait_for_url_contains(self, url_part: str) -> bool:
        """
        Wait for URL to contain a specific string.
        
        Args:
            url_part: String to look for in URL
            
        Returns:
            True once URL contains string
        """
        return self.wait.until(EC.url_contains(url_part))
    
    # ==================== Element Interactions ====================
    
    def click(self, locator: Tuple[str, str]) -> None:
        """
        Wait for element and click it.
        Handles intercepted clicks by scrolling to element.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
        """
        try:
            element = self.wait_for_clickable(locator)
            element.click()
        except ElementClickInterceptedException:
            # Scroll to element and retry
            element = self.wait_for_element(locator)
            self.scroll_to_element(element)
            element.click()
    
    def type_text(
        self, 
        locator: Tuple[str, str], 
        text: str, 
        clear_first: bool = True
    ) -> None:
        """
        Wait for element and type text into it.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            text: Text to type
            clear_first: Whether to clear existing text first
        """
        element = self.wait_for_clickable(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
    
    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        Get text content of an element.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            Text content of element
        """
        element = self.wait_for_visible(locator)
        return element.text
    
    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        Get attribute value of an element.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            attribute: Attribute name
            
        Returns:
            Attribute value
        """
        element = self.wait_for_element(locator)
        return element.get_attribute(attribute)
    
    def hover(self, locator: Tuple[str, str]) -> None:
        """
        Hover over an element.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
        """
        element = self.wait_for_visible(locator)
        self.actions.move_to_element(element).perform()
    
    # ==================== Element State Checks ====================
    
    def is_element_present(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is present in DOM (may not be visible).
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            True if element exists in DOM
        """
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    def is_element_visible(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is visible.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            True if element is visible
        """
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False
    
    def is_element_enabled(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is enabled.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            True if element is enabled
        """
        try:
            element = self.driver.find_element(*locator)
            return element.is_enabled()
        except NoSuchElementException:
            return False
    
    # ==================== Multiple Elements ====================
    
    def find_elements(self, locator: Tuple[str, str]) -> List[WebElement]:
        """
        Find all elements matching locator.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            List of matching WebElements (empty if none found)
        """
        return self.driver.find_elements(*locator)
    
    def get_elements_count(self, locator: Tuple[str, str]) -> int:
        """
        Count elements matching locator.
        
        Args:
            locator: Tuple of (By.STRATEGY, selector)
            
        Returns:
            Number of matching elements
        """
        return len(self.find_elements(locator))
    
    # ==================== Scrolling ====================
    
    def scroll_to_element(self, element: WebElement) -> None:
        """
        Scroll element into view.
        
        Args:
            element: WebElement to scroll to
        """
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", 
            element
        )
    
    def scroll_to_top(self) -> None:
        """Scroll to top of page."""
        self.driver.execute_script("window.scrollTo(0, 0);")
    
    def scroll_to_bottom(self) -> None:
        """Scroll to bottom of page."""
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )
    
    # ==================== Screenshots ====================
    
    def take_screenshot(self, name: str = None) -> str:
        """
        Take screenshot and save to configured directory.
        
        Args:
            name: Optional name for screenshot file
            
        Returns:
            Path to saved screenshot
        """
        if name is None:
            name = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        filepath = settings.screenshot_path / f"{name}.png"
        self.driver.save_screenshot(str(filepath))
        return str(filepath)
    
    # ==================== JavaScript Execution ====================
    
    def execute_script(self, script: str, *args) -> any:
        """
        Execute JavaScript in the browser.
        
        Args:
            script: JavaScript code to execute
            *args: Arguments to pass to script
            
        Returns:
            Result of script execution
        """
        return self.driver.execute_script(script, *args)
    
    def get_page_source(self) -> str:
        """Get current page HTML source."""
        return self.driver.page_source
    
    # ==================== Protocol Checks ====================
    
    def is_https(self) -> bool:
        """
        Check if current page is served over HTTPS.
        
        Returns:
            True if URL starts with https://
        """
        return self.get_current_url().startswith("https://")
