"""
Flask-based UI for CitiesABC smoke tests with Tailwind-powered frontend.
Keeps existing test execution flow while providing a custom HTML/CSS/JS experience.
"""
from __future__ import annotations

import os
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, Tuple
import xml.etree.ElementTree as ET
import json

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    url_for,
)
from fpdf import FPDF


# ---------- Paths and constants ----------
PROJECT_ROOT = Path(__file__).parent
VENV_PYTHON = PROJECT_ROOT / "venv" / "Scripts" / "python.exe"
REPORTS_DIR = PROJECT_ROOT / "reports" / "pdf_runs"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Section-based test mapping
TEST_SECTIONS: Dict[str, Dict[str, Dict[str, str | None]]] = {
    "All Sections": {
        "All Sections": {"path": "tests", "node": None},
    },
    "Section 1": {
        "All Tests (Section 1)": {"path": "tests/test_section_01_general.py", "node": None},
        "GSA-001: HTTPS Protocol": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_001_site_loads_over_https"},
        "GSA-002: Cookie Banner Appears": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_002_cookie_banner_appears"},
        "GSA-003: Accept Cookies": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_003_cookie_accept_dismisses_banner"},
        "GSA-004: Reject Cookies": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_004_cookie_reject_allows_site_usage"},
        "GSA-005: Hamburger Menu": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_005_hamburger_menu_works"},
        "GSA-006: Navigation Links": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_006_global_navigation_links"},
        "GSA-007: Footer Social Icons": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_007_footer_social_icons"},
        "GSA-008: Footer Email Link": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_008_footer_email_link"},
        "GSA-009: Back to Top": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_009_back_to_top_works"},
        "GSA-010: Smart Cities Link": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_010_smart_cities_link"},
        "GSA-011: Saudi Arabia Link": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_011_saudi_arabia_link"},
        "GSA-012: Malaysia Link": {"path": "tests/test_section_01_general.py", "node": "TestGeneralSiteAccessibility::test_gsa_012_malaysia_link"},
    },
    "Section 2": {
        "All Tests (Section 2)": {"path": "tests/test_section_02_home.py", "node": None},
        "HPL-001: News metadata": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_001_news_cards_render_metadata"},
        "HPL-002: News images": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_002_news_card_hover_images"},
        "HPL-003: News opens article": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_003_news_card_click_opens_article"},
        "HPL-004: Tags filter": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_004_category_tags_filter"},
        "HPL-005: Tag state": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_005_category_active_state"},
        "HPL-006: Properties promo renders": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_006_properties_section_renders"},
        "HPL-007: Properties button": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_007_properties_button_opens_portal"},
        "HPL-008: Ask Jasmin opens (Manual)": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_008_ask_jasmin_opens", "manual": True},
        "HPL-009: Ask Jasmin minimise (Manual)": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_009_ask_jasmin_minimise", "manual": True},
        "HPL-010: Ask Jasmin responds (Manual)": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_010_ask_jasmin_responds", "manual": True},
        "HPL-011: Ask Jasmin audio controls (Manual)": {"path": "tests/test_section_02_home.py", "node": "TestHomePage::test_hpl_011_ask_jasmin_audio_controls", "manual": True},
    },
    "Section 3": {
        "All Tests (Section 3) (Manual)": {"path": "tests/test_section_03_search.py", "node": None, "manual": True},
        "SF-001: Global search opens (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_001_global_search_overlay_opens", "manual": True},
        "SF-002: Global search returns results (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_002_global_search_returns_results", "manual": True},
        "SF-003: Global search tabs update (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_003_global_search_tabs_update", "manual": True},
        "SF-004: Global search opens destination (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_004_global_search_opens_destination", "manual": True},
        "SF-005: Global search no results (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_005_global_search_no_results", "manual": True},
        "SF-006: Cities inline search (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_006_cities_inline_search", "manual": True},
        "SF-007: Universities inline search (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_007_universities_inline_search", "manual": True},
        "SF-008: Ranking search filters (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_008_ranking_search_filters", "manual": True},
        "SF-009: Ranking search closes overlay (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_009_ranking_search_overlay_closes", "manual": True},
        "SF-010: Search performance (Manual)": {"path": "tests/test_section_03_search.py", "node": "TestSearch::test_sf_010_search_performance", "manual": True},
    },
    "Section 4": {
        "All Tests (Section 4)": {"path": "tests/test_section_04_cities.py", "node": None},
        "CIL-001: Cities listing loads": {"path": "tests/test_section_04_cities.py", "node": "TestCitiesListing::test_cil_001_listing_loads_with_cards"},
        "CIL-002: Cities listing search": {"path": "tests/test_section_04_cities.py", "node": "TestCitiesListing::test_cil_002_listing_search_filters"},
        "CIL-003: Cities sort dropdown": {"path": "tests/test_section_04_cities.py", "node": "TestCitiesListing::test_cil_003_listing_sort_changes_order"},
        "CIL-004: City links open detail": {"path": "tests/test_section_04_cities.py", "node": "TestCitiesListing::test_cil_004_city_links_open_detail"},
        "CID-001: City hero loads": {"path": "tests/test_section_04_cities.py", "node": "TestCityDetail::test_cid_001_city_detail_hero"},
        "CID-002: Table of contents": {"path": "tests/test_section_04_cities.py", "node": "TestCityDetail::test_cid_002_table_of_contents"},
        "CID-003: Sidebar stats & social": {"path": "tests/test_section_04_cities.py", "node": "TestCityDetail::test_cid_003_sidebar_stats_and_social"},
        "CID-004: Share icons": {"path": "tests/test_section_04_cities.py", "node": "TestCityDetail::test_cid_004_share_section"},
        "CID-005: Back to top": {"path": "tests/test_section_04_cities.py", "node": "TestCityDetail::test_cid_005_back_to_top"},
    },
    "Section 5": {
        "All Tests (Section 5)": {"path": "tests/test_section_05_universities.py", "node": None},
        "UNI-L-001: Universities listing loads": {"path": "tests/test_section_05_universities.py", "node": "TestUniversitiesListing::test_uni_l_001_listing_loads_with_cards"},
        "UNI-L-002: Universities search": {"path": "tests/test_section_05_universities.py", "node": "TestUniversitiesListing::test_uni_l_002_listing_search_filters"},
        "UNI-L-003: Universities sort dropdown": {"path": "tests/test_section_05_universities.py", "node": "TestUniversitiesListing::test_uni_l_003_listing_sort_changes_order"},
        "UNI-L-004: University links open detail": {"path": "tests/test_section_05_universities.py", "node": "TestUniversitiesListing::test_uni_l_004_university_links_open_detail"},
        "UNI-D-001: University hero loads": {"path": "tests/test_section_05_universities.py", "node": "TestUniversityDetail::test_uni_d_001_university_detail_hero"},
        "UNI-D-002: Stats panel displays": {"path": "tests/test_section_05_universities.py", "node": "TestUniversityDetail::test_uni_d_002_stats_panel_present"},
        "UNI-D-003: Table of contents": {"path": "tests/test_section_05_universities.py", "node": "TestUniversityDetail::test_uni_d_003_table_of_contents"},
        "UNI-D-004: Check broken links": {"path": "tests/test_section_05_universities.py", "node": "TestUniversityDetail::test_uni_d_004_check_multiple_universities"},
        "UNI-D-005: Back to top": {"path": "tests/test_section_05_universities.py", "node": "TestUniversityDetail::test_uni_d_005_back_to_top"},
    },
    "Section 6": {
        "All Tests (Section 6)": {"path": "tests/test_section_06_rankings.py", "node": None},
        "LAR-L-001: Rankings listing loads": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingsListing::test_lar_l_001_listing_loads_with_cards"},
        "LAR-L-002: Ranking links open detail": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingsListing::test_lar_l_002_ranking_links_open_detail"},
        "LAR-D-001: Ranking detail hero": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_001_ranking_detail_hero"},
        "LAR-D-002: Ranked items render": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_002_ranked_items_render"},
        "LAR-D-003: Ranking search filters": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_003_ranking_search_filters"},
        "LAR-D-004: Search result destination": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_004_search_result_opens_destination"},
        "LAR-D-005: Ranking rows link": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_005_ranking_rows_link_to_detail"},
        "LAR-D-006: Back to top": {"path": "tests/test_section_06_rankings.py", "node": "TestRankingDetail::test_lar_d_006_back_to_top"},
    },
    "Section 7": {
        "All Tests (Section 7)": {"path": "tests/test_section_07_news.py", "node": None},
        "NR-001: Article pages open": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_001_article_pages_open"},
        "NR-002: Article header metadata": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_002_article_header_metadata"},
        "NR-003: Images render": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_003_images_render"},
        "NR-004: Body content and links": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_004_body_content_and_links"},
        "NR-005: External links": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_005_external_links"},
        "NR-006: Sidebar displays": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_006_sidebar_displays"},
        "NR-007: Sidebar links": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_007_sidebar_links"},
        "NR-008: Prev/Next navigation": {"path": "tests/test_section_07_news.py", "node": "TestNewsResources::test_nr_008_prev_next_navigation"},
    },
    "Section 8": {
        "All Tests (Section 8)": {"path": "tests/test_section_08_experiences.py", "node": None},
        "EXP-001: Experiences page loads": {"path": "tests/test_section_08_experiences.py", "node": "TestExperiences::test_exp_001_page_loads"},
        "EXP-002: Experiences search fields": {"path": "tests/test_section_08_experiences.py", "node": "TestExperiences::test_exp_002_search_fields_interactive"},
        "EXP-003: Experience cards info": {"path": "tests/test_section_08_experiences.py", "node": "TestExperiences::test_exp_003_cards_have_required_info"},
        "EXP-004: Experience data anomalies": {"path": "tests/test_section_08_experiences.py", "node": "TestExperiences::test_exp_004_data_anomalies_logged"},
        "EXP-005: Book Experience button": {"path": "tests/test_section_08_experiences.py", "node": "TestExperiences::test_exp_005_book_button_opens_external"},
    },
    "Section 9": {
        "All Tests (Section 9)": {"path": "tests/test_section_09_marketplace.py", "node": None},
        "MKT-001: Marketplace page loads": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_001_page_loads"},
        "MKT-002: Product cards display": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_002_cards_display_required_details"},
        "MKT-003: Search bar filters": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_003_search_bar_filters"},
        "MKT-004: Load More button": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_004_load_more_button"},
        "MKT-005: Product opens wisdomia.ai": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_005_product_opens_external"},
        "MKT-006: Filter dropdowns": {"path": "tests/test_section_09_marketplace.py", "node": "TestMarketplace::test_mkt_006_filter_dropdowns"},
    },
    "Section 10": {
        "All Tests (Section 10)": {"path": "tests/test_section_10_ui_performance.py", "node": None},
        "UIP-001: Responsive layout": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_001_responsive_layout"},
        "UIP-002: Touch targets mobile": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_002_touch_targets"},
        "UIP-003: Images HTTPS": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_003_images_https"},
        "UIP-004: Lazy load images": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_004_lazy_load_images"},
        "UIP-005: Page load times": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_005_page_load_times"},
        "UIP-006: UI responsiveness": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_006_ui_responsiveness"},
        "UIP-007: Skeleton loaders": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_007_skeleton_loaders"},
        "UIP-008: Keyboard navigation": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_008_keyboard_navigation"},
        "UIP-009: Alt text & headings": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_009_alt_text_and_headings"},
        "UIP-010: Screen reader basics": {"path": "tests/test_section_10_ui_performance.py", "node": "TestUIPerformance::test_uip_010_screen_reader_basics"},
    },
}


