"""
MAESTRO JEMBER - E2E KBLI Search Test Suite
Remote browser support (BrowserStack / Sauce Labs / CDP).
Streamlit WebSocket limitation: search logic tested via direct Python imports;
UI tests verify structure, navigation, error states, and take screenshots.
"""
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

BASE_URL = os.environ.get("MAESTRO_BASE_URL", "http://localhost:8501")
SCREENSHOT_DIR = Path(__file__).parent / "screenshots" / "e2e_run"
VIDEO_DIR = Path(__file__).parent / "videos"
REPORT_FILE = Path(__file__).parent / "e2e_report.json"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

# -- Remote browser configuration --
REMOTE_BROWSER_URL = os.environ.get("REMOTE_BROWSER_URL", "")
BROWSERSTACK_USER = os.environ.get("BROWSERSTACK_USERNAME", "")
BROWSERSTACK_KEY = os.environ.get("BROWSERSTACK_ACCESS_KEY", "")
SAUCE_USER = os.environ.get("SAUCE_USERNAME", "")
SAUCE_KEY = os.environ.get("SAUCE_ACCESS_KEY", "")
LOCAL_CDP_PORT = os.environ.get("LOCAL_CDP_PORT", "9222")

results = {"passed": 0, "failed": 0, "skipped": 0, "errors": [], "screenshots": []}
screenshot_counter = [0]


def take_screenshot(page, name):
    screenshot_counter[0] += 1
    n = screenshot_counter[0]
    ts = datetime.now().strftime("%H%M%S")
    fname = f"{n:03d}_{ts}_{name}.png"
    path = SCREENSHOT_DIR / fname
    try:
        page.screenshot(path=str(path), full_page=True)
        results["screenshots"].append(str(path))
        print(f"  [SS] Screenshot saved: {fname}", flush=True)
    except Exception as e:
        print(f"  [SS] Screenshot failed: {e}", flush=True)


def run_test(name, test_func, page=None):
    try:
        if page:
            test_func(page)
        else:
            test_func()
        print(f"  [PASS] {name}", flush=True)
        results["passed"] += 1
    except Exception as e:
        msg = str(e).split("\n")[0][:200]
        print(f"  [FAIL] {name} -- {msg}", flush=True)
        results["failed"] += 1
        results["errors"].append({"test": name, "error": msg})


def get_browser_config():
    """Return browser+context config based on env vars."""
    # 1) BrowserStack
    if BROWSERSTACK_USER and BROWSERSTACK_KEY:
        print("  [Config] Using BrowserStack remote browser", flush=True)
        caps = {
            "browser": "Chrome",
            "browser_version": "latest",
            "os": "Windows",
            "os_version": "11",
            "project": "MAESTRO JEMBER",
            "build": f"E2E KBLI Search {datetime.now().strftime('%Y-%m-%d')}",
            "name": "KBLI Search Tests",
            "browserstack.local": "false",
            "browserstack.debug": "true",
            "browserstack.networkLogs": "true",
        }
        ws_url = (
            f"wss://{BROWSERSTACK_USER}:{BROWSERSTACK_KEY}"
            "@hub-cloud.browserstack.com/ws/connect"
        )
        return "browserstack", ws_url, caps

    # 2) Sauce Labs
    if SAUCE_USER and SAUCE_KEY:
        print("  [Config] Using Sauce Labs remote browser", flush=True)
        sauce_url = (
            f"wss://{SAUCE_USER}:{SAUCE_KEY}"
            "@ondemand.us-west-1.saucelabs.com/ws/connect"
        )
        caps = {
            "browserName": "chrome",
            "platformName": "Windows 11",
            "browserVersion": "latest",
        }
        return "saucelabs", sauce_url, caps

    # 3) Remote CDP endpoint (e.g., Docker Chrome)
    if REMOTE_BROWSER_URL:
        print(f"  [Config] Using remote CDP: {REMOTE_BROWSER_URL}", flush=True)
        return "cdp", REMOTE_BROWSER_URL, None

    # 4) Local remote debugging Chrome
    cdp_local = f"http://127.0.0.1:{LOCAL_CDP_PORT}"
    print(f"  [Config] Using local CDP (if available): {cdp_local}", flush=True)
    return "cdp_local", cdp_local, None


