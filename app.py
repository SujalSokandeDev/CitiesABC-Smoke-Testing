"""

CitiesABC Quality Center - Test Runner UI

Clean, simple dashboard with detailed PDF reporting and progress tracking.

"""

import streamlit as st

import subprocess

import os

import re

import time

from pathlib import Path

from datetime import datetime

from fpdf import FPDF

import xml.etree.ElementTree as ET



# Page configuration

st.set_page_config(

    page_title="CitiesABC Quality Center",

    layout="wide",

    initial_sidebar_state="expanded"

)



# Clean CSS - light, focused test-console look

st.markdown(

    """

<style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');



    :root {

        --bg: #ffffff;

        --panel: #f8f9fb;

        --text: #0f172a;

        --muted: #566074;

        --border: #e5e7eb;

        --accent: #2563eb;

        --success: #16a34a;

    }



    .stApp {

        background: var(--bg);

        color: var(--text);

        font-family: 'Inter', sans-serif;

    }



    /* Sidebar as slim utility column */

    [data-testid="stSidebar"] {

        background: var(--panel);

        border-right: 1px solid var(--border);

    }

    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {

        color: var(--text);

    }



    /* Headings */

    h1, h2, h3, h4, h5, h6 {

        color: var(--text);

        font-weight: 600;

        letter-spacing: -0.01em;

    }



    /* Buttons */

    .stButton > button {

        background: var(--accent) !important;

        color: #fff !important;

        border: 1px solid var(--accent) !important;

        border-radius: 10px !important;

        padding: 0.65rem 1.2rem;

        font-weight: 600;

        box-shadow: none;

    }

    .stButton > button:hover {

        filter: brightness(1.04);

    }



    /* Inputs */

    .stSelectbox div[data-baseweb="select"] {

        background: #f1f5f9;

        border-radius: 10px;

        border: 1px solid var(--border);

        box-shadow: none;

        color: var(--text);

        min-height: 44px;

    }

    div[data-baseweb="popover"] {

        background: #f8fafc !important;

        color: var(--text) !important;

        border: 1px solid var(--border) !important;

        box-shadow: 0 12px 32px rgba(15, 23, 42, 0.12) !important;

    }

    div[data-baseweb="menu"] li {

        color: var(--text) !important;

        background: #f8fafc !important;

    }

    div[data-baseweb="menu"] li:hover {

        background: #e5e7eb !important;

    }

    .stRadio > div {

        gap: 0.6rem;

        background: #f8fafc;

        padding: 0.65rem 0.75rem;

        border: 1px solid var(--border);

        border-radius: 10px;

    }



    /* Panels */

    .panel {

        background: var(--panel);

        border: 1px solid var(--border);

        border-radius: 14px;

        padding: 1rem;

    }

    .panel.tight {

        padding: 0.75rem 1rem;

    }

    .pill {

        display: inline-flex;

        align-items: center;

        gap: 0.35rem;

        padding: 0.35rem 0.7rem;

        border-radius: 999px;

        background: #eef2ff;

        color: var(--text);

        border: 1px solid var(--border);

        font-weight: 600;

    }

    .pill.success {

        background: #ecfdf3;

        color: var(--success);

        border-color: #bbf7d0;

    }



    /* Log area */

    .log-card pre {

        background: #0b1221 !important;

        color: #e5e7eb !important;

        border-radius: 10px;

        border: 1px solid #111827;

        padding: 1rem;

        font-size: 0.9rem;

    }



    /* Subtle separator */

    .divider {

        width: 100%;

        height: 1px;

        background: var(--border);

        margin: 0.5rem 0 1rem 0;

    }

</style>

""",

    unsafe_allow_html=True,

)



PROJECT_ROOT = Path(__file__).parent

VENV_PYTHON = PROJECT_ROOT / "venv" / "Scripts" / "python.exe"

REPORTS_DIR = PROJECT_ROOT / "reports" / "pdf_runs"



# Ensure reports dir exists

REPORTS_DIR.mkdir(parents=True, exist_ok=True)





class TestReportPDF(FPDF):

    """Custom PDF Report Generator."""



    def header(self):

        self.set_font("Arial", "B", 15)

        self.cell(0, 10, "CitiesABC Automation Test Report", 0, 1, "C")

        self.ln(5)



    def footer(self):

        self.set_y(-15)

        self.set_font("Arial", "I", 8)

        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")





