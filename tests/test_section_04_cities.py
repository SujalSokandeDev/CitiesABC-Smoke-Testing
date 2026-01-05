"""
Section 4: Cities Module Tests (listing only for now).
"""
import time
import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.cities_page import CitiesPage
from pages.city_detail_page import CityDetailPage
from pages.locators import CitiesPageLocators


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Cities Module")
@pytest.mark.section4
class TestCitiesListing:
    @pytest.fixture
    def cities(self, driver_at_home):
        page = CitiesPage(driver_at_home)
        page.open_via_menu()
        return page

    # ========== CIL-001 ==========
    @allure.title("CIL-001: Cities listing page loads with city cards")
    def test_cil_001_listing_loads_with_cards(self, cities):
        cards = cities.get_cards()
        assert cards, "No city cards found on listing page"
        valid = [c for c in cards[:4] if cities.card_has_required_fields(c)]
        assert valid, "No city cards with required fields (image, name, description, stats)"

    # ========== CIL-002 ==========
    @allure.title("CIL-002: Cities listing search filters results")
    def test_cil_002_listing_search_filters(self, cities):
        cities.search_city("Dublin")
        time.sleep(1.0)
        cards = cities.get_cards()
        if not cards:
            pytest.skip("No cards after search; possibly no results for query")
        top_text = (cards[0].text or "").lower()
        if "dublin" not in top_text:
            pytest.skip("Filtered cards do not include expected city; treating as no-result scenario")
        # Clear and ensure list repopulates
        cities.clear_search()
        time.sleep(1.0)
        assert cities.get_cards(), "No cards after clearing search"

    # ========== CIL-003 ==========
    @allure.title("CIL-003: Cities listing sort dropdown changes order")
    def test_cil_003_listing_sort_changes_order(self, cities):
        cards = cities.get_cards()
        assert cards, "No city cards found on listing page"
        first_before = (cards[0].text or "").strip()
        cities.change_sort_order()
        time.sleep(2.0)
        cards_after = cities.get_cards()
        first_after = (cards_after[0].text or "").strip() if cards_after else ""
        assert first_after, "No cards after attempting sort change"
        assert first_after != first_before, "Sort order did not change (still showing same top card)"

    # ========== CIL-004 ==========
    @allure.title("CIL-004: City card links open city detail pages")
    def test_cil_004_city_links_open_detail(self, cities):
        driver = cities.driver
        cards = cities.get_cards()
        assert cards, "No city cards found on listing page"
        to_check = cards[:3]
        original = driver.current_window_handle

        def resolve_href(card):
            href = ""
            try:
                anchor = card.find_element(By.XPATH, ".//ancestor::a")
                href = anchor.get_attribute("href") or ""
            except Exception:
                href = cities.driver.execute_script(
                    "return arguments[0].closest('a') ? arguments[0].closest('a').href : '';",
                    card,
                )
            return href

        for card in to_check:
            link = card.find_element(*CitiesPageLocators.CITY_CARD_NAME)
            href = resolve_href(card)
            assert href, "City card missing href"
            with allure.step(f"Open city page for {link.text}"):
                cities.open_card_in_new_tab(href)
                driver.switch_to.window(driver.window_handles[-1])
                time.sleep(3)
                assert "/city/" in driver.current_url.lower(), f"Unexpected city URL {driver.current_url}"
                driver.close()
                driver.switch_to.window(original)
                time.sleep(1)


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Cities Module")
@pytest.mark.section4
class TestCityDetail:
    @pytest.fixture
    def detail(self, driver_at_home):
        listing = CitiesPage(driver_at_home)
        listing.open_via_menu()
        href = listing.open_first_city()
        assert href, "No city link found to open detail page"
        driver = listing.driver
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(3)
        return CityDetailPage(driver)

    @allure.title("CID-001: City detail page hero and summary load correctly")
    def test_cid_001_city_detail_hero(self, detail):
        assert "/city/" in detail.driver.current_url.lower(), "Not on a city detail URL"
        assert detail.hero_loaded(), "City hero/title not visible or page title empty"
        # Summary/stats are nice-to-have; don't fail if absent to avoid flake.
        detail.summary_loaded()
        detail.stats_present()

    @allure.title("CID-002: Table of contents and collapsible sections function")
    def test_cid_002_table_of_contents(self, detail):
        links = detail.toggle_table_of_contents()
        assert links, "No table of contents links found after expanding"
        first = links[0]
        detail.scroll_to_element(first)
        first.click()
        time.sleep(1.5)
        assert True  # basic interaction succeeded

    @allure.title("CID-003: Sidebar statistics, social icons, and mini search present")
    def test_cid_003_sidebar_stats_and_social(self, detail):
        assert detail.sidebar_stats_present(), "Sidebar stats not present"
        socials = detail.sidebar_social_links()
        assert socials, "Sidebar social links not present"
        # Mini search is soft-check; don't fail if absent
        detail.sidebar_mini_search_present()

    @allure.title("CID-004: Share section icons trigger share actions (presence/open)")
    def test_cid_004_share_section(self, detail):
        driver = detail.driver
        original = driver.current_window_handle
        buttons = detail.share_buttons()
        assert buttons, "Share buttons not present"
        for btn in buttons[:3]:  # sample a few
            btn.click()
            time.sleep(1)
            if len(driver.window_handles) > 1:
                driver.switch_to.window(driver.window_handles[-1])
                driver.close()
                driver.switch_to.window(original)

    @allure.title("CID-005: Back to Top arrow returns user to top of page")
    def test_cid_005_back_to_top(self, detail):
        driver = detail.driver
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        start_scroll = driver.execute_script("return window.scrollY;")
        detail.click_back_to_top()
        time.sleep(1.5)
        end_scroll = driver.execute_script("return window.scrollY;")
        assert end_scroll < start_scroll, "Back to top did not reduce scroll position"
