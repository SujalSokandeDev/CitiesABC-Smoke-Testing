"""
Centralized locator definitions for CitiesABC.
All selectors captured from live site DOM inspection.

Naming Convention:
- COMPONENT_ELEMENT_DESCRIPTION
- Use tuples: (By.STRATEGY, "selector")
"""
from selenium.webdriver.common.by import By


class CookieBannerLocators:
    """Cookie consent banner locators (GSA-002/003/004)."""
    
    # Banner container - fixed bottom with "We value your privacy"
    BANNER_CONTAINER = (By.CSS_SELECTOR, "div.fixed.bottom-0.left-0.right-0.z-50.bg-white")
    BANNER_HEADING = (By.XPATH, "//h4[contains(text(), 'We value your privacy')]")
    
    # Action buttons - identified by text and color classes
    ACCEPT_BUTTON = (By.XPATH, "//button[contains(@class, 'bg-blue-600') and contains(text(), 'Accept All')]")
    REJECT_BUTTON = (By.XPATH, "//button[contains(@class, 'bg-gray-200') and contains(text(), 'Reject All')]")
    CUSTOMIZE_BUTTON = (By.XPATH, "//button[contains(@class, 'bg-gray-50') and contains(text(), 'Customize')]")
    
    # Privacy link inside banner
    PRIVACY_LINK = (By.CSS_SELECTOR, "div.fixed.bottom-0 a[href='/privacy-policy']")


class HeaderLocators:
    """Header and navigation locators (GSA-005, GSA-006)."""
    
    # Logo - in header, links to home
    LOGO = (By.CSS_SELECTOR, "header a[href='/']")
    LOGO_IMAGE = (By.CSS_SELECTOR, "header a[href='/'] img")
    
    # Hamburger menu toggle button - 56x56 with 3 bars
    MENU_TOGGLE = (By.CSS_SELECTOR, "button.relative.group.h-\\[56px\\].w-\\[56px\\]")
    
    # Navigation drawer container
    NAV_DRAWER = (By.CSS_SELECTOR, "section.fixed.left-0.h-full")
    
    # Close button in drawer (X icon)
    NAV_CLOSE_BUTTON = (By.CSS_SELECTOR, "section.fixed.left-0 button.h-12.w-12")
    
    # Navigation links in drawer - using href for reliability
    NAV_CITIES = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/page/cities']")
    NAV_NEWS = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/page/citiesabc-resources']")
    NAV_INTERVIEWS = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/page/citiesabc-interviews']")
    NAV_RANKINGS = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/page/citiesabc-lists']")
    NAV_UNIVERSITIES = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/page/universities']")
    NAV_PROPERTIES = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='https://properties.citiesabc.com']")
    NAV_EXPERIENCES = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/experiences']")
    NAV_MARKETPLACE = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='/marketplace/collections/cities-of-the-world']")
    NAV_SMART_CITIES = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='https://www.intelligenthq.com/blueprint/']")
    NAV_SAUDI_ARABIA = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='https://saudiarabiaabc.com/']")
    NAV_MALAYSIA = (By.CSS_SELECTOR, "section.fixed.left-0 a[href='https://malaysiaabc.citiesabc.com/']")


class FooterLocators:
    """Footer locators (GSA-007, GSA-008, GSA-009)."""
    
    # Footer container
    FOOTER = (By.CSS_SELECTOR, "footer.bg-\\[\\#04040F\\]")
    
    # Legal links at bottom of footer
    DISCLAIMER = (By.CSS_SELECTOR, "footer a[href='/disclaimer']")
    PRIVACY_POLICY = (By.CSS_SELECTOR, "footer a[href='/privacy-policy']")
    TERMS_OF_SERVICE = (By.CSS_SELECTOR, "footer a[href='/terms-of-service']")
    
    # Email link
    EMAIL_LINK = (By.CSS_SELECTOR, "footer a[href='mailto:info@businessabc.net']")
    
    # Social media links - in "Follow Us" section
    TWITTER = (By.CSS_SELECTOR, "footer a[href='https://twitter.com/citiesabc__']")
    FACEBOOK = (By.CSS_SELECTOR, "footer a[href='https://www.facebook.com/citiesabc/']")
    LINKEDIN = (By.CSS_SELECTOR, "footer a[href='https://www.linkedin.com/company/citiesabc']")
    INSTAGRAM = (By.CSS_SELECTOR, "footer a[href='https://www.instagram.com/citiesabc/']")
    
    # Footer logo
    FOOTER_LOGO = (By.CSS_SELECTOR, "footer img[alt='CitiesABC Logo']")
    
    # All footer links (for iteration)
    ALL_LINKS = (By.CSS_SELECTOR, "footer a")
    
    # Copyright text
    COPYRIGHT = (By.XPATH, "//footer//p[contains(text(), '© 2025 citiesabc')]")