def generate_pdf_report(run_folder: Path, xml_file: Path, execution_log: str):

    """Generate a PDF report from the run execution."""

    pdf = TestReportPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)



    # Metadata

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    pdf.cell(200, 10, txt=f"Execution Time: {timestamp}", ln=1)



    # Try parsing XML if it exists

    passed = 0

    failed = 0

    errors = 0

    total = 0

    test_results = []



    if xml_file.exists():

        try:

            tree = ET.parse(xml_file)

            root = tree.getroot()

            testsuite = root.find("testsuite") or root



            passed = int(testsuite.attrib.get("tests", 0)) - int(testsuite.attrib.get("failures", 0)) - int(testsuite.attrib.get("errors", 0))

            failed = int(testsuite.attrib.get("failures", 0))

            errors = int(testsuite.attrib.get("errors", 0))

            total = int(testsuite.attrib.get("tests", 0))



            for testcase in testsuite.findall("testcase"):

                name = testcase.attrib.get("name")

                status = "PASSED"

                error_msg = ""

                failure = testcase.find("failure")

                error = testcase.find("error")



                if failure is not None:

                    status = "FAILED"

                    error_msg = failure.attrib.get("message", "Unknown Failure")

                elif error is not None:

                    status = "ERROR"

                    error_msg = error.attrib.get("message", "Unknown Error")



                test_results.append({"name": name, "status": status, "error": error_msg})

        except Exception as e:

            pdf.cell(200, 10, txt=f"Error parsing results: {e}", ln=1)



    # Summary Section

    pdf.ln(10)

    pdf.set_font("Arial", "B", 14)

    pdf.cell(200, 10, txt="Execution Summary", ln=1)

    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt=f"Total Tests: {total}", ln=1)

    pdf.set_text_color(0, 128, 0)

    pdf.cell(200, 10, txt=f"Passed: {passed}", ln=1)

    pdf.set_text_color(255, 0, 0)

    pdf.cell(200, 10, txt=f"Failed: {failed}", ln=1)

    pdf.set_text_color(255, 165, 0)

    pdf.cell(200, 10, txt=f"Errors: {errors}", ln=1)

    pdf.set_text_color(0, 0, 0)



    # Details Section

    pdf.ln(10)

    pdf.set_font("Arial", "B", 14)

    pdf.cell(200, 10, txt="Test Details", ln=1)

    pdf.set_font("Arial", size=10)



    for test in test_results:

        status = test["status"]

        name = test["name"]



        if status == "PASSED":

            pdf.set_text_color(0, 128, 0)

        elif status == "FAILED":

            pdf.set_text_color(255, 0, 0)

        else:

            pdf.set_text_color(255, 165, 0)



        pdf.cell(30, 10, txt=f"[{status}]", border=0)

        pdf.set_text_color(0, 0, 0)

        pdf.cell(0, 10, txt=name, ln=1)



        if test["error"]:

            pdf.set_font("Arial", "I", 9)

            pdf.set_text_color(100, 100, 100)

            pdf.multi_cell(0, 5, txt=f"Details: {test['error']}")

            pdf.set_text_color(0, 0, 0)

            pdf.set_font("Arial", size=10)

            pdf.ln(2)



    pdf_path = run_folder / f"Report_{datetime.now().strftime('%H%M%S')}.pdf"

    pdf.output(str(pdf_path))

    return pdf_path





def run_tests_with_progress(test_file, headless, specific_test=None):

    """Run tests and yield output for live updates."""



    timestamp_folder = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    run_folder = REPORTS_DIR / timestamp_folder

    run_folder.mkdir(parents=True, exist_ok=True)

    xml_report_path = run_folder / "results.xml"



    env = os.environ.copy()

    env["HEADLESS"] = "true" if headless else "false"



    cmd = [

        str(VENV_PYTHON),

        "-m",

        "pytest",

        test_file,

        "-v",

        f"--junitxml={xml_report_path}",

    ]

    if specific_test:

        cmd[3] = f"{test_file}::{specific_test}"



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



    while True:

        line = process.stdout.readline()

        if not line and process.poll() is not None:

            break

        if line:

            full_log += line

            if "::" in line and ("PASSED" in line or "FAILED" in line or "ERROR" in line):

                clean_line = line.strip()

                yield clean_line, full_log, run_folder, xml_report_path

            elif "collecting" in line:

                yield "Collecting tests...", full_log, run_folder, xml_report_path



    return process.poll(), full_log, run_folder, xml_report_path





# ============ UI LAYOUT ============

# Define tests once
TESTS = {
    "All Tests (Section 1)": None,
    "GSA-001: HTTPS Protocol": "TestGeneralSiteAccessibility::test_gsa_001_site_loads_over_https",
    "GSA-002: Cookie Banner Appears": "TestGeneralSiteAccessibility::test_gsa_002_cookie_banner_appears",
    "GSA-003: Accept Cookies": "TestGeneralSiteAccessibility::test_gsa_003_cookie_accept_dismisses_banner",
    "GSA-004: Reject Cookies": "TestGeneralSiteAccessibility::test_gsa_004_cookie_reject_allows_site_usage",
    "GSA-005: Hamburger Menu": "TestGeneralSiteAccessibility::test_gsa_005_hamburger_menu_works",
    "GSA-006: Navigation Links": "TestGeneralSiteAccessibility::test_gsa_006_global_navigation_links",
    "GSA-007: Footer Social Icons": "TestGeneralSiteAccessibility::test_gsa_007_footer_social_icons",
    "GSA-008: Footer Email Link": "TestGeneralSiteAccessibility::test_gsa_008_footer_email_link",
    "GSA-009: Back to Top": "TestGeneralSiteAccessibility::test_gsa_009_back_to_top_works",
    "GSA-010: Smart Cities Link": "TestGeneralSiteAccessibility::test_gsa_010_smart_cities_link",
    "GSA-011: Saudi Arabia Link": "TestGeneralSiteAccessibility::test_gsa_011_saudi_arabia_link",
    "GSA-012: Malaysia Link": "TestGeneralSiteAccessibility::test_gsa_012_malaysia_link",
}

