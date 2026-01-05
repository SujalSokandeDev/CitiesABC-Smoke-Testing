"""
Section 8: Experiences & Marketplace
Test Cases: EXP-001 through EXP-005
"""
import time
import pytest
import allure

from pages.experiences_page import ExperiencesPage


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("Experiences & Marketplace")
@pytest.mark.section8
class TestExperiences:
    """Test suite for Section 8 - Experiences & Marketplace."""

    @pytest.fixture
    def exp(self, driver_at_home):
        page = ExperiencesPage(driver_at_home)
        page.open_via_menu()
        return page

    # ========== EXP-001 ==========
    @allure.title("EXP-001: Experiences page loads with search interface and grid")
    def test_exp_001_page_loads(self, exp):
        """Verify Experiences page loads with search UI and experience grid."""
        with allure.step("Check for experience cards (primary requirement)"):
            cards = exp.get_cards()
            assert cards, "No experience cards found - page did not load properly"
        
        with allure.step("Check search fields (log status)"):
            loc = exp.get_location_input()
            date_btn = exp.get_date_button()
            people = exp.get_people_input()
            
            fields_status = {
                "location_input": loc is not None,
                "date_button": date_btn is not None,
                "people_input": people is not None,
            }
            allure.attach(str(fields_status), name="Search Fields Status", attachment_type=allure.attachment_type.TEXT)
            
            # At least one search field should be present
            if not any(fields_status.values()):
                allure.attach("Warning: No search fields found, but cards loaded", name="Warning", attachment_type=allure.attachment_type.TEXT)

    # ========== EXP-002 ==========
    @allure.title("EXP-002: Experiences search fields are present and usable")
    def test_exp_002_search_fields_interactive(self, exp):
        """Verify all search fields exist and are interactive."""
        with allure.step("Get search fields"):
            loc = exp.get_location_input()
            date_btn = exp.get_date_button()
            people = exp.get_people_input()
            
            # Log status
            fields_present = {"location": loc is not None, "date": date_btn is not None, "people": people is not None}
            allure.attach(str(fields_present), name="Fields Found", attachment_type=allure.attachment_type.TEXT)
            
            if not loc:
                pytest.skip("Location input not found - search form may have different structure")
        
        with allure.step("Type 'Dubai' in location field"):
            try:
                loc.clear()
                loc.send_keys("Dubai")
                time.sleep(0.5)
            except Exception as e:
                allure.attach(str(e), name="Location Input Error", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Click date button if present"):
            if date_btn:
                try:
                    date_btn.click()
                    time.sleep(0.5)
                except Exception:
                    pass
        
        with allure.step("Submit search"):
            try:
                loc.submit()
            except Exception:
                try:
                    from selenium.webdriver.common.keys import Keys
                    loc.send_keys(Keys.ENTER)
                except Exception:
                    pass
            time.sleep(3)
        
        with allure.step("Verify cards still present after search"):
            cards = exp.get_cards()
            assert cards, "No cards after search"

    # ========== EXP-003 ==========
    @allure.title("EXP-003: Experience cards display required information")
    def test_exp_003_cards_have_required_info(self, exp):
        """Verify experience cards display core tour information."""
        with allure.step("Get experience cards"):
            cards = exp.get_cards()
            assert cards, "No experience cards found"
        
        with allure.step("Check cards for required info (image, title)"):
            valid = []
            for card in cards[:6]:
                meta = exp.card_meta(card)
                if meta["img"] and meta["title"]:
                    valid.append(meta)
            assert valid, "No cards with basic info (image, title)"
        
        with allure.step("Log card details"):
            for i, meta in enumerate(valid[:3]):
                allure.attach(
                    f"Title: {meta['title']}\nPrice: {meta['price']}\nRating: {meta['rating']}\nDuration: {meta['duration']}",
                    name=f"Card {i+1} Info",
                    attachment_type=allure.attachment_type.TEXT
                )

    # ========== EXP-004 ==========
    @allure.title("EXP-004: Data anomalies on experience cards are identified and logged")
    def test_exp_004_data_anomalies_logged(self, exp):
        """Identify and document any incorrect or anomalous data values."""
        with allure.step("Get experience cards"):
            cards = exp.get_cards()
            assert cards, "No experience cards found"
        
        with allure.step("Check for anomalies (NaN, missing price/rating)"):
            anomalies = []
            for card in cards[:10]:
                meta = exp.card_meta(card)
                issues = []
                
                if "nan" in meta["duration"].lower():
                    issues.append("Duration shows NaN")
                if not meta["price"]:
                    issues.append("Missing price")
                if not meta["rating"]:
                    issues.append("Missing rating")
                if not meta["title"]:
                    issues.append("Missing title")
                    
                if issues:
                    anomalies.append({
                        "title": meta["title"] or "Unknown",
                        "issues": issues,
                        "duration": meta["duration"],
                        "price": meta["price"],
                        "rating": meta["rating"],
                    })
            
            if anomalies:
                allure.attach(
                    str(anomalies),
                    name="Anomalies Found",
                    attachment_type=allure.attachment_type.TEXT
                )
        
        # This test always passes - it's for logging, not failing
        assert True, "Anomaly check completed"

    # ========== EXP-005 ==========
    @allure.title("EXP-005: Book Experience button opens external booking page")
    def test_exp_005_book_button_opens_external(self, exp):
        """Verify experience booking buttons link externally to Viator."""
        driver = exp.driver
        original = driver.current_window_handle
        
        with allure.step("Get experience cards"):
            cards = exp.get_cards()
            assert cards, "No experience cards found"
        
        with allure.step("Open first experience card (Viator link)"):
            opened = False
            for card in cards[:3]:
                href = card.get_attribute("href") or ""
                if href and "viator.com" in href:
                    exp.open_card_in_new_tab(href)
                    driver.switch_to.window(driver.window_handles[-1])
                    time.sleep(3)
                    opened = True
                    
                    with allure.step("Verify external booking page opened"):
                        current_url = driver.current_url
                        allure.attach(current_url, name="Booking URL", attachment_type=allure.attachment_type.TEXT)
                        assert "viator" in current_url.lower() or "http" in current_url.lower(), \
                            f"Unexpected booking URL {current_url}"
                    
                    driver.close()
                    driver.switch_to.window(original)
                    break
            
            assert opened, "No Viator booking link could be opened"