class BackToTopLocators:
    """Back to Top button locators (GSA-009)."""
    
    # Fixed button at bottom center
    BACK_TO_TOP_BUTTON = (By.CSS_SELECTOR, "div.z-50.fixed.bottom-\\[18px\\] button.rounded-full.w-12.h-12")


class GeneralLocators:
    """General site-wide locators."""
    
    # Page loading indicators
    LOADING_SPINNER = (By.CSS_SELECTOR, ".animate-spin")
    SKELETON_LOADER = (By.CSS_SELECTOR, "[class*='skeleton']")
    
    # Common UI elements
    BODY = (By.TAG_NAME, "body")
    MAIN_CONTENT = (By.TAG_NAME, "main")


class HomePageLocators:
    """Home page locators (Section 2 - News & Landing)."""

    NEWS_SECTION = (By.CSS_SELECTOR, "p.text-xl.lg\\:text-2xl.font-bold")
    NEWS_HEADER = (By.XPATH, "//p[contains(@class,'font-bold') and normalize-space()='News']")

    # News carousel/cards
    NEWS_CARDS_CONTAINER = (By.CSS_SELECTOR, "div[role='region'][aria-roledescription='carousel'] div.flex.-ml-4")
    NEWS_CARD = (By.CSS_SELECTOR, "div[role='group'][aria-roledescription='slide']")
    CARD_LINK = (By.CSS_SELECTOR, "a.block")
    CARD_TITLE = (By.CSS_SELECTOR, "p.text-sm, p.text-base, h3, h4")
    CARD_DATE = (By.CSS_SELECTOR, "p.mt-3, p.text-xs")
    CARD_CATEGORY = (By.CSS_SELECTOR, "span.text-xs, div.text-xs")
    CARD_IMAGE = (By.CSS_SELECTOR, "img")

    # Secondary news/article grid (below carousel)
    SECONDARY_NEWS_CARD = (By.CSS_SELECTOR, "div.group.relative.h-full a.block")
    SECONDARY_CARD_IMAGE = (By.CSS_SELECTOR, "img")

    # Category tags row - horizontal scrolling container with category filter links
    CATEGORY_TAG_ROW = (By.CSS_SELECTOR, "div.w-full.mb-4.overflow-x-auto")
    CATEGORY_TAG = (By.CSS_SELECTOR, "div.w-full.mb-4.overflow-x-auto a.inline-flex")

    # Properties promo section - section with Citiesabc Properties heading
    PROPERTIES_SECTION = (By.XPATH, "//section[.//h2[contains(text(),'Citiesabc Properties')]]")
    PROPERTIES_BACKGROUND = (By.XPATH, "//section[.//h2[contains(text(),'Citiesabc Properties')]]//div[contains(@style,'background-image')]")
    PROPERTIES_BUTTON = (By.XPATH, "//section[.//h2[contains(text(),'Citiesabc Properties')]]//a[contains(@href,'properties.citiesabc.com')]")

    # Ask Jasmin widget - floating button and expanded widget
    ASK_JASMIN_TOGGLE = (By.CSS_SELECTOR, "button.bg-black.text-white.rounded-\\[20px\\]")
    ASK_JASMIN_WIDGET = (By.CSS_SELECTOR, "div.bg-\\[\\#04040F\\].text-white.shadow-2xl.rounded-\\[24px\\]")
    ASK_JASMIN_MINIMIZE = (By.CSS_SELECTOR, "button.absolute.top-4.left-4.z-40")
    ASK_JASMIN_INPUT = (By.CSS_SELECTOR, "input[placeholder='Ask me anything...']")
    ASK_JASMIN_SEND = (By.CSS_SELECTOR, "form button[type='submit']")
    ASK_JASMIN_AUDIO = (By.CSS_SELECTOR, "button.absolute.top-4.right-4.z-30")