# Sidebar (light utility)
with st.sidebar:
    st.title("CitiesABC QA")
    st.caption("Smoke Suite - Section 1")
    st.markdown("---")
    st.subheader("Execution")
    browser_option = st.radio(
        "Mode",
        options=["Headless (Hidden)", "Visible Browser (Watch)"],
        index=0,
        help="Headless is faster. Visible lets you watch the browser.",
    )
    headless = browser_option == "Headless (Hidden)"
    st.markdown("---")
    st.subheader("Test Case")
    selected_option = st.selectbox("Select Test", list(TESTS.keys()))

specific_test_id = TESTS[selected_option]

# Main header
st.markdown("### CitiesABC Quality Center")
st.markdown("Section 1 - General Site Accessibility Tests")
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Status row
col_a, col_b, col_c = st.columns([2.5, 1.2, 1.2])
with col_a:
    st.markdown(
        f"""
        <div class="panel tight">
            <div style="font-size:0.9rem; color:#6b7280;">Current Selection</div>
            <div style="font-weight:600; margin-top:4px;">{selected_option}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col_b:
    st.markdown(
        f"""
        <div class="panel tight" style="display:flex; align-items:center; justify-content:space-between;">
            <div style="color:#6b7280; font-size:0.9rem;">Execution</div>
            <div class="pill">{'Headless' if headless else 'Visible Browser'}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col_c:
    st.markdown(
        """
        <div class="panel tight" style="display:flex; align-items:center; justify-content:space-between;">
            <div style="color:#6b7280; font-size:0.9rem;">Status</div>
            <div class="pill success"><span style="width:8px; height:8px; background:#16a34a; border-radius:50%; display:inline-block;"></span> Ready</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# Controls row (read-only from sidebar selections)
ctrl_a, ctrl_b = st.columns([3, 1])
with ctrl_a:
    st.subheader("Selections")
    st.markdown(
        f"""
        <div class="panel" style="display:flex; flex-direction:column; gap:10px;">
            <div>
                <div style="color:#6b7280; font-size:0.9rem;">Test Case</div>
                <div style="font-weight:600; margin-top:4px;">{selected_option}</div>
            </div>
            <div>
                <div style="color:#6b7280; font-size:0.9rem;">Execution Mode</div>
                <div class="pill" style="margin-top:4px;">{'Headless (Hidden)' if headless else 'Visible Browser (Watch)'}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with ctrl_b:
    st.write("")
    st.write("")
    run_clicked = st.button("Run Tests", type="primary", use_container_width=True)

# Live output
st.markdown("<br>", unsafe_allow_html=True)
st.subheader("Live Output")
progress_bar = st.progress(0)
status_text = st.empty()
log_area = st.empty()

# Run Button & Progress (logic unchanged)
if run_clicked:
    status_text.text("Initializing test environment...")

    test_file = "tests/test_section_01_general.py"
    final_output = ""
    folder_path = None
    xml_path = None

    test_count = 1 if specific_test_id else 12
    completed_tests = 0

    try:
        iterator = run_tests_with_progress(test_file, headless, specific_test_id)

        for line_status, full_log, folder, xml in iterator:
            folder_path = folder
            xml_path = xml
            final_output = full_log

            status_text.code(f"> {line_status}")
            log_area.code(full_log[-2000:], language="text")

            if "PASSED" in line_status or "FAILED" in line_status or "ERROR" in line_status:
                completed_tests += 1
                progress = min(completed_tests / test_count, 1.0)
                progress_bar.progress(progress)

    except Exception as e:
        st.error(f"Execution failed: {e}")

    st.markdown("---")

    if folder_path and xml_path:
        status_text.text("Generating PDF Report...")
        try:
            pdf_file = generate_pdf_report(folder_path, xml_path, final_output)
            st.success(f"Execution Completed! Report saved to: {folder_path.name}")

            with open(pdf_file, "rb") as f:
                st.download_button(
                    label="Download PDF Report",
                    data=f,
                    file_name=pdf_file.name,
                    mime="application/pdf",
                    type="primary",
                )
        except Exception as e:
            st.error(f"Failed to generate report: {e}")