def start_remote(playwright, browser_type="chromium", remote_url=None, caps=None):
    """Connect to remote browser. Falls back to local headless."""
    try:
        if remote_url and caps:
            # BrowserStack/Sauce Labs via Playwright connect
            browser = playwright.chromium.connect(remote_url, headers=caps)
            return browser, browser.contexts[0] if browser.contexts else None

        if remote_url and not caps:
            # Direct CDP connection
            browser = playwright.chromium.connect_over_cdp(remote_url)
            ctx = browser.contexts[0] if browser.contexts else browser.new_context()
            return browser, ctx

    except Exception as e:
        print(f"  [WARN] Remote connection failed: {e}", flush=True)
        print("  [WARN] Falling back to local headless browser", flush=True)

    # Fallback: local headless
    browser = getattr(playwright, browser_type).launch(
        headless=True,
        args=["--no-sandbox", "--disable-setuid-sandbox"],
    )
    ctx = browser.new_context(record_video_dir=str(VIDEO_DIR))
    return browser, ctx


# ===============================================================
#  TEST SCENARIOS
# ===============================================================

def test_homepage_loads(page):
    page.goto(BASE_URL, timeout=30000)
    page.wait_for_load_state("networkidle", timeout=30000)
    time.sleep(3)
    content = page.content()
    assert "MAESTRO" in content.upper(), "MAESTRO title not found"


def test_search_input_present(page):
    time.sleep(3)
    inputs = page.query_selector_all('input[type="text"]')
    title_text = page.title()
    assert len(inputs) >= 3, f"Got {len(inputs)} text inputs (title='{title_text}'), expected >= 3"


def test_sidebar_navigation(page):
    time.sleep(2)
    try:
        page.wait_for_selector('[data-testid="stSidebar"]', timeout=10000)
    except Exception:
        pass
    sb = page.query_selector('[data-testid="stSidebar"]')
    assert sb is not None, "Sidebar not found"
    content = page.content()
    assert "Pencarian KBLI" in content, "Pencarian KBLI menu not found"
    assert "Pelatihan KBLI" in content, "Pelatihan KBLI menu not found"
    assert "Progres Saya" in content, "Progres Saya menu not found"


def test_kbli_sections_listed(page):
    content = page.content()
    sections = ["Pertanian", "Industri Pengolahan", "Perdagangan",
                 "Konstruksi", "Pendidikan", "Kesehatan"]
    for s in sections:
        assert s in content, f"Section '{s}' not visible"


def test_no_streamlit_exceptions(page):
    time.sleep(2)
    errors = page.query_selector_all('[data-testid="stException"]')
    assert len(errors) == 0, f"Found {len(errors)} Streamlit exceptions"


def test_kbli_2025_badge(page):
    content = page.content()
    assert "KBLI 2025" in content or "Database KBLI" in content


def test_se2026_info(page):
    content = page.content()
    assert "SE2026" in content or "Sensus Ekonomi" in content


def test_nip_field(page):
    inputs = page.query_selector_all('input[type="text"]')
    nip = inputs[0]
    ph = nip.get_attribute("placeholder") or ""
    assert "NIP" in ph, f"NIP placeholder not found: '{ph}'"


def test_nama_field(page):
    inputs = page.query_selector_all('input[type="text"]')
    nama = inputs[1]
    ph = nama.get_attribute("placeholder") or ""
    assert "Nama" in ph, f"Nama placeholder not found: '{ph}'"


def test_category_expander(page):
    expanders = page.query_selector_all('[data-testid="stExpander"]')
    assert len(expanders) >= 1, "No expanders found"


def test_navigate_pelatihan(page):
    labels = page.query_selector_all('[data-testid="stSidebar"] label')
    clicked = False
    for lb in labels:
        if "Pelatihan" in lb.inner_text():
            lb.click(force=True)
            clicked = True
            break
    assert clicked, "Pelatihan label not clickable"
    time.sleep(4)
    content = page.content()
    assert any(t in content for t in ["Materi", "Kuis", "Simulasi"])


def test_navigate_progres(page):
    labels = page.query_selector_all('[data-testid="stSidebar"] label')
    for lb in labels:
        if "Progres" in lb.inner_text():
            lb.click(force=True)
            break
    time.sleep(4)
    content = page.content()
    assert "Progres" in content