class CitiesPageLocators:
    """Cities listing locators (Section 4 - Cities Module)."""

    # Navigation
    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_CITIES = HeaderLocators.NAV_CITIES

    # Listing grid and cards
    CITY_CARD = (By.CSS_SELECTOR, "a[href^='/city/'] > div.w-full.flex.flex-col")
    CITY_CARD_IMAGE = (By.CSS_SELECTOR, "img[alt$='cover']")
    CITY_CARD_NAME = (By.CSS_SELECTOR, "h2.text-xl")
    CITY_CARD_DESC = (By.CSS_SELECTOR, "p.text-sm")
    CITY_CARD_STATS_ROW = (By.CSS_SELECTOR, "div.border-t")
    CITY_CARD_STAT_LABELS = (By.CSS_SELECTOR, "div.border-t span.text-xs")
    CITY_CARD_STAT_VALUES = (By.CSS_SELECTOR, "div.border-t span.font-medium")

    # Search/filter and sort
    FILTER_INPUT = (By.CSS_SELECTOR, "input[placeholder='Filter'][type='search']")
    SORT_BUTTON = (By.CSS_SELECTOR, "button[role='combobox']")


class CityDetailLocators:
    """City detail page locators (Section 4 detail subtests)."""

    HERO_TITLE = (By.XPATH, "//h1 | //h2")
    HERO_SUMMARY = (By.XPATH, "//h1/parent::div/following-sibling::p | //p[contains(@class,'text-white') or contains(@class,'text-gray')][1]")
    HERO_STATS = (By.XPATH, "//div[contains(@class,'grid') and .//span[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'country')]]")

    TOC_BUTTON = (By.XPATH, "//button[.//span[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'table of contents')]]")
    TOC_LINK = (By.XPATH, "//div[contains(@id,'wiki-content') or contains(@class,'wiki-content')]/parent::*//a | //a[contains(@href,'#wiki-content')]")

    SIDEBAR = (By.CSS_SELECTOR, "div.wiki-box-shadow")
    SIDEBAR_STATS = (By.XPATH, "//div[contains(@class,'wiki-box-shadow')]//div[contains(@class,'grid')]//div[contains(@class,'font-bold')]")
    SIDEBAR_SOCIAL = (By.XPATH, "//div[contains(@class,'wiki-box-shadow')]//a[contains(@href,'facebook') or contains(@href,'instagram') or contains(@href,'linkedin') or contains(@href,'twitter') or contains(@href,'youtube')]")
    SIDEBAR_MINI_SEARCH = (By.XPATH, "//div[contains(@class,'wiki-box-shadow')]//input")

    SHARE_SECTION = (By.XPATH, "//h3[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'share')]/ancestor::div[1]")
    SHARE_BUTTONS = (By.XPATH, "//h3[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'share')]/following::div[1]//button")

    BACK_TO_TOP = (By.XPATH, "//button[contains(@class,'rounded-full') and .//svg]")


class UniversitiesPageLocators:
    """Universities listing locators (Section 5 - Universities Module)."""

    # Navigation
    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_UNIVERSITIES = HeaderLocators.NAV_UNIVERSITIES

    # Listing grid and cards
    UNIVERSITY_CARD = (By.CSS_SELECTOR, "a[href^='/wiki/'] > div.w-full.flex")
    UNIVERSITY_CARD_IMAGE = (By.CSS_SELECTOR, "img[alt$='cover']")
    UNIVERSITY_CARD_NAME = (By.CSS_SELECTOR, "h2.text-xl")
    UNIVERSITY_CARD_DESC = (By.CSS_SELECTOR, "p.text-sm")

    # Search/filter and sort
    FILTER_INPUT = (By.CSS_SELECTOR, "input[placeholder='Filter'][type='search']")
    SORT_BUTTON = (By.CSS_SELECTOR, "button[role='combobox']")
    
    # Load More button
    LOAD_MORE_BUTTON = (By.XPATH, "//button[.//div[contains(text(),'Load More')]]")


