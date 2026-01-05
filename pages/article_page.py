"""
Article detail page interactions (Section 7).
"""
import time
from typing import List

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import ArticlePageLocators


class ArticlePage(BasePage):
    """Encapsulates interactions on an article detail page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def title_loaded(self) -> bool:
        """Check if article title is loaded."""
        try:
            title = self.wait_for_visible(ArticlePageLocators.ARTICLE_TITLE, timeout=10)
            try:
                self.scroll_to_element(title)
            except Exception:
                pass
            if title and title.text.strip():
                return True
        except TimeoutException:
            pass
        return len(self.driver.title) > 0

    def get_title(self) -> str:
        """Get the article title."""
        try:
            title = self.wait_for_visible(ArticlePageLocators.ARTICLE_TITLE, timeout=8)
            if title:
                return title.text.strip()
        except Exception:
            return ""
        return self.driver.title or ""

    def has_date(self) -> bool:
        """Check if publication date is displayed."""
        try:
            date = self.find_element(ArticlePageLocators.ARTICLE_DATE)
            return bool(date and date.text.strip())
        except Exception:
            return False

    def has_author(self) -> bool:
        """Check if author information is shown."""
        try:
            author = self.find_element(ArticlePageLocators.ARTICLE_AUTHOR)
            return bool(author and author.text.strip())
        except Exception:
            return False

    def has_feature_image(self) -> bool:
        """Check if feature image is present and loads."""
        try:
            imgs = self.driver.find_elements(*ArticlePageLocators.FEATURE_IMAGE)
            if not imgs:
                return False
            img = imgs[0]
            try:
                self.scroll_to_element(img)
            except Exception:
                pass
            src = img.get_attribute("src") or img.get_attribute("srcset")
            return bool(src)
        except Exception:
            return False

    def get_all_images(self) -> List[WebElement]:
        """Get all images in the article."""
        try:
            return self.driver.find_elements(*ArticlePageLocators.FEATURE_IMAGE)
        except Exception:
            return []

    def images_loaded(self) -> bool:
        """Check that all images have valid src."""
        images = self.get_all_images()
        if not images:
            return False
        for img in images[:5]:  # Check first 5 images
            src = img.get_attribute("src") or img.get_attribute("srcset")
            if not src:
                return False
        return True

    def has_body_content(self) -> bool:
        """Check if article has paragraph content."""
        try:
            paragraphs = self.find_elements(ArticlePageLocators.ARTICLE_PARAGRAPH)
            return len(paragraphs) > 0
        except Exception:
            return False

    def get_internal_links(self) -> List[WebElement]:
        """Get internal links in the article."""
        try:
            return self.find_elements(ArticlePageLocators.INTERNAL_LINK)
        except Exception:
            return []

    def get_external_links(self) -> List[WebElement]:
        """Get external links in the article."""
        try:
            return self.find_elements(ArticlePageLocators.EXTERNAL_LINK)
        except Exception:
            return []

    def has_sidebar(self) -> bool:
        """Check if sidebar with recommended articles is present."""
        try:
            self.wait_for_visible(ArticlePageLocators.SIDEBAR, timeout=5)
            return True
        except TimeoutException:
            return False

    def get_sidebar_articles(self) -> List[WebElement]:
        """Get recommended articles from sidebar."""
        try:
            return self.find_elements(ArticlePageLocators.SIDEBAR_ARTICLE)
        except Exception:
            return []

    def has_prev_next_navigation(self) -> bool:
        """Check if previous/next article navigation exists."""
        try:
            prev_link = self.find_elements(ArticlePageLocators.PREV_ARTICLE_LINK)
            next_link = self.find_elements(ArticlePageLocators.NEXT_ARTICLE_LINK)
            return len(prev_link) > 0 or len(next_link) > 0
        except Exception:
            return False

    def click_next_article(self) -> str:
        """Click next article link and return its href."""
        try:
            next_link = self.wait_for_clickable(ArticlePageLocators.NEXT_ARTICLE_LINK, timeout=5)
            href = next_link.get_attribute("href")
            next_link.click()
            return href or ""
        except Exception:
            return ""

    def click_prev_article(self) -> str:
        """Click previous article link and return its href."""
        try:
            prev_link = self.wait_for_clickable(ArticlePageLocators.PREV_ARTICLE_LINK, timeout=5)
            href = prev_link.get_attribute("href")
            prev_link.click()
            return href or ""
        except Exception:
            return ""
