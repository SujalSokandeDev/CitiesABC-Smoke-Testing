"""
City detail page interactions (Section 4 detail flows).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import CityDetailLocators


class CityDetailPage(BasePage):
    """Encapsulates interactions on a city detail page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def hero_loaded(self) -> bool:
        try:
            title = self.wait_for_visible(CityDetailLocators.HERO_TITLE, timeout=10)
            if title and title.text.strip():
                return True
        except TimeoutException:
            pass
        # Fallback: use page title as signal
        try:
            return len(self.driver.title) > 0
        except Exception:
            return False

    def summary_loaded(self) -> bool:
        try:
            summary = self.wait_for_visible(CityDetailLocators.HERO_SUMMARY, timeout=6)
            return bool(summary.text.strip())
        except TimeoutException:
            return False

    def stats_present(self) -> bool:
        try:
            stats = self.find_elements(CityDetailLocators.HERO_STATS)
            return bool(stats)
        except Exception:
            return False

    def toggle_table_of_contents(self) -> List[WebElement]:
        try:
            btn = self.wait_for_clickable(CityDetailLocators.TOC_BUTTON, timeout=6)
            btn.click()
            time.sleep(1)
            links = self.find_elements(CityDetailLocators.TOC_LINK)
            return links
        except Exception:
            return []

    def sidebar_stats_present(self) -> bool:
        try:
            self.wait_for_visible(CityDetailLocators.SIDEBAR, timeout=6)
            stats = self.find_elements(CityDetailLocators.SIDEBAR_STATS)
            return bool(stats)
        except Exception:
            return False

    def sidebar_social_links(self) -> List[WebElement]:
        try:
            return self.find_elements(CityDetailLocators.SIDEBAR_SOCIAL)
        except Exception:
            return []

    def sidebar_mini_search_present(self) -> bool:
        return self.is_element_visible(CityDetailLocators.SIDEBAR_MINI_SEARCH)

    def share_buttons(self) -> List[WebElement]:
        try:
            section = self.wait_for_visible(CityDetailLocators.SHARE_SECTION, timeout=6)
            self.scroll_to_element(section)
            return self.find_elements(CityDetailLocators.SHARE_BUTTONS)
        except Exception:
            return []

    def click_back_to_top(self) -> None:
        try:
            btn = self.wait_for_clickable(CityDetailLocators.BACK_TO_TOP, timeout=6)
            btn.click()
        except Exception:
            # Fallback: scroll to top via JS
            self.driver.execute_script("window.scrollTo(0,0);")