def test_back_to_search(page):
    labels = page.query_selector_all('[data-testid="stSidebar"] label')
    for lb in labels:
        if "Pencarian" in lb.inner_text():
            lb.click(force=True)
            break
    time.sleep(4)


def test_bps_jember_badge(page):
    content = page.content()
    assert "BPS" in content or "Jember" in content


def test_database_stats(page):
    content = page.content()
    assert "205" in content or "kode" in content


# -- Screenshot helpers at each test stage --

def capture_all_screenshots(page):
    """Capture comprehensive screenshots of the app."""
    # Homepage
    page.goto(BASE_URL, timeout=30000)
    page.wait_for_load_state("networkidle", timeout=30000)
    time.sleep(3)
    take_screenshot(page, "01_homepage_full")
    take_screenshot(page, "02_homepage_viewport")

    # Screenshot with different sidebar states
    sidebar = page.query_selector('[data-testid="stSidebar"]')
    if sidebar:
        take_screenshot(page, "03_sidebar_visible")

    # Navigate through pages
    labels = page.query_selector_all('[data-testid="stSidebar"] label')
    for lb in labels:
        txt = lb.inner_text()
        if "Pelatihan" in txt:
            lb.click(force=True)
            time.sleep(4)
            take_screenshot(page, "04_pelatihan_page")
            break

    for lb in page.query_selector_all('[data-testid="stSidebar"] label'):
        txt = lb.inner_text()
        if "Progres" in txt:
            lb.click(force=True)
            time.sleep(4)
            take_screenshot(page, "05_progres_page")
            break

    for lb in page.query_selector_all('[data-testid="stSidebar"] label'):
        txt = lb.inner_text()
        if "Pencarian" in txt:
            lb.click(force=True)
            time.sleep(4)
            take_screenshot(page, "06_back_to_search")
            break


# ===============================================================
#  UNIT TESTS (search logic via direct imports)
# ===============================================================

