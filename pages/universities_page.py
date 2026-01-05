"""
Universities listing page interactions (Section 5).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from pages.locators import UniversitiesPageLocators


class UniversitiesPage(BasePage):
    """Encapsulates navigation and assertions for the Universities listing."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open Universities via hamburger menu."""
        try:
            self.click(UniversitiesPageLocators.MENU_TOGGLE)
        except Exception:
            pass
        time.sleep(0.5)
        self.click(UniversitiesPageLocators.NAV_UNIVERSITIES)
        self.wait_for_cards()

    def wait_for_cards(self) -> None:
        """Wait until at least one university card is visible."""
        self.wait.until(lambda d: len(d.find_elements(*UniversitiesPageLocators.UNIVERSITY_CARD)) > 0)

    def get_cards(self) -> List[WebElement]:
        """Get all university cards on the page."""
        try:
            self.wait_for_cards()
            cards = self.find_elements(UniversitiesPageLocators.UNIVERSITY_CARD)
            if cards:
                try:
                    self.scroll_to_element(cards[0])
                except Exception:
                    pass
            return cards
        except TimeoutException:
            return []

    def card_has_required_fields(self, card: WebElement) -> bool:
        """Check that a card has image, name, and description."""
        try:
            img = card.find_element(*UniversitiesPageLocators.UNIVERSITY_CARD_IMAGE)
            if not (img.get_attribute("src") or img.get_attribute("srcset")):
                return False
        except Exception:
            return False

        try:
            name = card.find_element(*UniversitiesPageLocators.UNIVERSITY_CARD_NAME).text.strip()
            desc = card.find_element(*UniversitiesPageLocators.UNIVERSITY_CARD_DESC).text.strip()
        except Exception:
            return False

        return bool(name and desc)

    def search_university(self, query: str) -> None:
        """Type into filter input."""
        field = self.wait_for_visible(UniversitiesPageLocators.FILTER_INPUT)
        field.clear()
        field.send_keys(query)
        time.sleep(1.5)

    def clear_search(self) -> None:
        """Clear filter input."""
        try:
            field = self.find_element(UniversitiesPageLocators.FILTER_INPUT)
            field.clear()
            time.sleep(1)
        except Exception:
            pass

    def change_sort_order(self) -> None:
        """Attempt to switch sort option (e.g., A->Z to Z->A)."""
        try:
            btn = self.wait_for_clickable(UniversitiesPageLocators.SORT_BUTTON)
            btn.click()
            time.sleep(1)
            options = self.driver.find_elements(By.CSS_SELECTOR, "[role='option']")
            if len(options) > 1:
                options[1].click()
            else:
                btn.send_keys(Keys.ARROW_DOWN)
                time.sleep(0.6)
                btn.send_keys(Keys.ENTER)
            time.sleep(1.2)
        except Exception:
            pass

    def open_card_in_new_tab(self, href: str) -> None:
        """Open a university link in a new tab."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    def get_card_href(self, card: WebElement) -> str:
        """Get the href from a university card."""
        try:
            return self.driver.execute_script(
                "return arguments[0].closest('a') ? arguments[0].closest('a').href : '';",
                card,
            )
        except Exception:
            return ""

    def open_first_university(self) -> str:
        """Open the first university card in a new tab and return the href."""
        cards = self.get_cards()
        if not cards:
            return ""
        href = self.get_card_href(cards[0])
        if href:
            self.open_card_in_new_tab(href)
        return href

    def search_and_open_university(self, query: str) -> str:
        """Search for a university and open the first result in new tab."""
        self.search_university(query)
        time.sleep(1.5)
        cards = self.get_cards()
        if not cards:
            return ""
        href = self.get_card_href(cards[0])
        if href:
            self.open_card_in_new_tab(href)
        return href

    def click_load_more(self) -> bool:
        """Click the Load More button if present."""
        try:
            btn = self.wait_for_clickable(UniversitiesPageLocators.LOAD_MORE_BUTTON, timeout=5)
            self.scroll_to_element(btn)
            btn.click()
            time.sleep(2)
            return True
        except Exception:
            return False
