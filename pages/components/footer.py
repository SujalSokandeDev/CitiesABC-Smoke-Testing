"""
Footer Component - Footer links, social media, and back to top.
Tests: GSA-007, GSA-008, GSA-009
"""
from typing import List, Dict
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.locators import FooterLocators, BackToTopLocators


class Footer(BasePage):
    """
    Component for interacting with the site footer.
    Includes legal links, social media links, and back-to-top button.
    """
    
    def __init__(self, driver: WebDriver):
        """Initialize Footer with WebDriver."""
        super().__init__(driver)
    
    # ==================== Footer Visibility ====================
    
    def scroll_to_footer(self) -> None:
        """Scroll down to make the footer visible."""
        self.scroll_to_bottom()
    
    def is_footer_visible(self) -> bool:
        """
        Check if footer is visible on page.
        
        Returns:
            True if footer is displayed
        """
        self.scroll_to_footer()
        return self.is_element_visible(FooterLocators.FOOTER)
    
    # ==================== Legal Links ====================
    
    def is_privacy_policy_link_present(self) -> bool:
        """Check if Privacy Policy link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.PRIVACY_POLICY)
    
    def is_terms_of_service_link_present(self) -> bool:
        """Check if Terms of Service link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.TERMS_OF_SERVICE)
    
    def is_disclaimer_link_present(self) -> bool:
        """Check if Disclaimer link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.DISCLAIMER)
    
    def click_privacy_policy(self) -> None:
        """Click the Privacy Policy link."""
        self.scroll_to_footer()
        self.click(FooterLocators.PRIVACY_POLICY)
    
    def click_terms_of_service(self) -> None:
        """Click the Terms of Service link."""
        self.scroll_to_footer()
        self.click(FooterLocators.TERMS_OF_SERVICE)
    
    def click_disclaimer(self) -> None:
        """Click the Disclaimer link."""
        self.scroll_to_footer()
        self.click(FooterLocators.DISCLAIMER)
    
    def get_privacy_policy_href(self) -> str:
        """Get Privacy Policy link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.PRIVACY_POLICY, "href")
    
    def get_terms_of_service_href(self) -> str:
        """Get Terms of Service link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.TERMS_OF_SERVICE, "href")
    
    # ==================== Email Link ====================
    
    def is_email_link_present(self) -> bool:
        """Check if contact email link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.EMAIL_LINK)
    
    def get_email_link_href(self) -> str:
        """Get contact email mailto link."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.EMAIL_LINK, "href")
    
    def click_email_link(self) -> None:
        """Click the email link."""
        self.scroll_to_footer()
        self.click(FooterLocators.EMAIL_LINK)
    
    # ==================== Social Media Links ====================
    
    def is_twitter_link_present(self) -> bool:
        """Check if Twitter/X link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.TWITTER)
    
    def is_facebook_link_present(self) -> bool:
        """Check if Facebook link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.FACEBOOK)
    
    def is_linkedin_link_present(self) -> bool:
        """Check if LinkedIn link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.LINKEDIN)
    
    def is_instagram_link_present(self) -> bool:
        """Check if Instagram link is present."""
        self.scroll_to_footer()
        return self.is_element_present(FooterLocators.INSTAGRAM)
    
    def get_twitter_href(self) -> str:
        """Get Twitter link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.TWITTER, "href")
    
    def get_facebook_href(self) -> str:
        """Get Facebook link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.FACEBOOK, "href")
    
    def get_linkedin_href(self) -> str:
        """Get LinkedIn link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.LINKEDIN, "href")
    
    def get_instagram_href(self) -> str:
        """Get Instagram link URL."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.INSTAGRAM, "href")
    
    def get_twitter_target(self) -> str:
        """Get Twitter link target attribute (should be _blank)."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.TWITTER, "target")
    
    def get_facebook_target(self) -> str:
        """Get Facebook link target attribute (should be _blank)."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.FACEBOOK, "target")
    
    def get_linkedin_target(self) -> str:
        """Get LinkedIn link target attribute (should be _blank)."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.LINKEDIN, "target")
    
    def get_instagram_target(self) -> str:
        """Get Instagram link target attribute (should be _blank)."""
        self.scroll_to_footer()
        return self.get_attribute(FooterLocators.INSTAGRAM, "target")

    def click_social_link(self, platform: str) -> None:
        """
        Click a social link by platform name and keep context on the original tab.
        
        Args:
            platform: Name of the social platform (twitter, facebook, linkedin, instagram)
        """
        locator_map = {
            "twitter": FooterLocators.TWITTER,
            "facebook": FooterLocators.FACEBOOK,
            "linkedin": FooterLocators.LINKEDIN,
            "instagram": FooterLocators.INSTAGRAM,
        }
        
        locator = locator_map.get(platform.lower())
        if not locator:
            raise ValueError(f"Unsupported social platform: {platform}")
        
        self.scroll_to_footer()
        original_handles = self.driver.window_handles[:]
        original_handle = self.driver.current_window_handle
        
        self.click(locator)
        
        # If the link opens a new tab, close it to keep the test session clean.
        try:
            self.wait.until(lambda d: len(d.window_handles) > len(original_handles))
        except TimeoutException:
            return
        
        new_handles = [h for h in self.driver.window_handles if h not in original_handles]
        if new_handles:
            self.driver.switch_to.window(new_handles[-1])
            self.driver.close()
            self.driver.switch_to.window(original_handle)
    
    # ==================== Back to Top ====================
    
    def is_back_to_top_visible(self) -> bool:
        """Check if back-to-top button is visible."""
        self.scroll_to_footer()
        return self.is_element_visible(BackToTopLocators.BACK_TO_TOP_BUTTON)
    
    def click_back_to_top(self) -> None:
        """Click the back-to-top button."""
        self.scroll_to_footer()
        self.click(BackToTopLocators.BACK_TO_TOP_BUTTON)
    
    # ==================== All Links ====================
    
    def get_all_footer_links(self) -> List[Dict[str, str]]:
        """
        Get all links in the footer with their text and href.
        
        Returns:
            List of dicts with 'text' and 'href' keys
        """
        self.scroll_to_footer()
        elements = self.find_elements(FooterLocators.ALL_LINKS)
        
        links = []
        for element in elements:
            links.append({
                "text": element.text.strip(),
                "href": element.get_attribute("href")
            })
        
        return links
    
    def verify_all_footer_links_have_href(self) -> bool:
        """
        Verify all footer links have valid href attributes.
        
        Returns:
            True if all links have non-empty href
        """
        links = self.get_all_footer_links()
        return all(link["href"] for link in links)
    
    def get_footer_link_count(self) -> int:
        """
        Count total number of links in footer.
        
        Returns:
            Number of links found
        """
        self.scroll_to_footer()
        return self.get_elements_count(FooterLocators.ALL_LINKS)
