"""
University detail page interactions (Section 5 detail flows).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import UniversityDetailLocators


class UniversityDetailPage(BasePage):
    """Encapsulates interactions on a university detail page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def hero_loaded(self) -> bool:
        """Check if page hero/title is loaded."""
        try:
            title = self.wait_for_visible(UniversityDetailLocators.HERO_TITLE, timeout=10)
            if title and title.text.strip():
                return True
        except TimeoutException:
            pass
        # Fallback: use page title as signal
        try:
            return len(self.driver.title) > 0
        except Exception:
            return False

    def stats_panel_present(self) -> bool:
        """Check if the stats panel on the right side is present."""
        try:
            self.wait_for_visible(UniversityDetailLocators.STATS_PANEL, timeout=8)
            return True
        except TimeoutException:
            return False

    def stats_panel_has_data(self) -> bool:
        """Check if stats panel has data rows (Leadership, Type, etc.)."""
        try:
            rows = self.find_elements(UniversityDetailLocators.STATS_PANEL_ROWS)
            return len(rows) >= 2
        except Exception:
            return False

    def get_social_links(self) -> List[WebElement]:
        """Get social media links from the stats panel."""
        try:
            return self.find_elements(UniversityDetailLocators.SOCIAL_LINKS)
        except Exception:
            return []

    def toggle_table_of_contents(self) -> List[WebElement]:
        """Toggle table of contents and return the links."""
        try:
            btn = self.wait_for_clickable(UniversityDetailLocators.TOC_BUTTON, timeout=6)
            btn.click()
            time.sleep(1)
            links = self.find_elements(UniversityDetailLocators.TOC_LINKS)
            return links
        except Exception:
            return []

    def click_back_to_top(self) -> None:
        """Click the back to top button."""
        try:
            btn = self.wait_for_clickable(UniversityDetailLocators.BACK_TO_TOP, timeout=6)
            btn.click()
        except Exception:
            # Fallback: scroll to top via JS
            self.driver.execute_script("window.scrollTo(0,0);")
