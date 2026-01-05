"""
Rankings/Lists listing page interactions (Section 6).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.locators import RankingsPageLocators


class RankingsPage(BasePage):
    """Encapsulates navigation and assertions for the Rankings/Lists listing."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open Rankings/Lists via hamburger menu."""
        try:
            self.click(RankingsPageLocators.MENU_TOGGLE)
        except Exception:
            pass
        time.sleep(0.5)
        self.click(RankingsPageLocators.NAV_RANKINGS)
        time.sleep(2)
        self.wait_for_cards()

    def wait_for_cards(self) -> None:
        """Wait until at least one ranking card is visible."""
        self.wait.until(lambda d: len(d.find_elements(*RankingsPageLocators.RANKING_CARD)) > 0)

    def get_cards(self) -> List[WebElement]:
        """Get all ranking cards on the page."""
        try:
            self.wait_for_cards()
            cards = self.find_elements(RankingsPageLocators.RANKING_CARD)
            if cards:
                try:
                    self.scroll_to_element(cards[0])
                except Exception:
                    pass
            return cards
        except TimeoutException:
            return []

    def card_has_required_fields(self, card: WebElement) -> bool:
        """Check that a card has image and title."""
        try:
            img = card.find_element(*RankingsPageLocators.RANKING_CARD_IMAGE)
            if not (img.get_attribute("src") or img.get_attribute("srcset")):
                return False
        except Exception:
            return False

        try:
            title = card.find_element(*RankingsPageLocators.RANKING_CARD_TITLE).text.strip()
            return bool(title)
        except Exception:
            return False

    def open_card_in_new_tab(self, href: str) -> None:
        """Open a ranking link in a new tab."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    def get_card_href(self, card: WebElement) -> str:
        """Get the href from a ranking card."""
        try:
            return self.driver.execute_script(
                "return arguments[0].closest('a') ? arguments[0].closest('a').href : '';",
                card,
            )
        except Exception:
            return ""

    def open_first_ranking(self) -> str:
        """Open the first ranking card in a new tab and return the href."""
        cards = self.get_cards()
        if not cards:
            return ""
        href = self.get_card_href(cards[0])
        if href:
            self.open_card_in_new_tab(href)
        return href