class UniversityDetailLocators:
    """University detail page locators (Section 5 detail subtests)."""

    # Hero section
    HERO_TITLE = (By.XPATH, "//h1 | //h2")
    
    # Stats panel (right side)
    STATS_PANEL = (By.CSS_SELECTOR, "div.wiki-box-shadow")
    STATS_PANEL_IMAGE = (By.CSS_SELECTOR, "div.wiki-box-shadow img")
    STATS_PANEL_ROWS = (By.XPATH, "//div[contains(@class,'wiki-box-shadow')]//div[contains(@class,'grid')]//div[contains(@class,'font-bold')]")
    
    # Social links in stats panel
    SOCIAL_LINKS = (By.XPATH, "//div[contains(@class,'wiki-box-shadow')]//a[contains(@href,'facebook') or contains(@href,'instagram') or contains(@href,'linkedin') or contains(@href,'twitter') or contains(@href,'youtube')]")

    # Table of contents
    TOC_BUTTON = (By.XPATH, "//button[.//span[contains(text(),'Table of contents')]]")
    TOC_LINKS = (By.XPATH, "//a[contains(@href,'#wiki-content')]")

    # Back to top
    BACK_TO_TOP = (By.CSS_SELECTOR, "div.z-50.fixed.bottom-\\[18px\\] button.rounded-full")


class RankingsPageLocators:
    """Rankings/Lists listing locators (Section 6 - Lists & Rankings Module)."""

    # Navigation
    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_RANKINGS = HeaderLocators.NAV_RANKINGS

    # Page header
    PAGE_TITLE = (By.XPATH, "//p[contains(@class,'font-bold') and contains(text(),'Ranking')]")

    # Ranking cards on listing page
    RANKING_CARD = (By.CSS_SELECTOR, "a[href^='/page/'] div.rounded-lg")
    RANKING_CARD_IMAGE = (By.CSS_SELECTOR, "img")
    RANKING_CARD_TITLE = (By.CSS_SELECTOR, "h2.text-xl")


class RankingDetailLocators:
    """Ranking detail page locators (Section 6 detail subtests)."""

    # Hero section
    HERO_TITLE = (By.XPATH, "//h1 | //h2[contains(@class,'font-bold')]")

    # Search/filter field
    FILTER_INPUT = (By.CSS_SELECTOR, "input[placeholder='Filter...'][type='search']")

    # Ranking item cards
    RANKING_ITEM = (By.CSS_SELECTOR, "a[href^='/city/']")
    RANKING_ITEM_IMAGE = (By.CSS_SELECTOR, "img")
    RANKING_ITEM_TITLE = (By.CSS_SELECTOR, "h2.text-xl")
    RANKING_ITEM_DESC = (By.CSS_SELECTOR, "p.text-sm")
    RANKING_ITEM_STATS = (By.CSS_SELECTOR, "div.border-t span.font-medium")

    # Back to top
    BACK_TO_TOP = (By.CSS_SELECTOR, "div.z-50.fixed.bottom-\\[18px\\] button.rounded-full")


class NewsPageLocators:
    """News & Resources listing locators (Section 7)."""

    # Navigation
    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_NEWS = HeaderLocators.NAV_NEWS

    # Page header
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(),'News')]")

    # Article cards on listing page
    ARTICLE_CARD = (By.CSS_SELECTOR, "a.block[href^='/']")
    ARTICLE_CARD_IMAGE = (By.CSS_SELECTOR, "img")
    ARTICLE_CARD_TITLE = (By.CSS_SELECTOR, "h3.text-sm, h3.font-semibold")
    ARTICLE_CARD_AUTHOR = (By.CSS_SELECTOR, "span.font-medium")
    ARTICLE_CARD_DATE = (By.CSS_SELECTOR, "div.border-t span:last-child")

    # Load More button
    LOAD_MORE_BUTTON = (By.XPATH, "//button[.//div[contains(text(),'Load more')]]")


