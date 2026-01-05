"""
News & Resources listing page interactions (Section 7).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import NewsPageLocators


class NewsPage(BasePage):
    """Encapsulates navigation and assertions for the News & Resources listing."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open News & Resources via hamburger menu."""
        try:
            self.click(NewsPageLocators.MENU_TOGGLE)
        except Exception:
            pass
        time.sleep(0.5)
        self.click(NewsPageLocators.NAV_NEWS)
        time.sleep(2)
        self.wait_for_cards()

    def wait_for_cards(self) -> None:
        """Wait until at least one article card is visible."""
        self.wait.until(lambda d: len(d.find_elements(*NewsPageLocators.ARTICLE_CARD)) > 0)

    def get_cards(self) -> List[WebElement]:
        """Get all article cards on the page."""
        try:
            self.wait_for_cards()
            cards = self.find_elements(NewsPageLocators.ARTICLE_CARD)
            return cards
        except TimeoutException:
            return []

    def card_has_required_fields(self, card: WebElement) -> bool:
        """Check that a card has image and title."""
        try:
            img = card.find_element(*NewsPageLocators.ARTICLE_CARD_IMAGE)
            if not (img.get_attribute("src") or img.get_attribute("srcset")):
                return False
        except Exception:
            return False

        try:
            title = card.find_element(*NewsPageLocators.ARTICLE_CARD_TITLE).text.strip()
            return bool(title)
        except Exception:
            return False

    def get_card_href(self, card: WebElement) -> str:
        """Get the href from an article card."""
        try:
            return card.get_attribute("href") or ""
        except Exception:
            return ""

    def open_card_in_new_tab(self, href: str) -> None:
        """Open an article link in a new tab."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    def open_first_article(self) -> str:
        """Open the first article card in a new tab and return the href."""
        cards = self.get_cards()
        if not cards:
            return ""
        href = self.get_card_href(cards[0])
        if href:
            self.open_card_in_new_tab(href)
        return href