# ---------- PDF and result parsing ----------
class TestReportPDF(FPDF):
    """Custom PDF report generator."""

    def header(self):
        self.set_font("Arial", "B", 15)
        self.cell(0, 10, "CitiesABC Automation Test Report", 0, 1, "C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")


def parse_results(xml_path: Path) -> Tuple[Dict[str, int], list[Dict[str, str]]]:
    """Parse JUnit XML for summary and test details."""
    summary = {"total": 0, "passed": 0, "failed": 0, "errors": 0}
    details: list[Dict[str, str]] = []

    if not xml_path.exists():
        return summary, details

    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        testsuite = root.find("testsuite") or root

        total = int(testsuite.attrib.get("tests", 0))
        failures = int(testsuite.attrib.get("failures", 0))
        errors = int(testsuite.attrib.get("errors", 0))
        passed = total - failures - errors

        summary.update({"total": total, "passed": passed, "failed": failures, "errors": errors})

        for testcase in testsuite.findall("testcase"):
            name = testcase.attrib.get("name", "")
            status = "PASSED"
            message = ""
            failure = testcase.find("failure")
            error = testcase.find("error")
            if failure is not None:
                status = "FAILED"
                message = failure.attrib.get("message", "Unknown Failure")
            elif error is not None:
                status = "ERROR"
                message = error.attrib.get("message", "Unknown Error")
            details.append({"name": name, "status": status, "message": message})
    except Exception:
        # Leave summary as zeros if parsing fails
        pass

    return summary, details