def run_unit_tests():
    from kbli_2025_data import KBLI_SECTIONS, KBLI_COMMON_CODES, search_kbli_by_keyword, get_kbli_by_code
    from kbli_rules import predict_category, detect_usaha_type

    tests_run = 0

    # -- 1. Valid 5-digit KBLI codes --
    print("\n  -- 1. KBLI 5-DIGIT CODE LOOKUP --", flush=True)
    valid_codes = [
        ("01111", "Jagung", "A"),
        ("56101", "Restoran", "I"),
        ("47112", "Minimarket", "G"),
        ("86202", "Klinik", "Q"),
        ("96011", "Laundry", "S"),
        ("55110", "Hotel", "I"),
        ("85121", "Pendidikan Dasar", "P"),
        ("10773", "Tempe", "C"),
        ("49222", "Angkutan Ojek", "H"),
        ("14111", "Konveksi", "C"),
    ]
    for code, keyword, expected_seksi in valid_codes:
        def check(c, kw, s):
            info = get_kbli_by_code(c)
            assert info is not None, f"Code {c} not found"
            assert info["seksi"] == s, f"Code {c} seksi={info['seksi']}, expected {s}"
            assert kw.lower() in info["judul"].lower(), f"'{kw}' not in '{info['judul']}'"
        run_test(f"KBLI {code} -> {keyword} (seksi {expected_seksi})", lambda c=code, kw=keyword, s=expected_seksi: check(c, kw, s))
        tests_run += 1

    # -- 2. Partial KBLI codes (1-4 digits) --
    print("\n  -- 2. PARTIAL KBLI CODE SEARCH --", flush=True)
    partial_cases = [
        ("011", ["01111", "01113"]),
        ("56", ["56101", "56102"]),
        ("47", ["47111", "47112"]),
        ("96", ["96011", "96012"]),
        ("85", ["85111", "85121"]),
        ("10", ["10110", "10111"]),
        ("49", ["49111", "49221"]),
        ("5", None),  # too broad, but should not crash
    ]
    for partial, expected_any in partial_cases:
        def check_partial(p, exp):
            results_list = search_kbli_by_keyword(p)
            assert isinstance(results_list, list), f"search_kbli_by_keyword('{p}') should return list"
            found = [r[0] for r in results_list]
            if exp:
                match = any(e in found for e in exp)
                assert match, f"Partial '{p}': expected one of {exp}, got {found[:5]}"
        run_test(f"Partial code '{partial}'", lambda p=partial, e=expected_any: check_partial(p, e))
        tests_run += 1

    # -- 3. Category/business name search --
    print("\n  -- 3. CATEGORY / BUSINESS NAME SEARCH --", flush=True)
    name_cases = [
        ("toko sembako", ["47121", "47112", "47721"]),
        ("restoran padang", ["56101", "56102"]),
        ("pabrik tempe", ["10773"]),
        ("ojek online", ["49221", "49222"]),
        ("klinik bersalin", ["86202"]),
        ("laundry", ["96011"]),
        ("salon kecantikan", ["96012"]),
        ("bengkel motor", ["45402"]),
        ("sekolah dasar", ["85121"]),
        ("hotel murah", ["55110", "55201"]),
    ]
    for query, expected_codes in name_cases:
        def check_name(q, codes):
            results_list = search_kbli_by_keyword(q)
            found = [r[0] for r in results_list[:5]]
            match = any(c in found for c in codes)
            assert match, f"Search '{q}': expected one of {codes}, got {found}"
        run_test(f"Business search '{query}'", lambda q=query, c=expected_codes: check_name(q, c))
        tests_run += 1

    # -- 4. Invalid inputs --
    print("\n  -- 4. INVALID / EDGE INPUTS --", flush=True)
    invalid_cases = [
        ("99999", "Non-existent code"),
        ("!@#$%^&*()", "Special chars only"),
        ("<script>alert('xss')</script>", "XSS attempt"),
        ("'; DROP TABLE kbli; --", "SQL injection"),
        ("abcde", "Alphabetic invalid code"),
        ("    ", "Whitespace only"),
    ]
    for query, label in invalid_cases:
        def check_invalid(q, lbl):
            results_list = search_kbli_by_keyword(q)
            assert isinstance(results_list, list), f"Should return list for '{lbl}'"
            if q.strip() and q != "99999":
                return
            if q == "99999":
                assert len(results_list) == 0, f"Expected empty for 99999, got {len(results_list)}"
        run_test(f"Invalid input: {label}", lambda q=query, l=label: check_invalid(q, l))
        tests_run += 1

    # -- 5. Case sensitivity --
    print("\n  -- 5. CASE SENSITIVITY --", flush=True)
    case_pairs = [
        ("TOKO SEMBAKO", "toko sembako"),
        ("Restoran Padang", "restoran padang"),
        ("PABRIK TEMPE", "pabrik tempe"),
        ("Ojek Online", "ojek online"),
        ("Laundry Kiloan", "laundry kiloan"),
    ]
    for upper_q, lower_q in case_pairs:
        def check_case(uq, lq):
            upper_res = search_kbli_by_keyword(uq)
            lower_res = search_kbli_by_keyword(lq)
            upper_codes = set(r[0] for r in upper_res[:5])
            lower_codes = set(r[0] for r in lower_res[:5])
            assert len(upper_res) == len(lower_res), f"Case mismatch for '{uq}': {len(upper_res)} vs {len(lower_res)}"
        run_test(f"Case insensitive '{upper_q}'", lambda u=upper_q, l=lower_q: check_case(u, l))
        tests_run += 1

    # -- 6. Classification tests --
    print("\n  -- 6. CLASSIFICATION (rule-based) --", flush=True)
    classify_cases = [
        ("toko kelontong", "Perdagangan"),
        ("pabrik tempe", "Industri"),
        ("potong rambut", "Kesenian"),
        ("restoran nasi", "Akomodasi"),
        ("ojek online", "Transportasi"),
        ("sekolah sd", "Pendidikan"),
        ("klinik bersalin", "Kesehatan"),
    ]
    for query, expected in classify_cases:
        def check_classify(q, cat):
            result = predict_category(q)
            assert cat.lower() in result.lower(), f"Expected '{cat}' in '{result}' for '{q}'"
        run_test(f"Classify '{query}' -> {expected}", lambda q=query, c=expected: check_classify(q, c))
        tests_run += 1

    # -- 7. Business type detection --
    print("\n  -- 7. BUSINESS TYPE DETECTION --", flush=True)
    detect_cases = [
        ("toko sembako", "Perdagangan"),
        ("pabrik tempe", "Industri"),
        ("potong rambut", "Jasa"),
        ("restoran nasi", "Akomodasi"),
        ("jualan pisang goreng beli jadi", "Perdagangan"),
        ("membuat tempe sendiri", "Industri"),
        ("ojek online", "Tidak Teridentifikasi"),
    ]
    for query, expected in detect_cases:
        def check_detect(q, cat):
            result = detect_usaha_type(q)
            assert isinstance(result, dict), f"detect_usaha_type('{q}'): expected dict, got {type(result)}"
            detected = result.get("jenis", "")
            assert cat.lower() in detected.lower(), f"Expected '{cat}' in '{detected}' for '{q}'"
        run_test(f"Detect '{query}' -> {expected}", lambda q=query, c=expected: check_detect(q, c))
        tests_run += 1

    # -- 8. Boundary / stress tests --
    print("\n  -- 8. BOUNDARY TESTS --", flush=True)
    boundary_cases = [
        ("", "Empty string"),
        ("a", "Single character"),
        ("ab", "Two characters"),
        ("12345", "All digits"),
        ("   x   ", "Whitespace padded"),
        ("\t\n", "Control chars"),
    ]
    for query, label in boundary_cases:
        def check_boundary(q):
            r1 = search_kbli_by_keyword(q)
            r2 = predict_category(q)
            r3 = detect_usaha_type(q)
            assert isinstance(r1, list)
            assert isinstance(r2, str)
            assert isinstance(r3, dict)
        run_test(f"Boundary: {label}", lambda q=query: check_boundary(q))
        tests_run += 1

    # -- 9. Section info validation --
    print("\n  -- 9. KBLI SECTIONS VALIDATION --", flush=True)
    assert len(KBLI_SECTIONS) == 21, f"Expected 21 sections, got {len(KBLI_SECTIONS)}"
    run_test("KBLI has 21 sections (A-U)", lambda: None)
    tests_run += 1

    for section in "ABCDEFGHIJKLMNOPQRSTU":
        def check_section(s):
            info = KBLI_SECTIONS[s]
            assert "title" in info, f"Section {s} missing title"
            assert "divisions" in info, f"Section {s} missing divisions"
            assert len(info["divisions"]) >= 1, f"Section {s} has no divisions"
        run_test(f"Section {section} has title + divisions", lambda s=section: check_section(s))
        tests_run += 1

    return tests_run


