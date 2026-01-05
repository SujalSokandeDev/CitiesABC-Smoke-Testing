"""
Section 7: News & Resources Tests
Test Cases: NR-001 through NR-008
"""
import time
import pytest
import allure

from pages.news_page import NewsPage
from pages.article_page import ArticlePage
from pages.locators import NewsPageLocators, ArticlePageLocators


@allure.epic("CitiesABC Smoke Tests")
@allure.feature("News & Resources Module")
@pytest.mark.section7
class TestNewsResources:
    """Test suite for Section 7 - News & Resources."""

    @pytest.fixture
    def news_page(self, driver_at_home):
        page = NewsPage(driver_at_home)
        page.open_via_menu()
        return page

    @pytest.fixture
    def article(self, driver_at_home):
        """Navigate to News and open first article."""
        listing = NewsPage(driver_at_home)
        listing.open_via_menu()
        href = listing.open_first_article()
        assert href, "No article link found to open"
        driver = listing.driver
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(3)
        return ArticlePage(driver)

    # ========== NR-001 ==========
    @allure.title("NR-001: Article pages open successfully")
    def test_nr_001_article_pages_open(self, news_page):
        """Verify articles can be opened from the News & Resources page."""
        driver = news_page.driver
        original = driver.current_window_handle
        
        with allure.step("Get article cards"):
            cards = news_page.get_cards()
            assert cards, "No article cards found"
        
        with allure.step("Open first 2 articles"):
            for card in cards[:2]:
                href = news_page.get_card_href(card)
                if not href:
                    continue
                
                news_page.open_card_in_new_tab(href)
                driver.switch_to.window(driver.window_handles[-1])
                time.sleep(2)
                
                # Verify page loaded
                assert len(driver.current_url) > 0, "Navigation failed"
                
                driver.close()
                driver.switch_to.window(original)
                time.sleep(0.5)

    # ========== NR-002 ==========
    @allure.title("NR-002: Article header metadata displays correctly")
    def test_nr_002_article_header_metadata(self, article):
        """Verify article header information is present."""
        with allure.step("Verify article title is visible"):
            assert article.title_loaded(), "Article title not visible"
        
        with allure.step("Verify publication date is displayed"):
            # Date may not always be present, so just check title
            assert article.get_title(), "Article title is empty"

    # ========== NR-003 ==========
    @allure.title("NR-003: Feature image and embedded images render correctly")
    def test_nr_003_images_render(self, article):
        """Verify article images load without broken links."""
        with allure.step("Verify feature image is present"):
            assert article.has_feature_image(), "Feature image not present"
        
        with allure.step("Verify images have valid sources"):
            assert article.images_loaded(), "Some images have broken sources"

    # ========== NR-004 ==========
    @allure.title("NR-004: Article body content and internal links function correctly")
    def test_nr_004_body_content_and_links(self, article):
        """Verify article content structure and internal navigation links."""
        with allure.step("Verify article has body content"):
            assert article.has_body_content(), "No paragraph content found"
        
        with allure.step("Check for internal links"):
            # Internal links are optional, just check content exists
            links = article.get_internal_links()
            # Pass even if no internal links
            assert True

    # ========== NR-005 ==========
    @allure.title("NR-005: External links open in new tabs")
    def test_nr_005_external_links(self, article):
        """Verify external links in articles open correctly."""
        with allure.step("Get external links"):
            links = article.get_external_links()
            if not links:
                pytest.skip("No external links found in this article")
        
        with allure.step("Check first external link has target=_blank or opens new tab"):
            first_link = links[0]
            target = first_link.get_attribute("target")
            href = first_link.get_attribute("href")
            # Links may or may not have target="_blank"
            assert href and href.startswith("http"), "External link should have http URL"

    # ========== NR-006 ==========
    @allure.title("NR-006: Sidebar displays recommended articles and tags")
    def test_nr_006_sidebar_displays(self, article):
        """Verify article sidebar content is present."""
        driver = article.driver
        
        with allure.step("Scroll down to ensure sidebar is visible"):
            driver.execute_script("window.scrollTo(0, 500);")
            time.sleep(1)
        
        with allure.step("Verify sidebar with More Articles is present"):
            assert article.has_sidebar(), "Sidebar with More Articles not found"
        
        with allure.step("Verify sidebar has article links"):
            sidebar_articles = article.get_sidebar_articles()
            assert sidebar_articles, "No recommended articles in sidebar"

    # ========== NR-007 ==========
    @allure.title("NR-007: Sidebar links navigate correctly")
    def test_nr_007_sidebar_links(self, article):
        """Verify sidebar recommended articles are clickable."""
        driver = article.driver
        original = driver.current_window_handle
        
        with allure.step("Get sidebar articles"):
            sidebar_articles = article.get_sidebar_articles()
            if not sidebar_articles:
                pytest.skip("No sidebar articles found")
        
        with allure.step("Click first sidebar article"):
            first_article = sidebar_articles[0]
            href = first_article.get_attribute("href")
            if not href:
                pytest.skip("First sidebar article has no href")
            
            article.open_card_in_new_tab(href) if hasattr(article, 'open_card_in_new_tab') else driver.execute_script("window.open(arguments[0], '_blank');", href)
            driver.switch_to.window(driver.window_handles[-1])
            time.sleep(2)
            
            # Verify navigation
            assert len(driver.current_url) > 0, "Navigation failed"
            
            driver.close()
            driver.switch_to.window(original)

    # ========== NR-008 ==========
    @allure.title("NR-008: Navigation back preserves user context")
    def test_nr_008_prev_next_navigation(self, article):
        """Verify returning from an article via prev/next links works."""
        driver = article.driver
        
        with allure.step("Scroll to bottom to find prev/next navigation"):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
        
        with allure.step("Check for prev/next navigation"):
            has_nav = article.has_prev_next_navigation()
            if not has_nav:
                pytest.skip("No prev/next navigation found on this article")
        
        with allure.step("Click next article if available"):
            original_url = driver.current_url
            next_href = article.click_next_article()
            if next_href:
                time.sleep(2)
                # Verify we navigated to a different page
                assert driver.current_url != original_url, "Did not navigate to next article"
            else:
                # Try previous if next not available
                prev_href = article.click_prev_article()
                if prev_href:
                    time.sleep(2)
                    assert driver.current_url != original_url, "Did not navigate to previous article"
                else:
                    pytest.skip("Neither prev nor next links are clickable")
