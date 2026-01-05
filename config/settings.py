"""
Type-safe configuration using Pydantic Settings.
Reads from environment variables and .env file.
"""
import os
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Base URL
    base_url: str = Field(
        default="https://citiesabc.com",
        alias="CITIESABC_BASE_URL"
    )
    
    # Browser settings
    browser: str = Field(default="chrome", alias="BROWSER")
    headless: bool = Field(default=True, validation_alias="HEADLESS")
    
    @property
    def is_headless(self) -> bool:
        """Check headless mode from environment (allows runtime override)."""
        import os
        env_val = os.environ.get("HEADLESS", "true").lower()
        return env_val != "false"
    
    # Timeout settings (seconds)
    implicit_wait: int = Field(default=5, alias="IMPLICIT_WAIT")
    explicit_wait: int = Field(default=15, alias="EXPLICIT_WAIT")
    page_load_timeout: int = Field(default=30, alias="PAGE_LOAD_TIMEOUT")
    
    # Paths
    screenshot_dir: str = Field(
        default="reports/screenshots",
        alias="SCREENSHOT_DIR"
    )
    allure_results_dir: str = Field(
        default="reports/allure-results",
        alias="ALLURE_RESULTS_DIR"
    )
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        populate_by_name = True
    
    @property
    def screenshot_path(self) -> Path:
        """Get absolute path for screenshots."""
        path = Path(self.screenshot_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    
    @property
    def allure_results_path(self) -> Path:
        """Get absolute path for Allure results."""
        path = Path(self.allure_results_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path


# Singleton instance
settings = Settings()
