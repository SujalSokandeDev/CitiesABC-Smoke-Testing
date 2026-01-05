# CitiesABC Smoke Testing Automation

A Selenium-based automated testing framework for smoke testing the CitiesABC web platform. Built with Python, pytest, and a Flask-based web interface for easy test execution.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running Tests](#running-tests)
5. [Project Structure](#project-structure)
6. [Test Sections](#test-sections)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before setting up this framework, ensure the following are installed on your system:

| Requirement | Version | Notes |
|-------------|---------|-------|
| Python | 3.10 or higher | Download from https://python.org |
| Google Chrome | Latest stable | Download from https://google.com/chrome |
| Git | Any recent version | Optional, for cloning repository |

**Note:** ChromeDriver is handled automatically by the `webdriver-manager` package. You only need to have Chrome browser installed.

---

## Installation

### Step 1: Clone or Download the Repository

```bash
git clone <repository-url>
cd CitiesABC-Smoke-Testing-Automation
```

Or download and extract the ZIP file.

### Step 2: Create a Virtual Environment

A virtual environment isolates project dependencies from your system Python installation.

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear in your terminal prompt, indicating the virtual environment is active.

### Step 3: Install Dependencies

With the virtual environment activated:

```bash
pip install -r requirements.txt
```

This installs all required Python packages including Selenium, pytest, Flask, and related libraries.

### Step 4: Configure Environment

Copy the example environment file:

**Windows:**
```powershell
copy .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

The default settings work for most cases. See [Configuration](#configuration) for customization options.

---

## Configuration

The `.env` file controls framework behavior:

```ini
# Base URL for testing
CITIESABC_BASE_URL=https://citiesabc.com

# Browser settings
BROWSER=chrome
HEADLESS=true          # Set to 'false' to see browser during tests

# Timeout settings (seconds)
IMPLICIT_WAIT=5
EXPLICIT_WAIT=15
PAGE_LOAD_TIMEOUT=30

# Report paths
SCREENSHOT_DIR=reports/screenshots
ALLURE_RESULTS_DIR=reports/allure-results
```

### Key Settings

| Setting | Default | Description |
|---------|---------|-------------|
| HEADLESS | true | Run browser in background (no visible window) |
| PAGE_LOAD_TIMEOUT | 30 | Maximum seconds to wait for page loads |
| IMPLICIT_WAIT | 5 | Default wait time for element lookups |

---

## Running Tests

### Option 1: Flask Web Interface (Recommended)

The web interface provides a user-friendly way to run tests with real-time output and PDF reports.

1. Start the Flask application:
   ```bash
   python flask_app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Select a section and specific test from the dropdown menus.

4. Click "Run Selected Tests" to execute.

5. View results in the interface and optionally download PDF reports.

### Option 2: Command Line (pytest)

Run tests directly using pytest:

```bash
# Activate virtual environment first
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run all tests
pytest tests/ -v

# Run a specific section
pytest tests/test_section_01_general.py -v

# Run with visible browser
set HEADLESS=false
pytest tests/test_section_01_general.py -v

# Run multiple sections
pytest tests/test_section_01_general.py tests/test_section_02_cities.py -v
```

---

## Project Structure

```
CitiesABC-Smoke-Testing-Automation/
│
├── config/                     # Configuration modules
│   ├── settings.py             # Pydantic settings loader
│   └── logging.py              # Logging configuration
│
├── pages/                      # Page Object Model classes
│   ├── base_page.py            # Base class with common methods
│   ├── locators.py             # Element locators for all pages
│   ├── home_page.py            # Home page interactions
│   ├── cities_page.py          # Cities listing page
│   ├── city_detail_page.py     # City detail page
│   ├── universities_page.py    # Universities page
│   ├── rankings_page.py        # Rankings listing page
│   ├── ranking_detail_page.py  # Ranking detail page
│   ├── news_page.py            # News listing page
│   ├── article_page.py         # Article detail page
│   ├── experiences_page.py     # Experiences page
│   └── marketplace_page.py     # Marketplace page
│
├── tests/                      # Test modules
│   ├── conftest.py             # Pytest fixtures and hooks
│   ├── test_section_01_general.py
│   ├── test_section_02_cities.py
│   ├── test_section_03_city_detail.py
│   ├── test_section_04_city_detail_tabs.py
│   ├── test_section_05_universities.py
│   ├── test_section_06_rankings.py
│   ├── test_section_07_news.py
│   ├── test_section_08_experiences.py
│   ├── test_section_09_marketplace.py
│   └── test_section_10_ui_performance.py
│
├── reports/                    # Test output directory
│   ├── allure-results/         # Allure report data
│   ├── screenshots/            # Failure screenshots
│   └── pdf_runs/               # PDF reports from Flask UI
│
├── static/                     # Flask static files
├── templates/                  # Flask HTML templates
│
├── flask_app.py                # Flask web UI application
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
├── .env.example                # Environment template
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

---

## Test Sections

| Section | Module | Description | Test Count |
|---------|--------|-------------|------------|
| 1 | General Site Access | Homepage, navigation, footer, modals | 12 tests |
| 2 | Cities Listing | Cities page grid, search, filtering | 3 tests |
| 3 | City Detail Content | City page hero, statistics, tabs | 3 tests |
| 4 | City Detail Tabs | Overview, Universities, Rankings tabs | 4 tests |
| 5 | Universities | University listing and detail pages | 6 tests |
| 6 | Lists and Rankings | Rankings listing and detail pages | 8 tests |
| 7 | News and Resources | News articles, sidebar, navigation | 8 tests |
| 8 | Experiences | Experiences page, cards, booking links | 5 tests |
| 9 | Marketplace | Product grid, filters, external links | 6 tests |
| 10 | UI and Performance | Responsiveness, images, accessibility | 10 tests |

**Total: 65 automated test cases**

---

## Troubleshooting

### Chrome browser not found

Ensure Google Chrome is installed and accessible. The framework uses `webdriver-manager` to automatically download the matching ChromeDriver version.

### Tests timing out

Increase timeout values in the `.env` file:
```ini
PAGE_LOAD_TIMEOUT=60
IMPLICIT_WAIT=15
```

### Port 5000 already in use

If another application is using port 5000, modify `flask_app.py`:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Change to available port
```

### Virtual environment not activating

Ensure you are in the project directory and using the correct activation command for your operating system.

### Permission errors on Windows

Run PowerShell as Administrator, or use Command Prompt instead.

---

## Dependencies

Core packages installed via `requirements.txt`:

| Package | Purpose |
|---------|---------|
| selenium | Browser automation |
| pytest | Test framework |
| pytest-xdist | Parallel test execution |
| allure-pytest | Test reporting |
| webdriver-manager | Automatic ChromeDriver management |
| Flask | Web UI framework |
| fpdf | PDF report generation |
| python-dotenv | Environment file loading |
| pydantic | Settings validation |

---

## License

Private and Confidential

Copyright ztudium limited, London, UK.
Company Number: 07743723
Registered Office: 85 Great Portland Street, First Floor, London, W1W 7LT

---

## Support

For issues or questions, contact the QA team or raise an issue in the repository.
