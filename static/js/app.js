(() => {
  const sectionsDataEl = document.getElementById("sections-data");
  const sectionsData = sectionsDataEl ? JSON.parse(sectionsDataEl.textContent) : {};
  const sectionSelect = document.getElementById("sectionSelect");
  const testSelect = document.getElementById("testSelect");
  const modeButtons = Array.from(document.querySelectorAll(".mode-btn"));
  const runBtn = document.getElementById("runBtn");
  const statusLine = document.getElementById("statusLine");
  const logOutput = document.getElementById("logOutput");
  const pdfLink = document.getElementById("pdfLink");
  const currentSelection = document.getElementById("currentSelection");
  const currentMode = document.getElementById("currentMode");
  const statTotal = document.getElementById("statTotal");
  const statPassed = document.getElementById("statPassed");
  const statFailed = document.getElementById("statFailed");
  const statErrors = document.getElementById("statErrors");

  let headless = true;

  function populateTests(section) {
    const options = sectionsData[section] || {};
    testSelect.innerHTML = "";
    Object.keys(options).forEach((key) => {
      const opt = document.createElement("option");
      opt.value = key;
      opt.textContent = key;
      const meta = options[key];
      const isManual = meta && meta.manual;
      if (isManual) {
        opt.classList.add("manual-opt");
        opt.dataset.manual = "true";
      }
      testSelect.appendChild(opt);
    });
    const selectedOpt = testSelect.selectedOptions[0];
    const manual = selectedOpt?.dataset.manual === "true";
    currentSelection.textContent = manual ? `${testSelect.value} (Manual)` : (testSelect.value || "None");
    if (manual) {
      statusLine.textContent = "Manual test: will be skipped to avoid automating the live AI widget.";
    }
  }

  // Initialize selections
  populateTests(sectionSelect.value);
  updateModeLabel();

  modeButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      modeButtons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      headless = btn.dataset.mode === "headless";
      updateModeLabel();
    });
  });

  sectionSelect.addEventListener("change", () => {
    populateTests(sectionSelect.value);
  });

  testSelect.addEventListener("change", () => {
    const selectedOpt = testSelect.selectedOptions[0];
    const manual = selectedOpt?.dataset.manual === "true";
    currentSelection.textContent = manual ? `${testSelect.value} (Manual)` : testSelect.value;
    if (manual) {
      statusLine.textContent = "Manual test: will be skipped to avoid automating the live AI widget.";
    }
  });

  runBtn.addEventListener("click", async () => {
    runBtn.disabled = true;
    runBtn.textContent = "Running...";
    const selectedOpt = testSelect.selectedOptions[0];
    const manual = selectedOpt?.dataset.manual === "true";
    statusLine.textContent = manual
      ? "Manual test: will be marked skipped (live AI widget not automated)."
      : "Running tests...";
    pdfLink.classList.add("hidden");
    logOutput.textContent = "";

    const params = new URLSearchParams({
      section: sectionSelect.value,
      test_key: testSelect.value,
      headless: headless ? "true" : "false",
    });

    const source = new EventSource(`/run-tests-stream?${params.toString()}`);

    source.onmessage = (event) => {
      if (event.data) {
        logOutput.textContent += event.data + "\n";
        logOutput.scrollTop = logOutput.scrollHeight;
      }
    };

    source.addEventListener("done", (event) => {
      source.close();
      runBtn.disabled = false;
      runBtn.textContent = "Run Tests";

      if (!event.data) {
        statusLine.textContent = "Run completed (no data)";
        return;
      }
      let data;
      try {
        data = JSON.parse(event.data);
      } catch (err) {
        statusLine.textContent = `Error parsing result: ${err.message}`;
        return;
      }
      if (!data.ok) {
        statusLine.textContent = `Error: ${data.error || "Run failed"}`;
        return;
      }
      applySummary(data.summary || {});
      if (data.pdf_url) {
        pdfLink.href = data.pdf_url;
        pdfLink.classList.remove("hidden");
      }
      statusLine.textContent = `Completed ${testSelect.value}`;
    });

    source.onerror = (err) => {
      source.close();
      runBtn.disabled = false;
      runBtn.textContent = "Run Tests";
      statusLine.textContent = "Error streaming output";
    };
  });

  function updateModeLabel() {
    currentMode.textContent = headless ? "Headless" : "Visible Browser";
  }

  function applySummary(summary) {
    statTotal.textContent = summary.total ?? 0;
    statPassed.textContent = summary.passed ?? 0;
    statFailed.textContent = summary.failed ?? 0;
    statErrors.textContent = summary.errors ?? 0;
  }
})();
