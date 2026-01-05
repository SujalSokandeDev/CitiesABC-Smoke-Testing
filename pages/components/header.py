"""
Header Component - Global navigation and logo.
Tests: GSA-005, GSA-006, GSA-010, GSA-011, GSA-012
"""
from typing import List, Dict
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from pages.base_page import BasePage
from pages.locators import HeaderLocators
from config.settings import settings


class Header(BasePage):
    """
    Component for interacting with the site header.
    Includes logo and navigation drawer functionality.
    """
    
    def __init__(self, driver: WebDriver):
        """Initialize Header with WebDriver."""
        super().__init__(driver)
    
    # ==================== Logo ====================
    
    def is_logo_visible(self) -> bool:
        """
        Check if the logo is visible in the header.
        
        Returns:
            True if logo is displayed
        """
        return self.is_element_visible(HeaderLocators.LOGO)
    
    def click_logo(self) -> None:
        """
        Click the logo to navigate to home page.
        """
        self.click(HeaderLocators.LOGO)
    
    def get_logo_href(self) -> str:
        """
        Get the logo link href attribute.
        
        Returns:
            Logo link URL (should be "/" for home)
        """
        return self.get_attribute(HeaderLocators.LOGO, "href")
    
    # ==================== Navigation Drawer ====================
    
    def is_menu_toggle_visible(self) -> bool:
        """
        Check if the hamburger menu toggle is visible.
        
        Returns:
            True if menu toggle is displayed
        """
        return self.is_element_visible(HeaderLocators.MENU_TOGGLE)
    
    def open_navigation_drawer(self) -> None:
        """
        Click the menu toggle to open navigation drawer.
        Waits for drawer to appear.
        """
        self.click(HeaderLocators.MENU_TOGGLE)
        # Wait for drawer to slide in (has translate-x-0 when open)
        self.wait_for_visible(HeaderLocators.NAV_DRAWER)
    
    def close_navigation_drawer(self) -> None:
        """
        Close the navigation drawer by clicking the X button.
        """
        self.click(HeaderLocators.NAV_CLOSE_BUTTON)
    
    def is_drawer_open(self) -> bool:
        """
        Check if navigation drawer is currently open.
        """
        return self.is_element_visible(HeaderLocators.NAV_DRAWER)
    
    # ==================== Navigation Links ====================
    
    def navigate_to_cities(self) -> None:
        """Navigate to Cities page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_CITIES)
    
    def navigate_to_news(self) -> None:
        """Navigate to News and Resources page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_NEWS)
    
    def navigate_to_interviews(self) -> None:
        """Navigate to Interviews page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_INTERVIEWS)
    
    def navigate_to_rankings(self) -> None:
        """Navigate to Lists & Rankings page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_RANKINGS)
    
    def navigate_to_universities(self) -> None:
        """Navigate to Universities page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_UNIVERSITIES)
    
    def navigate_to_experiences(self) -> None:
        """Navigate to Experiences page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_EXPERIENCES)
    
    def navigate_to_marketplace(self) -> None:
        """Navigate to Marketplace page via menu."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_MARKETPLACE)
    
    def get_smart_cities_link(self) -> str:
        """Get Smart Cities Blueprint external link."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        return self.get_attribute(HeaderLocators.NAV_SMART_CITIES, "href")
    
    def get_saudi_arabia_link(self) -> str:
        """Get Saudi Arabia ABC external link."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        return self.get_attribute(HeaderLocators.NAV_SAUDI_ARABIA, "href")
    
    def get_malaysia_link(self) -> str:
        """Get Malaysia ABC external link."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        return self.get_attribute(HeaderLocators.NAV_MALAYSIA, "href")
    
    def click_smart_cities(self) -> None:
        """Click Smart Cities Blueprint link (opens external)."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_SMART_CITIES)
    
    def click_saudi_arabia(self) -> None:
        """Click Saudi Arabia ABC link (opens external)."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_SAUDI_ARABIA)
    
    def click_malaysia(self) -> None:
        """Click Malaysia ABC link (opens external)."""
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        self.click(HeaderLocators.NAV_MALAYSIA)
    
    def get_all_navigation_links(self) -> Dict[str, bool]:
        """
        Get all main navigation links and check if they're present.
        
        Returns:
            Dict with link name as key and presence as value
        """
        if not self.is_drawer_open():
            self.open_navigation_drawer()
        
        nav_locators = {
            "Cities": HeaderLocators.NAV_CITIES,
            "News and Resources": HeaderLocators.NAV_NEWS,
            "Interviews": HeaderLocators.NAV_INTERVIEWS,
            "Lists & Rankings": HeaderLocators.NAV_RANKINGS,
            "Universities": HeaderLocators.NAV_UNIVERSITIES,
            "Properties": HeaderLocators.NAV_PROPERTIES,
            "Experiences": HeaderLocators.NAV_EXPERIENCES,
            "Marketplace": HeaderLocators.NAV_MARKETPLACE,
            "Smart Cities Blueprint": HeaderLocators.NAV_SMART_CITIES,
            "Saudi Arabia ABC": HeaderLocators.NAV_SAUDI_ARABIA,
            "Malaysia ABC": HeaderLocators.NAV_MALAYSIA,
        }
        
        result = {}
        for name, locator in nav_locators.items():
            result[name] = self.is_element_present(locator)
        
        return result
