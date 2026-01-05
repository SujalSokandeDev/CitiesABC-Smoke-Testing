"""
Home Page component interactions for Section 2 (Home / News & Landing).
"""
from typing import List, Dict, Optional

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from pages.base_page import BasePage
from pages.locators import HomePageLocators


class HomePage(BasePage):
    """Encapsulates interactions with the home page news/landing areas."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def wait_for_news_section(self) -> None:
        """Wait for the News section heading to be visible."""
        header = self.wait_for_visible(HomePageLocators.NEWS_HEADER)
        self.scroll_to_element(header)

    # ---------- News cards ----------
    def get_top_news_cards(self) -> List[WebElement]:
        """Return all visible top news card elements."""
        try:
            container = self.wait_for_visible(HomePageLocators.NEWS_CARDS_CONTAINER)
            self.scroll_to_element(container)
            # Wait until at least one card is present
            self.wait.until(lambda d: len(d.find_elements(*HomePageLocators.NEWS_CARD)) > 0)
        except TimeoutException:
            return []
        return self.find_elements(HomePageLocators.NEWS_CARD)

    def get_secondary_news_cards(self) -> List[WebElement]:
        """Return article cards from secondary grid sections below the carousel."""
        try:
            self.wait.until(
                lambda d: len(d.find_elements(*HomePageLocators.SECONDARY_NEWS_CARD)) > 0
            )
            cards = self.find_elements(HomePageLocators.SECONDARY_NEWS_CARD)
            if cards:
                try:
                    self.scroll_to_element(cards[0])
                except Exception:
                    pass
            return cards
        except TimeoutException:
            return []

    def extract_card_meta(self, card: WebElement) -> Dict[str, Optional[str]]:
        """Extract title/date/category/href for a single card."""
        title_el = None
        date_el = None
        category_el = None
        href = None
        try:
            href_el = card.find_element(*HomePageLocators.CARD_LINK)
            href = href_el.get_attribute("href")
        except NoSuchElementException:
            href = None
        try:
            title_el = card.find_element(*HomePageLocators.CARD_TITLE)
        except NoSuchElementException:
            pass
        try:
            date_el = card.find_element(*HomePageLocators.CARD_DATE)
        except NoSuchElementException:
            pass
        # Category is optional per DOM; try common patterns
        try:
            category_el = card.find_element(*HomePageLocators.CARD_CATEGORY)
        except NoSuchElementException:
            category_el = None

        return {
            "title": title_el.text.strip() if title_el else None,
            "date": date_el.text.strip() if date_el else None,
            "category": category_el.text.strip() if category_el else None,
            "href": href,
        }

    def card_image_is_loaded(self, card: WebElement) -> bool:
        """Check if a card has an image source (lenient: src, srcset, or background-image)."""
        try:
            images = card.find_elements(*HomePageLocators.CARD_IMAGE)
        except Exception:
            images = []

        for img in images:
            src = (img.get_attribute("src") or "").strip()
            srcset = (img.get_attribute("srcset") or "").strip()
            if src or srcset:
                return True
            try:
                natural_width = self.driver.execute_script("return arguments[0].naturalWidth;", img)
                if natural_width and natural_width > 0:
                    return True
            except Exception:
                pass

        # Fallback: background-image on the card itself
        style = (card.get_attribute("style") or "").lower()
        return "background-image" in style

    def ensure_card_ready(self, card: WebElement, timeout: int = 8) -> None:
        """Ensure a card is scrolled into view and has non-empty title text."""
        try:
            self.scroll_to_element(card)
        except Exception:
            pass
        try:
            self.wait.until(
                lambda d: (card.find_element(*HomePageLocators.CARD_TITLE).text or "").strip() != "",
                f"Card title still empty after wait",
            )
        except Exception:
            # If title is still empty, best-effort no-op
            pass

    def open_card_in_new_tab(self, href: str) -> None:
        """Open a card href in a new tab without losing context."""
        self.driver.execute_script("window.open(arguments[0], '_blank');", href)

    # ---------- Category tags ----------
    def get_category_tags(self) -> List[WebElement]:
        try:
            row = self.wait_for_visible(HomePageLocators.CATEGORY_TAG_ROW)
            try:
                self.scroll_to_element(row)
            except Exception:
                pass
        except TimeoutException:
            return []
        return self.find_elements(HomePageLocators.CATEGORY_TAG)

    # ---------- Properties promo ----------
    def is_properties_section_visible(self) -> bool:
        """Check if Properties promo section is visible."""
        try:
            section = self.wait_for_visible(HomePageLocators.PROPERTIES_SECTION, timeout=10)
            self.scroll_to_element(section)
            return True
        except TimeoutException:
            return False

    def get_properties_section_style(self) -> str:
        """Get the style attribute of the properties background container."""
        try:
            bg_container = self.wait_for_visible(HomePageLocators.PROPERTIES_BACKGROUND, timeout=5)
            return bg_container.get_attribute("style") or ""
        except TimeoutException:
            return ""

    def has_properties_background_image(self) -> bool:
        """Check if properties section has a background image loaded."""
        style = self.get_properties_section_style()
        return "background-image" in style.lower() and "url(" in style.lower()

    def get_properties_button(self):
        """Get the Properties explore button element."""
        try:
            return self.wait_for_visible(HomePageLocators.PROPERTIES_BUTTON, timeout=5)
        except TimeoutException:
            return None

    def click_properties_button(self) -> None:
        """Click the Properties explore button."""
        self.click(HomePageLocators.PROPERTIES_BUTTON)

    # ---------- Ask Jasmin ----------
    def is_ask_jasmin_toggle_visible(self) -> bool:
        """Check if Ask Jasmin floating button is present."""
        return self.is_element_visible(HomePageLocators.ASK_JASMIN_TOGGLE)

    def open_ask_jasmin(self) -> None:
        """Open the Ask Jasmin chat widget."""
        toggle = self.wait_for_clickable(HomePageLocators.ASK_JASMIN_TOGGLE)
        toggle.click()
        self.wait_for_visible(HomePageLocators.ASK_JASMIN_WIDGET, timeout=10)

    def minimize_ask_jasmin(self) -> None:
        """Minimize/close the Ask Jasmin widget using the minimize button."""
        minimize_btn = self.wait_for_clickable(HomePageLocators.ASK_JASMIN_MINIMIZE)
        minimize_btn.click()

    def is_ask_jasmin_open(self) -> bool:
        """Check if Ask Jasmin widget is currently open."""
        return self.is_element_visible(HomePageLocators.ASK_JASMIN_WIDGET)

    def send_ask_jasmin_message(self, text: str) -> None:
        """Type and send a message in Ask Jasmin chat."""
        input_box = self.wait_for_visible(HomePageLocators.ASK_JASMIN_INPUT)
        input_box.clear()
        input_box.send_keys(text)
        send_btn = self.wait_for_clickable(HomePageLocators.ASK_JASMIN_SEND)
        send_btn.click()

    def click_ask_jasmin_audio(self) -> None:
        """Click the audio/speaker control in Ask Jasmin widget."""
        audio_btn = self.wait_for_clickable(HomePageLocators.ASK_JASMIN_AUDIO)
        audio_btn.click()

    def is_ask_jasmin_audio_visible(self) -> bool:
        """Check if audio control is visible in Ask Jasmin widget."""
        return self.is_element_visible(HomePageLocators.ASK_JASMIN_AUDIO)
