"""
Experiences page interactions (Section 8).
"""
import time
from typing import List, Dict, Optional

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from pages.locators import ExperiencesPageLocators


class ExperiencesPage(BasePage):
    """Encapsulates navigation and checks for the Experiences page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open Experiences via hamburger menu."""
        try:
            self.click(ExperiencesPageLocators.MENU_TOGGLE)
        except Exception:
            pass
        time.sleep(0.5)
        self.click(ExperiencesPageLocators.NAV_EXPERIENCES)
        time.sleep(4)
        self.wait_for_page_ready()

    def wait_for_page_ready(self) -> None:
        """Wait until search form and grid are present."""
        # Wait for form
        try:
            self.wait_for_visible(ExperiencesPageLocators.SEARCH_FORM, timeout=15)
        except TimeoutException:
            pass
        # Wait for location input specifically
        try:
            self.wait_for_visible(ExperiencesPageLocators.LOCATION_INPUT, timeout=10)
        except TimeoutException:
            pass
        # Scroll to trigger lazy loading
        try:
            self.driver.execute_script("window.scrollTo(0, 400);")
        except Exception:
            pass
        time.sleep(2)
        # Wait for cards to load
        try:
            self.wait.until(lambda d: len(d.find_elements(*ExperiencesPageLocators.EXPERIENCE_CARD)) > 0)
        except TimeoutException:
            pass

    # Search fields
    def get_location_input(self) -> Optional[WebElement]:
        try:
            return self.wait_for_visible(ExperiencesPageLocators.LOCATION_INPUT, timeout=8)
        except TimeoutException:
            return None

    def get_date_button(self) -> Optional[WebElement]:
        try:
            return self.find_element(ExperiencesPageLocators.DATE_BUTTON)
        except Exception:
            return None

    def get_currency_combobox(self) -> Optional[WebElement]:
        try:
            return self.find_element(ExperiencesPageLocators.CURRENCY_COMBO)
        except Exception:
            return None

    def get_people_input(self) -> Optional[WebElement]:
        try:
            return self.find_element(ExperiencesPageLocators.PEOPLE_INPUT)
        except Exception:
            return None

    def get_tour_type_combobox(self) -> Optional[WebElement]:
        try:
            return self.find_element(ExperiencesPageLocators.TOUR_TYPE_COMBO)
        except Exception:
            return None

    def search_location(self, query: str) -> None:
        """Search for a location."""
        field = self.wait_for_visible(ExperiencesPageLocators.LOCATION_INPUT, timeout=8)
        field.clear()
        field.send_keys(query)
        field.send_keys(Keys.ENTER)
        time.sleep(3)

    # Cards
    def get_cards(self) -> List[WebElement]:
        """Get all experience cards on the page."""
        try:
            # Scroll down to load more cards
            self.driver.execute_script("window.scrollTo(0, 500);")
            time.sleep(1)
            cards = self.find_elements(ExperiencesPageLocators.EXPERIENCE_CARD)
            return cards
        except Exception:
            return []

    def card_meta(self, card: WebElement) -> Dict[str, Optional[str]]:
        """Extract basic meta from a card."""
        def text_or_empty(locator):
            try:
                return card.find_element(*locator).text.strip()
            except Exception:
                return ""

        href = card.get_attribute("href") or ""
        title = text_or_empty(ExperiencesPageLocators.CARD_TITLE)
        price = text_or_empty(ExperiencesPageLocators.CARD_PRICE)
        rating = text_or_empty(ExperiencesPageLocators.CARD_RATING)
        duration = text_or_empty(ExperiencesPageLocators.CARD_DURATION)
        img_src = ""
        try:
            img = card.find_element(*ExperiencesPageLocators.CARD_IMAGE)
            img_src = img.get_attribute("src") or img.get_attribute("srcset") or ""
        except Exception:
            pass

        return {
            "href": href,
            "title": title,
            "price": price,
            "rating": rating,
            "duration": duration,
            "img": img_src,
        }

    def find_book_button(self, card: WebElement) -> Optional[WebElement]:
        try:
            return card.find_element(*ExperiencesPageLocators.BOOK_BUTTON)
        except Exception:
            return None

    def open_card_in_new_tab(self, href: str) -> None:
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)
