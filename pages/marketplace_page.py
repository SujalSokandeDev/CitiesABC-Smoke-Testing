"""
Marketplace page interactions (Section 9).
"""
import time
from typing import List, Dict, Optional

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import MarketplacePageLocators


class MarketplacePage(BasePage):
    """Encapsulates navigation and checks for the Marketplace page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_via_menu(self) -> None:
        """Open Marketplace via hamburger menu."""
        try:
            self.click(MarketplacePageLocators.MENU_TOGGLE)
        except Exception:
            pass
        time.sleep(0.5)
        self.click(MarketplacePageLocators.NAV_MARKETPLACE)
        time.sleep(4)
        self.wait_for_page_ready()

    def wait_for_page_ready(self) -> None:
        """Wait until page title and product grid are present."""
        try:
            self.wait_for_visible(MarketplacePageLocators.PAGE_TITLE, timeout=15)
        except TimeoutException:
            pass
        # Scroll to trigger lazy loading
        try:
            self.driver.execute_script("window.scrollTo(0, 400);")
        except Exception:
            pass
        time.sleep(2)
        # Wait for product cards to load
        try:
            self.wait.until(lambda d: len(d.find_elements(*MarketplacePageLocators.PRODUCT_CARD)) > 0)
        except TimeoutException:
            pass

    def page_title_visible(self) -> bool:
        """Check if page title is visible."""
        try:
            title = self.find_element(MarketplacePageLocators.PAGE_TITLE)
            return title is not None and title.is_displayed()
        except Exception:
            return False

    # Product cards
    def get_cards(self) -> List[WebElement]:
        """Get all product cards on the page."""
        try:
            self.driver.execute_script("window.scrollTo(0, 500);")
            time.sleep(1)
            cards = self.find_elements(MarketplacePageLocators.PRODUCT_CARD)
            return cards
        except Exception:
            return []

    def card_meta(self, card: WebElement) -> Dict[str, Optional[str]]:
        """Extract basic meta from a product card."""
        def text_or_empty(locator):
            try:
                return card.find_element(*locator).text.strip()
            except Exception:
                return ""

        href = card.get_attribute("href") or ""
        title = text_or_empty(MarketplacePageLocators.CARD_TITLE)
        price = text_or_empty(MarketplacePageLocators.CARD_PRICE)
        img_src = ""
        try:
            img = card.find_element(*MarketplacePageLocators.CARD_IMAGE)
            img_src = img.get_attribute("src") or img.get_attribute("srcset") or ""
        except Exception:
            pass

        return {
            "href": href,
            "title": title,
            "price": price,
            "img": img_src,
        }

    # Filter dropdowns
    def get_product_type_dropdown(self) -> Optional[WebElement]:
        try:
            return self.wait_for_visible(MarketplacePageLocators.PRODUCT_TYPE_DROPDOWN, timeout=5)
        except TimeoutException:
            return None

    def get_sort_order_dropdown(self) -> Optional[WebElement]:
        try:
            return self.wait_for_visible(MarketplacePageLocators.SORT_ORDER_DROPDOWN, timeout=5)
        except TimeoutException:
            return None

    def get_country_dropdown(self) -> Optional[WebElement]:
        try:
            return self.wait_for_visible(MarketplacePageLocators.COUNTRY_DROPDOWN, timeout=5)
        except TimeoutException:
            return None

    def click_dropdown(self, dropdown: WebElement) -> None:
        """Click a dropdown to open it."""
        try:
            dropdown.click()
            time.sleep(0.5)
        except Exception:
            pass

    def get_dropdown_options(self) -> List[WebElement]:
        """Get dropdown options after opening a dropdown."""
        try:
            return self.find_elements(MarketplacePageLocators.DROPDOWN_OPTION)
        except Exception:
            return []

    # Load More
    def get_load_more_button(self) -> Optional[WebElement]:
        try:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            return self.wait_for_visible(MarketplacePageLocators.LOAD_MORE_BUTTON, timeout=5)
        except TimeoutException:
            return None

    def click_load_more(self) -> int:
        """Click Load More and return the card count change."""
        initial_count = len(self.get_cards())
        btn = self.get_load_more_button()
        if btn:
            try:
                btn.click()
                time.sleep(3)
            except Exception:
                pass
        final_count = len(self.get_cards())
        return final_count - initial_count

    def open_card_in_new_tab(self, href: str) -> None:
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)