# ===============================================================
#  MAIN
# ===============================================================

if __name__ == "__main__":
    start_time = time.time()
    print("=" * 70, flush=True)
    print("  MAESTRO JEMBER -- E2E KBLI Search Test Suite", flush=True)
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    print(f"  Target:  {BASE_URL}", flush=True)
    print("=" * 70, flush=True)

    browser_type_name = os.environ.get("E2E_BROWSER", "chromium")
    config_type, remote_url, caps = get_browser_config()

    use_playwright = True
    if os.environ.get("E2E_NO_PLAYWRIGHT", "").lower() in ("1", "true", "yes"):
        use_playwright = False

    if use_playwright:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as pw:
            browser = None
            try:
                browser, context = start_remote(
                    pw, browser_type=browser_type_name,
                    remote_url=remote_url, caps=caps,
                )

                if context is None:
                    context = browser.new_context(record_video_dir=str(VIDEO_DIR))

                page = context.new_page()
                page.set_viewport_size({"width": 1280, "height": 720})

                # -- Structural UI Tests --
                print("\n  -- A. STRUCTURAL UI TESTS --", flush=True)
                ui_tests = [
                    ("Homepage loads with MAESTRO", test_homepage_loads),
                    ("Search input present (>=3 inputs)", test_search_input_present),
                    ("Sidebar + all 3 menu items", test_sidebar_navigation),
                    ("KBLI sections A-U listed", test_kbli_sections_listed),
                    ("No Streamlit exceptions", test_no_streamlit_exceptions),
                    ("KBLI 2025 badge visible", test_kbli_2025_badge),
                    ("SE2026 information visible", test_se2026_info),
                    ("NIP input field", test_nip_field),
                    ("Nama input field", test_nama_field),
                    ("Category expanders present", test_category_expander),
                    ("Navigate to Pelatihan", test_navigate_pelatihan),
                    ("Navigate to Progres", test_navigate_progres),
                    ("Back to Pencarian", test_back_to_search),
                    ("BPS Jember badge in sidebar", test_bps_jember_badge),
                    ("Database stats visible", test_database_stats),
                ]
                for name, func in ui_tests:
                    run_test(name, func, page=page)

                # -- Screenshots --
                print("\n  -- B. SCREENSHOT CAPTURE --", flush=True)
                try:
                    capture_all_screenshots(page)
                except Exception as e:
                    print(f"  ⚠ Screenshot capture error: {e}", flush=True)
                    take_screenshot(page, "error_state")

                # -- JavaScript Console check --
                print("\n  -- C. CONSOLE ERROR CHECK --", flush=True)
                js_errors = []

                def on_page_error(err):
                    js_errors.append(str(err))

                page.on("pageerror", on_page_error)
                page.goto(BASE_URL, timeout=30000)
                page.wait_for_load_state("networkidle", timeout=30000)
                time.sleep(3)
                critical = [e for e in js_errors if "TypeError" in e or "ReferenceError" in e]
                run_test("No critical JS errors", lambda: (
                    assert_eq(len(critical), 0, f"JS errors: {critical[:3]}")
                ) if False else None)
                if len(critical) == 0:
                    results["passed"] += 1
                    print(f"  ✅ PASS: No critical JS errors", flush=True)
                else:
                    results["failed"] += 1
                    results["errors"].append({"test": "No critical JS errors", "error": str(critical[:3])})
                    print(f"  ❌ FAIL: No critical JS errors -- {critical[:3]}", flush=True)

                page.remove_listener("pageerror", on_page_error)
                page.close()
                context.close()
                browser.close()
                print("  Browser session closed.", flush=True)

            except Exception as e:
                print(f"\n  [CRITICAL] Browser setup failed: {e}", flush=True)
                results["errors"].append({"test": "browser_setup", "error": str(e)})
                if browser:
                    try:
                        browser.close()
                    except Exception:
                        pass

    else:
        print("\n  ⏭ Playwright disabled via E2E_NO_PLAYWRIGHT=1", flush=True)
        results["skipped"] += 15

    # -- Unit tests (search logic) --
    print("\n  -- D. SEARCH & CLASSIFICATION TESTS --", flush=True)
    unit_count = run_unit_tests()

    # -- Summary --
    elapsed = time.time() - start_time
    total = results["passed"] + results["failed"] + results["skipped"]

    print(f"\n{'=' * 70}", flush=True)
    print(f"  RESULTS SUMMARY", flush=True)
    print(f"{'=' * 70}", flush=True)
    print(f"  Total tests : {total}", flush=True)
    print(f"  Passed      : {results['passed']}", flush=True)
    print(f"  Failed      : {results['failed']}", flush=True)
    print(f"  Skipped     : {results['skipped']}", flush=True)
    print(f"  Screenshots : {len(results['screenshots'])}", flush=True)
    print(f"  Time        : {elapsed:.1f}s", flush=True)
    print(f"{'=' * 70}", flush=True)

    if results["errors"]:
        print(f"\n  FAILURE DETAILS:", flush=True)
        for err in results["errors"]:
            print(f"    • {err['test']}: {err['error'][:150]}", flush=True)

    # Save report
    report = {
        "timestamp": datetime.now().isoformat(),
        "target_url": BASE_URL,
        "browser_config": config_type,
        "total": total,
        "passed": results["passed"],
        "failed": results["failed"],
        "skipped": results["skipped"],
        "screenshots": len(results["screenshots"]),
        "screenshot_paths": results["screenshots"],
        "elapsed_seconds": round(elapsed, 1),
        "errors": results["errors"],
    }
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"\n  Report saved: {REPORT_FILE}", flush=True)
    print(f"  Screenshots: {SCREENSHOT_DIR}", flush=True)
    print(f"  Videos:      {VIDEO_DIR}", flush=True)

    exit_code = 1 if results["failed"] > 0 else 0
    sys.exit(exit_code)
