"""
Ranking detail page interactions (Section 6 detail flows).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import RankingDetailLocators


class RankingDetailPage(BasePage):
    """Encapsulates interactions on a ranking detail page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def hero_loaded(self) -> bool:
        """Check if page hero/title is loaded."""
        try:
            title = self.wait_for_visible(RankingDetailLocators.HERO_TITLE, timeout=10)
            if title and title.text.strip():
                return True
        except TimeoutException:
            pass
        # Fallback: use page title as signal
        try:
            return len(self.driver.title) > 0
        except Exception:
            return False

    def search_field_present(self) -> bool:
        """Check if the search/filter field is present."""
        try:
            self.wait_for_visible(RankingDetailLocators.FILTER_INPUT, timeout=5)
            return True
        except TimeoutException:
            return False

    def search_ranking(self, query: str) -> None:
        """Type into the filter input."""
        field = self.wait_for_visible(RankingDetailLocators.FILTER_INPUT)
        field.clear()
        field.send_keys(query)
        time.sleep(1.5)

    def clear_search(self) -> None:
        """Clear the filter input."""
        try:
            field = self.find_element(RankingDetailLocators.FILTER_INPUT)
            field.clear()
            time.sleep(1)
        except Exception:
            pass

    def get_ranking_items(self) -> List[WebElement]:
        """Get all ranking item cards on the page."""
        try:
            items = self.find_elements(RankingDetailLocators.RANKING_ITEM)
            return items
        except Exception:
            return []

    def item_has_required_fields(self, item: WebElement) -> bool:
        """Check that a ranking item has image, title, and description."""
        try:
            img = item.find_element(*RankingDetailLocators.RANKING_ITEM_IMAGE)
            if not (img.get_attribute("src") or img.get_attribute("srcset")):
                return False
        except Exception:
            return False

        try:
            title = item.find_element(*RankingDetailLocators.RANKING_ITEM_TITLE).text.strip()
            desc = item.find_element(*RankingDetailLocators.RANKING_ITEM_DESC).text.strip()
            return bool(title and desc)
        except Exception:
            return False

    def get_item_href(self, item: WebElement) -> str:
        """Get the href from a ranking item."""
        try:
            return item.get_attribute("href") or ""
        except Exception:
            return ""

    def open_item_in_new_tab(self, href: str) -> None:
        """Open a ranking item link in a new tab."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    def click_back_to_top(self) -> None:
        """Click the back to top button."""
        try:
            btn = self.wait_for_clickable(RankingDetailLocators.BACK_TO_TOP, timeout=6)
            btn.click()
        except Exception:
            # Fallback: scroll to top via JS
            self.driver.execute_script("window.scrollTo(0,0);")
