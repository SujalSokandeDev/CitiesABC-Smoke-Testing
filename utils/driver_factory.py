"""
WebDriver Factory - Browser lifecycle management.
Handles browser instantiation with proper options and automatic driver management.
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from config.settings import settings


class DriverFactory:
    """Factory class for creating WebDriver instances."""
    
    @staticmethod
    def create_driver(
        browser: str = None,
        headless: bool = None
    ) -> webdriver.Remote:
        """
        Create and configure a WebDriver instance.
        
        Args:
            browser: Browser type ('chrome' or 'edge'). Defaults to settings.
            headless: Run in headless mode. Defaults to settings.is_headless.
            
        Returns:
            Configured WebDriver instance.
        """
        browser = browser or settings.browser
        headless = headless if headless is not None else settings.is_headless
        
        if browser.lower() == "chrome":
            return DriverFactory._create_chrome_driver(headless)
        elif browser.lower() == "edge":
            return DriverFactory._create_edge_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver(headless: bool) -> webdriver.Chrome:
        """Create Chrome WebDriver with standard options."""
        options = ChromeOptions()
        
        # Standard options for stability
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        options.add_argument("--window-size=1920,1080")
        
        # Disable automation flags to avoid detection
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        # Removed 'eager' strategy to ensure full visual load as requested
        # options.page_load_strategy = 'eager' 
        
        if headless:
            options.add_argument("--headless=new")
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # Apply timeouts - Increased to 120s to handle slow tracking scripts
        driver.implicitly_wait(settings.implicit_wait)
        driver.set_page_load_timeout(120) 
        
        return driver
    
    @staticmethod
    def _create_edge_driver(headless: bool) -> webdriver.Edge:
        """Create Edge WebDriver with standard options."""
        options = EdgeOptions()
        
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        options.add_argument("--window-size=1920,1080")
        
        if headless:
            options.add_argument("--headless=new")
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
        
        driver.implicitly_wait(settings.implicit_wait)
        driver.set_page_load_timeout(settings.page_load_timeout)
        
        return driver