def generate_pdf_report(run_folder: Path, xml_file: Path, execution_log: str) -> Path:
    """Generate a PDF report from the run execution."""
    pdf = TestReportPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    pdf.cell(200, 10, txt=f"Execution Time: {timestamp}", ln=1)

    summary, details = parse_results(xml_file)

    # Summary
    pdf.ln(8)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(200, 10, txt="Execution Summary", ln=1)
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Total Tests: {summary['total']}", ln=1)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(200, 10, txt=f"Passed: {summary['passed']}", ln=1)
    pdf.set_text_color(255, 0, 0)
    pdf.cell(200, 10, txt=f"Failed: {summary['failed']}", ln=1)
    pdf.set_text_color(255, 165, 0)
    pdf.cell(200, 10, txt=f"Errors: {summary['errors']}", ln=1)
    pdf.set_text_color(0, 0, 0)

    # Details
    pdf.ln(8)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(200, 10, txt="Test Details", ln=1)
    pdf.set_font("Arial", size=10)
    for test in details:
        status = test["status"]
        name = test["name"]
        if status == "PASSED":
            pdf.set_text_color(0, 128, 0)
        elif status == "FAILED":
            pdf.set_text_color(255, 0, 0)
        else:
            pdf.set_text_color(255, 165, 0)
        pdf.cell(30, 8, txt=f"[{status}]", border=0)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(0, 8, txt=name, ln=1)
        if test["message"]:
            pdf.set_font("Arial", "I", 9)
            pdf.set_text_color(100, 100, 100)
            pdf.multi_cell(0, 5, txt=f"Details: {test['message']}")
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Arial", size=10)
            pdf.ln(1)

    # Save PDF
    pdf_path = run_folder / f"Report_{datetime.now().strftime('%H%M%S')}.pdf"
    pdf.output(str(pdf_path))
    return pdf_path


