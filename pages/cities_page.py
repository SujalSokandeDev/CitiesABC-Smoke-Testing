"""
Cities listing page interactions (Section 4).
"""
import time
from typing import List, Dict, Optional

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from pages.locators import CitiesPageLocators


class CitiesPage(BasePage):
    """Encapsulates navigation and assertions for the Cities listing."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open Cities via hamburger menu."""
        try:
            self.click(CitiesPageLocators.MENU_TOGGLE)
        except Exception:
            pass
        self.click(CitiesPageLocators.NAV_CITIES)
        self.wait_for_cards()

    def wait_for_cards(self) -> None:
        """Wait until at least one city card is visible."""
        self.wait.until(lambda d: len(d.find_elements(*CitiesPageLocators.CITY_CARD)) > 0)

    def get_cards(self) -> List[WebElement]:
        try:
            self.wait_for_cards()
            cards = self.find_elements(CitiesPageLocators.CITY_CARD)
            if cards:
                try:
                    self.scroll_to_element(cards[0])
                except Exception:
                    pass
            return cards
        except TimeoutException:
            return []

    def card_has_required_fields(self, card: WebElement) -> bool:
        """Check that a card has image, name, description, and 4 stat values."""
        try:
            img = card.find_element(*CitiesPageLocators.CITY_CARD_IMAGE)
            if not (img.get_attribute("src") or img.get_attribute("srcset")):
                return False
        except Exception:
            return False

        try:
            name = card.find_element(*CitiesPageLocators.CITY_CARD_NAME).text.strip()
            desc = card.find_element(*CitiesPageLocators.CITY_CARD_DESC).text.strip()
        except Exception:
            return False

        if not name or not desc:
            return False

        stats = card.find_elements(*CitiesPageLocators.CITY_CARD_STAT_VALUES)
        return len(stats) >= 4 and all((s.text or "").strip() for s in stats[:4])

    def search_city(self, query: str) -> None:
        """Type into filter input."""
        field = self.wait_for_visible(CitiesPageLocators.FILTER_INPUT)
        field.clear()
        field.send_keys(query)
        time.sleep(1.5)

    def clear_search(self) -> None:
        """Clear filter input."""
        try:
            field = self.find_element(CitiesPageLocators.FILTER_INPUT)
            field.clear()
            time.sleep(1)
        except Exception:
            pass

    def click_sort_toggle(self) -> None:
        """Click the sort combobox button."""
        try:
            btn = self.wait_for_clickable(CitiesPageLocators.SORT_BUTTON)
            btn.click()
        except Exception:
            pass

    def change_sort_order(self) -> None:
        """Attempt to switch sort option (e.g., A->Z to Z->A)."""
        try:
            btn = self.wait_for_clickable(CitiesPageLocators.SORT_BUTTON)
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
        """Open a city link in a new tab."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    def open_first_city(self) -> str:
        """Open the first city card in a new tab and return the href."""
        cards = self.get_cards()
        if not cards:
            return ""
        href = self.driver.execute_script(
            "return arguments[0].closest('a') ? arguments[0].closest('a').href : '';",
            cards[0],
        )
        if href:
            self.open_card_in_new_tab(href)
        return href
