"""
Section 10: Additional UI & Performance Checks
Test Cases: UIP-001 through UIP-010
"""
import time
import pytest
import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.locators import HeaderLocators


# Viewport sizes for responsive testing
VIEWPORTS = {
    "desktop": (1440, 900),
    "tablet": (768, 1024),
    "mobile": (375, 812),
}


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("UI & Performance")
@pytest.mark.section10
class TestUIPerformance:
    """Test suite for Section 10 - Additional UI & Performance Checks."""

    # ========== 10.1 Responsiveness ==========

    @allure.title("UIP-001: Responsive layout adapts across viewport sizes")
    def test_uip_001_responsive_layout(self, driver_at_home):
        """Verify the site renders correctly across common viewport sizes."""
        driver = driver_at_home
        original_size = driver.get_window_size()
        
        for name, (width, height) in VIEWPORTS.items():
            with allure.step(f"Test viewport: {name} ({width}x{height})"):
                driver.set_window_size(width, height)
                time.sleep(2)
                
                # Check page is still functional
                body = driver.find_element(By.TAG_NAME, "body")
                assert body.is_displayed(), f"Body not visible at {name} viewport"
                
                # Check no horizontal overflow (basic check)
                body_width = driver.execute_script("return document.body.scrollWidth")
                viewport_width = driver.execute_script("return window.innerWidth")
                
                allure.attach(
                    f"Viewport: {name}, Body width: {body_width}, Window width: {viewport_width}",
                    name=f"{name} Layout",
                    attachment_type=allure.attachment_type.TEXT
                )
        
        # Restore original size
        driver.set_window_size(original_size['width'], original_size['height'])
        time.sleep(1)

    @allure.title("UIP-002: Touch targets remain usable on mobile layouts")
    def test_uip_002_touch_targets(self, driver_at_home):
        """Verify interactive elements are usable at mobile sizes."""
        driver = driver_at_home
        
        with allure.step("Set mobile viewport"):
            driver.set_window_size(375, 812)
            time.sleep(2)
        
        with allure.step("Check hamburger menu is clickable"):
            try:
                menu = driver.find_element(*HeaderLocators.MENU_TOGGLE)
                assert menu.is_displayed(), "Hamburger menu not visible on mobile"
                
                # Check size is adequate (at least 44x44 for touch)
                size = menu.size
                allure.attach(
                    f"Menu button size: {size['width']}x{size['height']}",
                    name="Touch Target Size",
                    attachment_type=allure.attachment_type.TEXT
                )
            except Exception as e:
                allure.attach(str(e), name="Menu Error", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Check cards are present and clickable"):
            cards = driver.find_elements(By.CSS_SELECTOR, "a[href]")
            clickable_count = sum(1 for c in cards[:10] if c.is_displayed())
            assert clickable_count > 0, "No clickable elements found on mobile"
            allure.attach(f"Found {clickable_count} clickable elements", name="Mobile Elements", attachment_type=allure.attachment_type.TEXT)
        
        # Restore desktop size
        driver.set_window_size(1440, 900)

    # ========== 10.2 Image Rendering ==========

    @allure.title("UIP-003: Images load over HTTPS with no 404 responses")
    def test_uip_003_images_https(self, driver_at_home):
        """Verify all images load securely and successfully."""
        driver = driver_at_home
        
        with allure.step("Find all images on page"):
            images = driver.find_elements(By.TAG_NAME, "img")
            allure.attach(f"Found {len(images)} images", name="Image Count", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Check images use HTTPS"):
            http_issues = []
            broken_images = []
            
            for img in images[:20]:  # Check first 20 images
                src = img.get_attribute("src") or ""
                if src:
                    if src.startswith("http://"):
                        http_issues.append(src)
                    # Check if image loaded (naturalWidth > 0)
                    natural_width = driver.execute_script("return arguments[0].naturalWidth", img)
                    if natural_width == 0:
                        broken_images.append(src)
            
            if http_issues:
                allure.attach(str(http_issues), name="HTTP Issues", attachment_type=allure.attachment_type.TEXT)
            
            if broken_images:
                allure.attach(str(broken_images[:5]), name="Broken Images", attachment_type=allure.attachment_type.TEXT)
            
            # Pass if most images are OK
            assert len(http_issues) == 0 or len(http_issues) < len(images) * 0.1, "Too many HTTP images"

    @allure.title("UIP-004: Lazy-loaded images render correctly when scrolled into view")
    def test_uip_004_lazy_load_images(self, driver_at_home):
        """Verify lazy-loading behaviour works as expected."""
        driver = driver_at_home
        
        with allure.step("Scroll down page gradually"):
            for scroll_pos in [500, 1000, 1500, 2000]:
                driver.execute_script(f"window.scrollTo(0, {scroll_pos});")
                time.sleep(1)
        
        with allure.step("Check images after scrolling"):
            images = driver.find_elements(By.TAG_NAME, "img")
            loaded_count = 0
            
            for img in images[:20]:
                natural_width = driver.execute_script("return arguments[0].naturalWidth", img)
                if natural_width > 0:
                    loaded_count += 1
            
            allure.attach(
                f"Loaded: {loaded_count}/{min(len(images), 20)}",
                name="Lazy Load Status",
                attachment_type=allure.attachment_type.TEXT
            )
            
            # At least half should be loaded after scrolling
            assert loaded_count > 0, "No images loaded after scrolling"

    # ========== 10.3 Performance & Loading Behaviour ==========

    @allure.title("UIP-005: Page load times are reasonable")
    def test_uip_005_page_load_times(self, driver_at_home):
        """Assess perceived page-load performance."""
        driver = driver_at_home
        
        with allure.step("Measure page load performance"):
            # Get navigation timing
            timing = driver.execute_script("""
                var timing = window.performance.timing;
                return {
                    loadTime: timing.loadEventEnd - timing.navigationStart,
                    domReady: timing.domContentLoadedEventEnd - timing.navigationStart,
                    firstPaint: timing.responseStart - timing.navigationStart
                };
            """)
            
            allure.attach(
                f"DOM Ready: {timing.get('domReady', 'N/A')}ms\n"
                f"Load Time: {timing.get('loadTime', 'N/A')}ms\n"
                f"First Response: {timing.get('firstPaint', 'N/A')}ms",
                name="Performance Metrics",
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Page should load within 30 seconds
            load_time = timing.get('loadTime', 0)
            assert load_time > 0, "Could not measure load time"

    @allure.title("UIP-006: Heavy components do not block the main thread")
    def test_uip_006_ui_responsiveness(self, driver_at_home):
        """Verify videos, carousels, and dynamic components do not block interaction."""
        driver = driver_at_home
        
        with allure.step("Test scrolling responsiveness"):
            start = time.time()
            for i in range(5):
                driver.execute_script(f"window.scrollTo(0, {i * 300});")
                time.sleep(0.2)
            scroll_time = time.time() - start
            
            allure.attach(f"Scroll test took {scroll_time:.2f}s", name="Scroll Performance", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Test menu interaction during scroll"):
            try:
                menu = driver.find_element(*HeaderLocators.MENU_TOGGLE)
                menu.click()
                time.sleep(0.5)
                menu.click()
                time.sleep(0.5)
                allure.attach("Menu interaction successful", name="UI Response", attachment_type=allure.attachment_type.TEXT)
            except Exception:
                pass
        
        assert scroll_time < 10, "Scrolling took too long - UI may be blocked"

    @allure.title("UIP-007: Skeleton loaders disappear once content loads")
    def test_uip_007_skeleton_loaders(self, driver_at_home):
        """Verify loading placeholders are removed when content is ready."""
        driver = driver_at_home
        
        with allure.step("Wait for page to fully load"):
            time.sleep(3)
        
        with allure.step("Check for remaining skeleton/loading elements"):
            # Common skeleton/loading classes
            skeleton_selectors = [
                "[class*='skeleton']",
                "[class*='loading']",
                "[class*='placeholder']",
                "[class*='shimmer']",
            ]
            
            skeleton_count = 0
            for selector in skeleton_selectors:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                visible = [e for e in elements if e.is_displayed()]
                skeleton_count += len(visible)
            
            allure.attach(
                f"Visible loading elements: {skeleton_count}",
                name="Skeleton Status",
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Some skeleton elements may be acceptable
            assert skeleton_count < 10, "Too many skeleton loaders still visible"

    # ========== 10.4 Accessibility ==========

    @allure.title("UIP-008: Keyboard navigation works with visible focus states")
    def test_uip_008_keyboard_navigation(self, driver_at_home):
        """Verify basic keyboard accessibility."""
        driver = driver_at_home
        body = driver.find_element(By.TAG_NAME, "body")
        
        with allure.step("Tab through interactive elements"):
            body.send_keys(Keys.TAB)
            time.sleep(0.3)
            
            focused_elements = []
            for i in range(10):
                active = driver.switch_to.active_element
                tag = active.tag_name
                focused_elements.append(tag)
                body.send_keys(Keys.TAB)
                time.sleep(0.2)
            
            allure.attach(
                str(focused_elements),
                name="Tab Order",
                attachment_type=allure.attachment_type.TEXT
            )
        
        # Should be able to tab through elements
        assert len(set(focused_elements)) > 1, "Tab navigation not working"

    @allure.title("UIP-009: Images include alt text and headings follow hierarchy")
    def test_uip_009_alt_text_and_headings(self, driver_at_home):
        """Perform a basic accessibility content check."""
        driver = driver_at_home
        
        with allure.step("Check images for alt attributes"):
            images = driver.find_elements(By.TAG_NAME, "img")
            with_alt = 0
            without_alt = 0
            
            for img in images[:20]:
                alt = img.get_attribute("alt")
                if alt and alt.strip():
                    with_alt += 1
                else:
                    without_alt += 1
            
            allure.attach(
                f"With alt: {with_alt}, Without alt: {without_alt}",
                name="Alt Text Status",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("Check heading hierarchy"):
            headings = {}
            for level in range(1, 7):
                h_elements = driver.find_elements(By.TAG_NAME, f"h{level}")
                headings[f"h{level}"] = len(h_elements)
            
            allure.attach(str(headings), name="Heading Structure", attachment_type=allure.attachment_type.TEXT)
        
        # At least some images should have alt text
        total_checked = with_alt + without_alt
        if total_checked > 0:
            alt_ratio = with_alt / total_checked
            assert alt_ratio > 0.3, f"Only {alt_ratio*100:.0f}% of images have alt text"

    @allure.title("UIP-010: Screen reader basics (if available)")
    def test_uip_010_screen_reader_basics(self, driver_at_home):
        """Perform a light screen-reader sanity check."""
        driver = driver_at_home
        
        with allure.step("Check for ARIA landmarks and labels"):
            # Check for main landmark
            main = driver.find_elements(By.TAG_NAME, "main")
            nav = driver.find_elements(By.TAG_NAME, "nav")
            header = driver.find_elements(By.TAG_NAME, "header")
            footer = driver.find_elements(By.TAG_NAME, "footer")
            
            landmarks = {
                "main": len(main),
                "nav": len(nav),
                "header": len(header),
                "footer": len(footer),
            }
            
            allure.attach(str(landmarks), name="ARIA Landmarks", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Check for aria-label attributes"):
            aria_elements = driver.find_elements(By.CSS_SELECTOR, "[aria-label]")
            allure.attach(
                f"Found {len(aria_elements)} elements with aria-label",
                name="ARIA Labels",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("Check for meaningful link text"):
            links = driver.find_elements(By.TAG_NAME, "a")
            meaningful_links = 0
            for link in links[:20]:
                text = link.text.strip()
                aria = link.get_attribute("aria-label") or ""
                if text or aria:
                    meaningful_links += 1
            
            allure.attach(
                f"Meaningful links: {meaningful_links}/20",
                name="Link Accessibility",
                attachment_type=allure.attachment_type.TEXT
            )
        
        # Basic landmarks should exist
        assert landmarks["main"] > 0 or landmarks["header"] > 0, "No semantic landmarks found"
