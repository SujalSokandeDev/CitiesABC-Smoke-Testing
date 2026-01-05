"""
Cookie Banner Component - Handles cookie consent interactions.
Tests: GSA-002, GSA-003, GSA-004
"""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.locators import CookieBannerLocators


class CookieBanner(BasePage):
    """
    Component for interacting with the cookie consent banner.
    The banner appears on first visit with "Accept All", "Reject All", 
    and "Customize" options.
    """
    
    def __init__(self, driver: WebDriver):
        """Initialize CookieBanner with WebDriver."""
        super().__init__(driver)
    
    def is_banner_visible(self) -> bool:
        """
        Check if cookie banner is currently visible.
        
        Returns:
            True if banner is displayed
        """
        try:
            return self.is_element_visible(CookieBannerLocators.BANNER_CONTAINER)
        except:
            return False
    
    def accept_cookies(self) -> None:
        """
        Click the "Accept All" button on the cookie banner.
        """
        self.wait_for_clickable(CookieBannerLocators.ACCEPT_BUTTON)
        self.click(CookieBannerLocators.ACCEPT_BUTTON)
    
    def reject_cookies(self) -> None:
        """
        Click the "Reject All" button on the cookie banner.
        """
        self.wait_for_clickable(CookieBannerLocators.REJECT_BUTTON)
        self.click(CookieBannerLocators.REJECT_BUTTON)
    
    def click_customize(self) -> None:
        """
        Click the "Customize" button to open cookie settings.
        """
        self.wait_for_clickable(CookieBannerLocators.CUSTOMIZE_BUTTON)
        self.click(CookieBannerLocators.CUSTOMIZE_BUTTON)
    
    def get_privacy_policy_link(self) -> str:
        """
        Get the privacy policy link URL from the banner.
        
        Returns:
            href attribute of the privacy policy link
        """
        return self.get_attribute(
            CookieBannerLocators.PRIVACY_LINK, 
            "href"
        )
    
    def dismiss_if_present(self, action: str = "accept") -> bool:
        """
        Dismiss the cookie banner if it's present.
        Useful for test setup to clear the banner before testing other things.
        
        Args:
            action: Either "accept" or "reject"
            
        Returns:
            True if banner was dismissed, False if not present
        """
        try:
            # Short wait to see if banner appears
            short_wait = WebDriverWait(self.driver, 5)
            short_wait.until(
                EC.visibility_of_element_located(CookieBannerLocators.BANNER_CONTAINER)
            )
            
            if action == "accept":
                self.accept_cookies()
            else:
                self.reject_cookies()
            
            # Wait for banner to disappear
            self.wait_for_invisible(CookieBannerLocators.BANNER_CONTAINER)
            return True
        except TimeoutException:
            return False
    
    def wait_for_banner_to_appear(self) -> bool:
        """
        Wait for the cookie banner to appear on page.
        
        Returns:
            True if banner appeared within timeout
        """
        try:
            self.wait_for_visible(CookieBannerLocators.BANNER_CONTAINER)
            return True
        except TimeoutException:
            return False
    
    def wait_for_banner_to_disappear(self) -> bool:
        """
        Wait for the cookie banner to disappear.
        
        Returns:
            True if banner disappeared within timeout
        """
        try:
            self.wait_for_invisible(CookieBannerLocators.BANNER_CONTAINER)
            return True
        except TimeoutException:
            return False