# ---------- Test runner ----------
def resolve_target(section: str, test_key: str) -> Dict[str, str | None]:
    """Resolve pytest target path and nodeid from section/test selection."""
    if section not in TEST_SECTIONS:
        raise ValueError("Invalid section selection")
    section_tests = TEST_SECTIONS[section]
    if test_key not in section_tests:
        raise ValueError("Invalid test selection")
    return section_tests[test_key]


def run_tests_once(section: str, test_key: str, headless: bool) -> Dict:
    """Run pytest for the selected section/test and return results."""
    target_info = resolve_target(section, test_key)

    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_folder = REPORTS_DIR / run_id
    run_folder.mkdir(parents=True, exist_ok=True)
    xml_report_path = run_folder / "results.xml"

    env = os.environ.copy()
    env["HEADLESS"] = "true" if headless else "false"

    target_path = target_info["path"]
    node = target_info["node"]
    target = target_path if node is None else f"{target_path}::{node}"
    cmd = [
        str(VENV_PYTHON),
        "-m",
        "pytest",
        target,
        "-v",
        f"--junitxml={xml_report_path}",
    ]

    process = subprocess.run(
        cmd,
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        env=env,
    )

    full_log = (process.stdout or "") + "\n" + (process.stderr or "")
    summary, details = parse_results(xml_report_path)
    pdf_path = generate_pdf_report(run_folder, xml_report_path, full_log)

    return {
        "summary": summary,
        "details": details,
        "log": full_log,
        "run_id": run_id,
        "pdf_url": url_for("download_report", run_id=run_id, filename=pdf_path.name),
        "return_code": process.returncode,
    }


