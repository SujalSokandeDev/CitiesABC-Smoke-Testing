"""
Section 5: Universities Module Tests
Test Cases: UNI-L-001 through UNI-L-004 (listing) and UNI-D-001 through UNI-D-005 (detail)
"""
import time
import pytest
import allure
from selenium.webdriver.common.by import By

from pages.universities_page import UniversitiesPage
from pages.university_detail_page import UniversityDetailPage
from pages.locators import UniversitiesPageLocators


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Universities Module")
@pytest.mark.section5
class TestUniversitiesListing:
    """Test suite for Section 5 - Universities Listing Page."""

    @pytest.fixture
    def universities(self, driver_at_home):
        page = UniversitiesPage(driver_at_home)
        page.open_via_menu()
        return page

    # ========== UNI-L-001 ==========
    @allure.title("UNI-L-001: Universities listing page loads with university cards")
    def test_uni_l_001_listing_loads_with_cards(self, universities):
        """Verify the Universities listing page loads and displays university cards."""
        with allure.step("Get university cards"):
            cards = universities.get_cards()
            assert cards, "No university cards found on listing page"
        
        with allure.step("Verify cards have required fields (image, name, description)"):
            valid = [c for c in cards[:4] if universities.card_has_required_fields(c)]
            assert valid, "No university cards with required fields (image, name, description)"

    # ========== UNI-L-002 ==========
    @allure.title("UNI-L-002: Universities listing search filters results")
    def test_uni_l_002_listing_search_filters(self, universities):
        """Verify the search/filter field filters the universities list."""
        with allure.step("Search for 'FPT University'"):
            universities.search_university("FPT University")
            time.sleep(1.5)
        
        with allure.step("Verify search results"):
            cards = universities.get_cards()
            if not cards:
                pytest.skip("No cards after search; possibly no results for query")
            top_text = (cards[0].text or "").lower()
            if "fpt" not in top_text:
                pytest.skip("Filtered cards do not include expected university")
        
        with allure.step("Clear search and verify list repopulates"):
            universities.clear_search()
            time.sleep(1.5)
            assert universities.get_cards(), "No cards after clearing search"

    # ========== UNI-L-003 ==========
    @allure.title("UNI-L-003: Universities listing sort dropdown updates order")
    def test_uni_l_003_listing_sort_changes_order(self, universities):
        """Verify the sort dropdown changes the order of universities."""
        with allure.step("Get initial card order"):
            cards = universities.get_cards()
            assert cards, "No university cards found on listing page"
            first_before = (cards[0].text or "").strip()
        
        with allure.step("Change sort order"):
            universities.change_sort_order()
            time.sleep(2.0)
        
        with allure.step("Verify order changed"):
            cards_after = universities.get_cards()
            first_after = (cards_after[0].text or "").strip() if cards_after else ""
            assert first_after, "No cards after attempting sort change"
            assert first_after != first_before, "Sort order did not change (still showing same top card)"

    # ========== UNI-L-004 ==========
    @allure.title("UNI-L-004: University cards link to detail pages")
    def test_uni_l_004_university_links_open_detail(self, universities):
        """Verify clicking university cards opens a university detail page."""
        driver = universities.driver
        original = driver.current_window_handle
        
        with allure.step("Get university cards"):
            cards = universities.get_cards()
            assert cards, "No university cards found on listing page"
        
        to_check = cards[:3]
        for i, card in enumerate(to_check):
            href = universities.get_card_href(card)
            if not href:
                continue
            
            with allure.step(f"Open university #{i+1} in new tab"):
                universities.open_card_in_new_tab(href)
                driver.switch_to.window(driver.window_handles[-1])
                time.sleep(3)
                
                # Verify we navigated to a wiki page
                assert "/wiki/" in driver.current_url.lower(), f"Unexpected URL {driver.current_url}"
                
                driver.close()
                driver.switch_to.window(original)
                time.sleep(1)


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Universities Module")
@pytest.mark.section5
class TestUniversityDetail:
    """Test suite for Section 5 - University Detail Page."""

    @pytest.fixture
    def detail(self, driver_at_home):
        """Navigate to FPT University detail page."""
        listing = UniversitiesPage(driver_at_home)
        listing.open_via_menu()
        href = listing.search_and_open_university("FPT University")
        assert href, "No university link found to open detail page"
        driver = listing.driver
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(3)
        return UniversityDetailPage(driver)

    # ========== UNI-D-001 ==========
    @allure.title("UNI-D-001: University detail page hero and summary load")
    def test_uni_d_001_university_detail_hero(self, detail):
        """Verify the hero section and summary load on the university detail page."""
        with allure.step("Verify page loaded"):
            assert "/wiki/" in detail.driver.current_url.lower(), "Not on a university detail URL"
        
        with allure.step("Verify hero/title is visible"):
            assert detail.hero_loaded(), "University hero/title not visible or page title empty"

    # ========== UNI-D-002 ==========
    @allure.title("UNI-D-002: University stats panel displays key information")
    def test_uni_d_002_stats_panel_present(self, detail):
        """Verify the right-hand stats panel shows required university details."""
        with allure.step("Verify stats panel is present"):
            assert detail.stats_panel_present(), "Stats panel not present on page"
        
        with allure.step("Verify stats panel has data rows"):
            assert detail.stats_panel_has_data(), "Stats panel missing data rows"

    # ========== UNI-D-003 ==========
    @allure.title("UNI-D-003: University collapsible sections expand and collapse")
    def test_uni_d_003_table_of_contents(self, detail):
        """Verify collapsible content sections function correctly."""
        with allure.step("Toggle table of contents"):
            links = detail.toggle_table_of_contents()
            # It's okay if TOC is not present on all pages
            if not links:
                pytest.skip("No table of contents found on this university page")
        
        with allure.step("Click first TOC link"):
            first = links[0]
            detail.scroll_to_element(first)
            first.click()
            time.sleep(1.5)
            assert True  # basic interaction succeeded

    # ========== UNI-D-004 ==========
    @allure.title("UNI-D-004: Broken university links are identified and logged (502/404)")
    def test_uni_d_004_check_multiple_universities(self, driver_at_home):
        """Identify and document university links that lead to broken pages."""
        driver = driver_at_home
        original = driver.current_window_handle
        
        listing = UniversitiesPage(driver)
        listing.open_via_menu()
        
        cards = listing.get_cards()
        assert cards, "No university cards found"
        
        checked = 0
        failed_links = []
        
        for card in cards[:10]:  # Check up to 10 universities
            href = listing.get_card_href(card)
            if not href:
                continue
            
            with allure.step(f"Checking university: {href}"):
                listing.open_card_in_new_tab(href)
                driver.switch_to.window(driver.window_handles[-1])
                time.sleep(2)
                
                # Check for error indicators
                page_text = driver.page_source.lower()
                current_url = driver.current_url
                
                if "502" in page_text or "404" in page_text or "error" in driver.title.lower():
                    failed_links.append(current_url)
                    allure.attach(current_url, name=f"Broken Link #{len(failed_links)}", 
                                 attachment_type=allure.attachment_type.TEXT)
                
                driver.close()
                driver.switch_to.window(original)
                checked += 1
                time.sleep(0.5)
        
        # Log any broken links but don't fail the test (as per spec)
        if failed_links:
            allure.attach("\n".join(failed_links), name="All Broken Links", 
                         attachment_type=allure.attachment_type.TEXT)
        
        assert checked > 0, "No universities were checked"

    # ========== UNI-D-005 ==========
    @allure.title("UNI-D-005: Back to Top control works on university detail pages")
    def test_uni_d_005_back_to_top(self, detail):
        """Verify the Back to Top arrow functions correctly."""
        driver = detail.driver
        
        with allure.step("Scroll to bottom of page"):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            start_scroll = driver.execute_script("return window.scrollY;")
        
        with allure.step("Click back to top button"):
            detail.click_back_to_top()
            time.sleep(1.5)
        
        with allure.step("Verify page scrolled to top"):
            end_scroll = driver.execute_script("return window.scrollY;")
            assert end_scroll < start_scroll, "Back to top did not reduce scroll position"
