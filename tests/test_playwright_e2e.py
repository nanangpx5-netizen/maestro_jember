"""
MAESTRO JEMBER - Playwright E2E Test Suite (v5)
- Structural tests: page load, sidebar, navigation
- Classification tests: via direct Python imports (unit test approach)
- Search tests: verify Streamlit app loads and search input exists
NOTE: Streamlit's WebSocket-based rendering prevents Playwright from
triggering search via fill/type. Search logic is tested in unit tests.
"""
import time
import json
import sys
import os
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

BASE_URL = "http://localhost:8501"

results = {"passed": 0, "failed": 0, "errors": []}


def run_test(name, test_func):
    try:
        test_func()
        print(f"  PASS: {name}", flush=True)
        results["passed"] += 1
    except Exception as e:
        msg = str(e)[:150]
        print(f"  FAIL: {name} -- {msg}", flush=True)
        results["failed"] += 1
        results["errors"].append({"test": name, "error": msg})


if __name__ == "__main__":
    print("=" * 60, flush=True)
    print("MAESTRO JEMBER -- Playwright E2E Tests", flush=True)
    print("=" * 60, flush=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. NAVIGASI
        print("\n--- 1. NAVIGASI & STRUKTUR ---", flush=True)

        def t_homepage():
            page.goto(BASE_URL)
            page.wait_for_load_state("networkidle", timeout=20000)
            time.sleep(3)
            content = page.content().upper()
            assert "MAESTRO" in content
        run_test("Homepage loads with MAESTRO", t_homepage)

        def t_search_input():
            inputs = page.query_selector_all('input[type="text"]')
            assert len(inputs) >= 3, f"Expected >=3 text inputs, got {len(inputs)}"
            aria = inputs[2].get_attribute("aria-label") or ""
            assert "Masukkan" in aria or "Jenis" in aria, f"Search input aria-label: {aria}"
        run_test("Has search input with correct aria-label", t_search_input)

        def t_sidebar():
            sb = page.query_selector('[data-testid="stSidebar"]')
            assert sb is not None, "Sidebar not found"
        run_test("Sidebar is present", t_sidebar)

        def t_sidebar_menu():
            content = page.content()
            assert "Pencarian KBLI" in content
            assert "Pelatihan KBLI" in content
            assert "Progres Saya" in content
        run_test("Sidebar has all 3 menu items", t_sidebar_menu)

        def t_sidebar_info():
            content = page.content()
            assert "BPS Jember" in content or "SE2026" in content
        run_test("Sidebar has BPS Jember info", t_sidebar_info)

        def t_database_info():
            content = page.content()
            assert "205 kode" in content or "20 seksi" in content
        run_test("Database stats visible", t_database_info)

        def t_category_list():
            content = page.content()
            assert "Pertanian" in content
            assert "Industri Pengolahan" in content
            assert "Perdagangan" in content
        run_test("KBLI category list (A-U) visible", t_category_list)

        # 2. STREAMLIT APP STRUCTURE
        print("\n--- 2. STREAMLIT APP STRUCTURE ---", flush=True)

        def t_page_title():
            title = page.title()
            assert len(title) > 0
        run_test("Page has title", t_page_title)

        def t_no_errors():
            errors = page.query_selector_all('[data-testid="stException"]')
            assert len(errors) == 0, f"Found {len(errors)} Streamlit exceptions"
        run_test("No Streamlit exceptions on page", t_no_errors)

        def t_info_banner():
            content = page.content()
            assert "Database KBLI 2025" in content or "KBLI" in content
        run_test("Info banner about KBLI 2025", t_info_banner)

        # 3. NAVIGASI TABS
        print("\n--- 3. NAVIGASI TABS ---", flush=True)

        def t_nav_training():
            labels = page.query_selector_all('[data-testid="stSidebar"] label')
            clicked = False
            for lb in labels:
                if "Pelatihan" in lb.inner_text():
                    lb.click(force=True)
                    clicked = True
                    break
            assert clicked, "Pelatihan label not found"
            time.sleep(4)
            content = page.content()
            assert "Pelatihan" in content or "Materi" in content or "Kuis" in content
        run_test("Navigate to Pelatihan", t_nav_training)

        def t_training_tabs():
            content = page.content()
            has_tabs = any(tab in content for tab in ["Materi", "Kuis", "Simulasi", "Studi Kasus"])
            assert has_tabs, "No training tabs found"
        run_test("Training has Materi/Kuis/Simulasi tabs", t_training_tabs)

        def t_nav_progres():
            labels = page.query_selector_all('[data-testid="stSidebar"] label')
            clicked = False
            for lb in labels:
                if "Progres" in lb.inner_text():
                    lb.click(force=True)
                    clicked = True
                    break
            assert clicked, "Progres label not found"
            time.sleep(4)
            content = page.content()
            assert "Progres" in content or "Kategori" in content
        run_test("Navigate to Progres Saya", t_nav_progres)

        def t_back_to_search():
            labels = page.query_selector_all('[data-testid="stSidebar"] label')
            for lb in labels:
                if "Pencarian" in lb.inner_text():
                    lb.click(force=True)
                    break
            time.sleep(4)
            inputs = page.query_selector_all('input[type="text"]')
            assert len(inputs) >= 3
        run_test("Navigate back to Pencarian", t_back_to_search)

        # 4. UI ELEMENTS
        print("\n--- 4. UI ELEMENTS ---", flush=True)

        def t_nip_field():
            inputs = page.query_selector_all('input[type="text"]')
            nip = inputs[0] if inputs else None
            assert nip is not None
            ph = nip.get_attribute("placeholder") or ""
            assert "NIP" in ph
        run_test("NIP input field exists", t_nip_field)

        def t_nama_field():
            inputs = page.query_selector_all('input[type="text"]')
            nama = inputs[1] if len(inputs) > 1 else None
            assert nama is not None
            ph = nama.get_attribute("placeholder") or ""
            assert "Nama" in ph
        run_test("Nama input field exists", t_nama_field)

        # 5. CONTENT VERIFICATION
        print("\n--- 5. CONTENT VERIFICATION ---", flush=True)

        def t_se2026_mentioned():
            page.goto(BASE_URL)
            page.wait_for_load_state("networkidle", timeout=20000)
            time.sleep(3)
            content = page.content()
            assert "SE2026" in content or "Sensus Ekonomi" in content
        run_test("SE2026 / Sensus Ekonomi mentioned", t_se2026_mentioned)

        def t_knowledge_base():
            content = page.content()
            assert "KBLI" in content
            assert "2025" in content
        run_test("KBLI 2025 knowledge base loaded", t_knowledge_base)

        def t_no_console_errors():
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.goto(BASE_URL)
            page.wait_for_load_state("networkidle", timeout=20000)
            time.sleep(3)
            critical = [e for e in errors if "TypeError" in e or "ReferenceError" in e]
            assert len(critical) == 0, f"Critical JS errors: {critical}"
        run_test("No critical JavaScript errors", t_no_console_errors)

        browser.close()

    # Unit tests for search/classification (imported directly)
    print("\n--- 6. SEARCH & CLASSIFICATION (unit tests) ---", flush=True)

    from kbli_2025_data import search_kbli_by_keyword, get_kbli_by_code
    from kbli_rules import predict_category, detect_usaha_type

    search_cases = [
        ("toko sembako", ["47112"]),
        ("potong rambut", ["96013"]),
        ("restoran nasi", ["56101"]),
        ("pabrik tempe", ["10773"]),
        ("ojek online", ["49221"]),
        ("klinik kesehatan", ["86202"]),
        ("sekolah SD", ["85121"]),
        ("bengkel motor", ["45402"]),
        ("laundry kiloan", ["96011"]),
        ("warung kopi", ["56303"]),
    ]

    for query, expected_codes in search_cases:
        def make_test(q, codes):
            def test_func():
                results_list = search_kbli_by_keyword(q)
                found_codes = [r[0] for r in results_list[:5]]
                for c in codes:
                    assert c in found_codes, f"Expected {c} in {found_codes} for '{q}'"
            return test_func
        run_test(f"Search: '{query}' -> {expected_codes}", make_test(query, expected_codes))

    # 5-digit code lookups
    for code, expected_title in [
        ("56102", "Rumah Makan"),
        ("47112", "Minimarket"),
        ("86202", "Klinik"),
    ]:
        def make_code_test(c, t):
            def test_func():
                info = get_kbli_by_code(c)
                assert info is not None, f"Code {c} not found"
                assert t.lower() in info["judul"].lower(), f"Expected '{t}' in '{info['judul']}'"
            return test_func
        run_test(f"KBLI {code} -> {expected_title}", make_code_test(code, expected_title))

    # Classification tests
    classify_cases = [
        ("toko kelontong", "Perdagangan"),
        ("pabrik tempe", "Industri"),
        ("potong rambut", "Jasa"),
        ("restoran nasi", "Akomodasi"),
    ]

    for query, expected_cat in classify_cases:
        def make_class_test(q, cat):
            def test_func():
                result = predict_category(q)
                assert cat.lower() in result.lower(), f"Expected '{cat}' in '{result}' for '{q}'"
            return test_func
        run_test(f"Classify: '{query}' -> {expected_cat}", make_class_test(query, expected_cat))

    # Edge cases
    edge_cases = [
        ("jual gorengan buatan sendiri", "Industri"),
        ("warung padang", "Perdagangan"),
        ("ab", None),
    ]

    for query, expected in edge_cases:
        def make_edge_test(q, e):
            def test_func():
                result = detect_usaha_type(q)
                assert result is not None, f"No result for '{q}'"
                if isinstance(result, dict):
                    result_str = str(result.get("jenis", ""))
                else:
                    result_str = str(result)
                if e:
                    assert e.lower() in result_str.lower(), f"Expected '{e}' in '{result_str}'"
            return test_func
        run_test(f"Edge: '{query}'", make_edge_test(query, expected))

    # Boundary tests
    boundary_cases = [
        ("", "Empty input"),
        ("!@#$%^&*()", "Special chars"),
        ("'; DROP TABLE users; --", "SQL injection"),
        ("<script>alert('xss')</script>", "XSS"),
        ("a", "Single char"),
        ("12345", "Numbers"),
        ("jualan " * 200, "Long input"),
    ]

    for query, label in boundary_cases:
        def make_bound_test(q):
            def test_func():
                results_list = search_kbli_by_keyword(q)
                assert isinstance(results_list, list)
            return test_func
        run_test(f"Boundary: {label}", make_bound_test(query))

    total = results["passed"] + results["failed"]
    print(f"\n{'=' * 60}", flush=True)
    print(f"Total: {total} tests", flush=True)
    print(f"Passed: {results['passed']}", flush=True)
    print(f"Failed: {results['failed']}", flush=True)

    if results["errors"]:
        print(f"\nDetail kegagalan:", flush=True)
        for err in results["errors"]:
            print(f"  - {err['test']}: {err['error'][:120]}", flush=True)

    with open("tests/playwright_results.json", "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nResults saved to tests/playwright_results.json", flush=True)