def stream_tests(section: str, test_key: str, headless: bool):
    """Generator to stream pytest output as Server-Sent Events."""
    target_info = resolve_target(section, test_key)

    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_folder = REPORTS_DIR / run_id
    run_folder.mkdir(parents=True, exist_ok=True)
    xml_report_path = run_folder / "results.xml"

    env = os.environ.copy()
    env["HEADLESS"] = "true" if headless else "false"

    target_path = target_info["path"]
    node = target_info["node"]
    target = target_path if node is None else f"{target_path}::{node}"
    cmd = [
        str(VENV_PYTHON),
        "-m",
        "pytest",
        target,
        "-v",
        f"--junitxml={xml_report_path}",
    ]

    process = subprocess.Popen(
        cmd,
        cwd=str(PROJECT_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        env=env,
        bufsize=1,
        universal_newlines=True,
    )

    full_log = ""
    try:
        for line in iter(process.stdout.readline, ""):
            if line:
                full_log += line
                yield f"data: {line.rstrip()}\n\n"
            if process.poll() is not None:
                break
    finally:
        process.wait()

    summary, details = parse_results(xml_report_path)
    pdf_path = generate_pdf_report(run_folder, xml_report_path, full_log)
    pdf_url = f"/download/{run_id}/{pdf_path.name}"
    payload = {
        "ok": True,
        "summary": summary,
        "details": details,
        "log": full_log,
        "run_id": run_id,
        "pdf_url": pdf_url,
    }
    yield f"event: done\ndata: {json.dumps(payload)}\n\n"


# ---------- Flask app ----------
app = Flask(__name__, static_folder="static", template_folder="templates")


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", sections=TEST_SECTIONS)


@app.route("/run-tests", methods=["POST"])
def run_tests_endpoint():
    payload = request.get_json(force=True, silent=True) or {}
    section = payload.get("section", "Section 1")
    test_key = payload.get("test_key", "All Tests (Section 1)")
    headless = bool(payload.get("headless", True))

    try:
        result = run_tests_once(section, test_key, headless)
        return jsonify(
            {
                "ok": True,
                "summary": result["summary"],
                "details": result["details"],
                "log": result["log"],
                "pdf_url": result["pdf_url"],
                "run_id": result["run_id"],
            }
        )
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400


@app.route("/download/<run_id>/<filename>", methods=["GET"])
def download_report(run_id: str, filename: str):
    folder = REPORTS_DIR / run_id
    if not folder.exists():
        return "Report not found", 404
    return send_from_directory(folder, filename, as_attachment=True)


@app.route("/run-tests-stream", methods=["GET"])
def run_tests_stream():
    section = request.args.get("section", "Section 1")
    test_key = request.args.get("test_key", "All Tests (Section 1)")
    headless = request.args.get("headless", "true").lower() != "false"

    def event_stream():
        try:
            yield from stream_tests(section, test_key, headless)
        except Exception as exc:
            err_payload = {"ok": False, "error": str(exc)}
            yield f"event: done\ndata: {json.dumps(err_payload)}\n\n"

    return app.response_class(event_stream(), mimetype="text/event-stream")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
