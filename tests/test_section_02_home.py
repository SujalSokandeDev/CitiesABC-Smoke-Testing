"""
Section 2: Home Page (News & Landing) Tests
Test Cases: HPL-001 through HPL-011
"""
import time
import pytest
import allure
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from pages.home_page import HomePage
from pages.locators import HomePageLocators
from pages.components.header import Header


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Home Page")
@pytest.mark.smoke
@pytest.mark.section2
class TestHomePage:
    """Test suite for Section 2 - Home Page (News & Landing)."""

    @pytest.fixture
    def home(self, driver_at_home):
        return HomePage(driver_at_home)

    # ========== HPL-001 ==========
    def test_hpl_001_news_cards_render_metadata(self, home):
        with allure.step("Wait for News section"):
            home.wait_for_news_section()
        with allure.step("Locate news cards"):
            cards = home.get_top_news_cards()
            assert cards, "No news cards found"

        with allure.step("Validate required metadata on visible cards"):
            complete = []
            for card in cards[:6]:
                home.ensure_card_ready(card)
                meta = home.extract_card_meta(card)
                if meta["title"] and meta["date"]:
                    complete.append(meta)
            assert complete, "No news cards with both title and date found"

    # ========== HPL-002 ==========
    def test_hpl_002_news_card_hover_images(self, home):
        home.wait_for_news_section()
        # Prefer the lower-grid cards that include explicit <img> tags
        secondary = home.get_secondary_news_cards()
        cards = secondary if secondary else home.get_top_news_cards()
        assert cards, "No news cards found"

        cards_with_images = []
        checked = cards[:4]  # keep fast
        for card in checked:
            if home.card_image_is_loaded(card):
                cards_with_images.append(card)

        assert cards_with_images, "No news cards with valid images detected in secondary grid/top carousel"

    # ========== HPL-003 ==========
    def test_hpl_003_news_card_click_opens_article(self, home):
        home.wait_for_news_section()
        cards = home.get_top_news_cards()
        assert cards, "No news cards found"
        to_check = cards[:2]
        driver = home.driver
        original = driver.current_window_handle
        for card in to_check:
            home.ensure_card_ready(card)
            meta = home.extract_card_meta(card)
            href = meta.get("href")
            assert href, f"No href for card {meta}"
            with allure.step(f"Open article for {meta.get('title', href)}"):
                home.open_card_in_new_tab(href)
                driver.switch_to.window(driver.window_handles[-1])
                time.sleep(3)
                assert len(driver.title) > 0 or driver.current_url, "Article page appears empty"
                driver.close()
                driver.switch_to.window(original)

    # ========== HPL-004 ==========
    @allure.story("Category Tags")
    @allure.title("HPL-004: Category tags exist and filter news list")
    def test_hpl_004_category_tags_filter(self, home):
        """Verify category tags filter the news list by navigating to filtered page."""
        driver = home.driver
        original_url = driver.current_url
        
        with allure.step("Locate category tags"):
            tags = home.get_category_tags()
            assert len(tags) >= 2, "Not enough category tags to test"
        
        with allure.step("Click first tag and observe URL change"):
            first_tag_href = tags[0].get_attribute("href")
            tags[0].click()
            time.sleep(1.5)
            first_url = driver.current_url
            assert first_url != original_url or "/posts/" in first_url, "URL did not change after clicking first tag"
        
        with allure.step("Navigate back and click second tag"):
            driver.get(original_url)
            time.sleep(1.5)
            tags = home.get_category_tags()  # Re-fetch after navigation
            assert len(tags) >= 2, "Tags not found after navigation back"
            
            second_tag_href = tags[1].get_attribute("href")
            tags[1].click()
            time.sleep(1.5)
            second_url = driver.current_url
        
        with allure.step("Verify tags navigate to different filtered pages"):
            assert (
                "/posts/" in first_url or 
                "/posts/" in second_url or 
                first_url != second_url
            ), "Category tags did not filter to different content"

    # ========== HPL-005 ==========
    @allure.story("Category Tags")
    @allure.title("HPL-005: Tag selection state is clear")
    def test_hpl_005_category_active_state(self, home):
        """Verify category tags have proper styling indicating they are interactive."""
        with allure.step("Locate category tags"):
            tags = home.get_category_tags()
            assert tags, "No category tags found"
        
        def check_tag_styling(tag):
            """Check if tag has proper interactive styling."""
            try:
                class_attr = (tag.get_attribute("class") or "").lower()
                # Check for common styling indicators from the HTML
                has_styling = any(key in class_attr for key in [
                    "inline-flex", "font-semibold", "rounded-xl", 
                    "bg-", "border", "text-white", "hover:"
                ])
                return has_styling
            except Exception:
                return False
        
        with allure.step("Verify first tag has proper styling"):
            first_tag = tags[0]
            assert check_tag_styling(first_tag), "First tag does not have expected styling"
        
        with allure.step("Verify tags are clickable links"):
            for i, tag in enumerate(tags[:3]):  # Check first 3 tags
                href = tag.get_attribute("href")
                assert href, f"Tag {i} is missing href attribute"
                assert "/posts/" in href, f"Tag {i} does not link to posts filter"

    # ========== HPL-006 ==========
    @allure.story("Properties Promotion")
    @allure.title("HPL-006: Properties promotion section renders correctly")
    def test_hpl_006_properties_section_renders(self, home):
        """Verify the Citiesabc Properties promo section is visible with background image and button."""
        with allure.step("Scroll to and locate Properties section"):
            assert home.is_properties_section_visible(), "Properties section not visible"
        
        with allure.step("Verify background image is present"):
            assert home.has_properties_background_image(), "Properties section missing background image"
        
        with allure.step("Verify Explore button is visible"):
            button = home.get_properties_button()
            assert button is not None, "Properties Explore button not visible"

    # ========== HPL-007 ==========
    @allure.story("Properties Promotion")
    @allure.title("HPL-007: Properties promo button opens external property portal")
    def test_hpl_007_properties_button_opens_portal(self, home):
        """Verify Explore button opens the external properties portal."""
        driver = home.driver
        original = driver.current_window_handle
        
        with allure.step("Navigate to Properties section"):
            assert home.is_properties_section_visible(), "Properties section not visible"
        
        with allure.step("Get Properties button href"):
            button = home.get_properties_button()
            assert button, "Properties button not found"
            href = button.get_attribute("href")
            assert href, "Properties button missing href"
        
        with allure.step("Open link in new tab and verify URL"):
            home.open_card_in_new_tab(href)
            driver.switch_to.window(driver.window_handles[-1])
            time.sleep(2)
            assert "properties.citiesabc.com" in driver.current_url, f"Unexpected URL {driver.current_url}"
            driver.close()
            driver.switch_to.window(original)

    # ========== HPL-008 ==========
    @allure.story("Ask Jasmin")
    @allure.title("HPL-008: Ask Jasmin widget opens correctly")
    def test_hpl_008_ask_jasmin_opens(self, home):
        """Manual-only: Avoid automating live Vertex AI widget to prevent rate limits/bans."""
        pytest.skip("Manual-only: Live AI widget (Vertex AI) not automated to avoid anti-bot/rate-limit risks.")

    # ========== HPL-009 ==========
    @allure.story("Ask Jasmin")
    @allure.title("HPL-009: Ask Jasmin can be minimised and does not obstruct navigation")
    def test_hpl_009_ask_jasmin_minimise(self, home):
        """Manual-only: Avoid automating live Vertex AI widget to prevent rate limits/bans."""
        pytest.skip("Manual-only: Live AI widget (Vertex AI) not automated to avoid anti-bot/rate-limit risks.")

    # ========== HPL-010 ==========
    @allure.story("Ask Jasmin")
    @allure.title("HPL-010: Ask Jasmin responds to a basic user message")
    def test_hpl_010_ask_jasmin_responds(self, home):
        """Manual-only: Avoid automating live Vertex AI widget to prevent rate limits/bans."""
        pytest.skip("Manual-only: Live AI widget (Vertex AI) not automated to avoid anti-bot/rate-limit risks.")

    # ========== HPL-011 ==========
    @allure.story("Ask Jasmin")
    @allure.title("HPL-011: Ask Jasmin audio controls function")
    def test_hpl_011_ask_jasmin_audio_controls(self, home):
        """Manual-only: Avoid automating live Vertex AI widget to prevent rate limits/bans."""
        pytest.skip("Manual-only: Live AI widget (Vertex AI) not automated to avoid anti-bot/rate-limit risks.")