class ArticlePageLocators:
    """Article detail page locators (Section 7)."""

    # Article header
    ARTICLE_TITLE = (By.CSS_SELECTOR, "article h1, article h2, main article h1, main article h2")
    ARTICLE_DATE = (By.XPATH, "//article//p[contains(@class,'leading-7')][contains(., '20')] | //time")
    ARTICLE_AUTHOR = (By.XPATH, "//article//p[contains(@class,'font-bold')] | //a[contains(@href,'/author/')]")

    # Feature image
    FEATURE_IMAGE = (By.CSS_SELECTOR, "article img, main article img, figure img")

    # Article body
    ARTICLE_BODY = (By.CSS_SELECTOR, "article, main .prose, div.prose")
    ARTICLE_PARAGRAPH = (By.CSS_SELECTOR, "article p, main p")
    ARTICLE_HEADING = (By.CSS_SELECTOR, "article h2, article h3, main h2, main h3")

    # Internal and external links
    INTERNAL_LINK = (By.XPATH, "//article//a[starts-with(@href,'/')] | //main//a[starts-with(@href,'/')]")
    EXTERNAL_LINK = (By.XPATH, "//article//a[starts-with(@href,'http')] | //main//a[starts-with(@href,'http')]")

    # Sidebar with recommended articles
    SIDEBAR = (By.XPATH, "//div[.//h2[contains(text(),'More Articles')]]")
    SIDEBAR_ARTICLE = (By.XPATH, "//div[.//h2[contains(text(),'More Articles')]]//a")

    # Previous/Next navigation
    PREV_ARTICLE_LINK = (By.XPATH, "//a[.//h6[contains(text(),'Previous')]]")
    NEXT_ARTICLE_LINK = (By.XPATH, "//a[.//h6[contains(text(),'Next')]]")


class ExperiencesPageLocators:
    """Experiences page locators (Section 8)."""

    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_EXPERIENCES = HeaderLocators.NAV_EXPERIENCES

    # Search form
    SEARCH_FORM = (By.CSS_SELECTOR, "form")
    LOCATION_INPUT = (By.XPATH, "//input[contains(@placeholder,'place') or contains(@placeholder,'location')]")
    DATE_BUTTON = (By.XPATH, "//div[contains(@class,'calendar')]//button | //button[contains(@class,'calendar')]")
    CURRENCY_COMBO = (By.XPATH, "//button[@role='combobox'][.//span[contains(text(),'USD') or contains(text(),'Currency')]]")
    PEOPLE_INPUT = (By.CSS_SELECTOR, "input[type='number']")
    TOUR_TYPE_COMBO = (By.XPATH, "//button[@role='combobox'][.//span[contains(text(),'tours') or contains(text(),'Tour')]]")
    SEARCH_BUTTON = (By.XPATH, "//button[@type='submit']")

    # Experience cards grid
    EXPERIENCE_SECTION = (By.CSS_SELECTOR, "main section")
    EXPERIENCE_CARD = (By.CSS_SELECTOR, "a[href*='viator.com']")
    CARD_IMAGE = (By.CSS_SELECTOR, "img")
    CARD_TITLE = (By.CSS_SELECTOR, "h3")
    CARD_PRICE = (By.XPATH, ".//div[contains(@class,'top-4') and contains(@class,'right-4')]")
    CARD_RATING = (By.XPATH, ".//span[@class='font-semibold']")
    CARD_DURATION = (By.XPATH, ".//div[.//svg[contains(@class,'lucide-clock')]]//span")
    BOOK_BUTTON = (By.XPATH, ".//div[contains(text(),'Book Experience')]")


class MarketplacePageLocators:
    """Marketplace page locators (Section 9)."""

    MENU_TOGGLE = HeaderLocators.MENU_TOGGLE
    NAV_MARKETPLACE = HeaderLocators.NAV_MARKETPLACE

    # Page header
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(),'Cities')]")

    # Filter dropdowns
    PRODUCT_TYPE_DROPDOWN = (By.XPATH, "//button[.//span[contains(text(),'All Products') or contains(text(),'Products')]]")
    SORT_ORDER_DROPDOWN = (By.XPATH, "//button[.//span[contains(text(),'Selling') or contains(text(),'Price')]]")
    COUNTRY_DROPDOWN = (By.XPATH, "//button[contains(@class,'rounded-xl') and contains(@class,'h-[44px]')]")
    DROPDOWN_OPTION = (By.XPATH, "//div[contains(@class,'absolute')]//button[contains(@class,'hover:bg')]")

    # Product grid
    PRODUCT_GRID = (By.CSS_SELECTOR, "div.grid")
    PRODUCT_CARD = (By.CSS_SELECTOR, "a[href*='wisdomia.ai']")
    CARD_IMAGE = (By.CSS_SELECTOR, "img")
    CARD_TITLE = (By.CSS_SELECTOR, "h3")
    CARD_PRICE = (By.CSS_SELECTOR, "#price-collection, span[id='price-collection']")

    # Load More button
    LOAD_MORE_BUTTON = (By.XPATH, "//button[.//div[contains(text(),'Load More')]]")
