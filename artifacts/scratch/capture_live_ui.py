import json
import os
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:5179"
REPO_ROOT = Path(r"C:\Users\admin\Downloads\Legacy_final")
SCREENSHOTS_DIR = REPO_ROOT / "docs" / "final_report" / "screenshots"
EVIDENCE_DIR = REPO_ROOT / "docs" / "final_report" / "evidence"
ZIP_PATH = REPO_ROOT / "artifacts" / "scratch" / "spring_petclinic_subset.zip"

SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

console_errors = []
page_errors = []
failed_responses = []
captured = []


def snap(page, filename: str, locator=None):
    path = SCREENSHOTS_DIR / filename
    if locator is not None:
        locator.scroll_into_view_if_needed()
        time.sleep(0.5)
    page.screenshot(path=str(path), full_page=False)
    captured.append(str(path))
    print(f"[SNAP] {filename}")


def snap_full(page, filename: str):
    path = SCREENSHOTS_DIR / filename
    page.screenshot(path=str(path), full_page=True)
    captured.append(str(path))
    print(f"[SNAP FULL] {filename}")


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            accept_downloads=True,
        )
        page = context.new_page()

        page.on("console", lambda msg: console_errors.append({
            "type": msg.type,
            "text": msg.text,
        }) if msg.type in ("error",) else None)

        page.on("pageerror", lambda exc: page_errors.append(str(exc)))

        page.on("response", lambda resp: failed_responses.append({
            "url": resp.url,
            "status": resp.status,
            "status_text": resp.status_text,
        }) if resp.status >= 400 else None)

        # 1. Dashboard (initial)
        page.goto(f"{BASE_URL}/dashboard", wait_until="networkidle")
        time.sleep(0.8)
        snap(page, "01_initial_dashboard.png")

        # 2. New Analysis (Local Project tab)
        page.get_by_role("link", name="New Analysis", exact=True).click()
        page.wait_for_url("**/analysis/new")
        time.sleep(0.6)
        snap(page, "02_new_analysis_local.png")

        # 3. GitHub intake tab
        page.get_by_role("button", name="GitHub", exact=True).click()
        time.sleep(0.4)
        snap(page, "03_new_analysis_github.png")

        # Switch back to Local Project & upload ZIP
        page.get_by_role("button", name="Local Project", exact=True).click()
        time.sleep(0.3)
        page.locator("#zipInput").set_input_files(str(ZIP_PATH))
        time.sleep(0.5)

        proj_input = page.get_by_placeholder("My Legacy Application")
        proj_input.fill("Spring PetClinic Modernization")
        time.sleep(0.3)
        snap(page, "04_zip_uploaded_ready.png")

        # 4. Start Analysis
        page.get_by_role("button", name="Start Analysis", exact=True).click()
        page.wait_for_url(lambda url: "/analysis/" in url and not url.rstrip("/").endswith("/new"), timeout=60000)
        request_id = page.url.rstrip("/").split("/")[-1]
        print(f"[INFO] Started workflow request_id={request_id}", flush=True)

        # Capture in-progress state briefly
        time.sleep(2.0)
        snap(page, "05_workflow_in_progress.png")

        # Wait for Approval #1 gate
        gate1_heading = page.get_by_text("ACTION REQUIRED — APPROVAL #1").first
        gate1_heading.wait_for(state="visible", timeout=180000)
        time.sleep(2.5)  # allow Mermaid diagrams to finish rendering

        # Top: AI status + Workflow progress
        page.evaluate("window.scrollTo(0, 0)")
        time.sleep(0.5)
        snap(page, "06_workflow_progress_ai_status.png")

        # Agent 1 panel
        a1_hdr = page.get_by_text("Agent 1: Legacy Project Scanner & Analyzer").first
        snap(page, "07_agent1_source_intake.png", a1_hdr)

        # Agent 1 Folder Tree tab
        tree_tab = page.get_by_role("button", name="Folder Tree")
        if tree_tab.count() > 0:
            tree_tab.first.click()
            time.sleep(0.4)
            snap(page, "08_agent1_folder_tree.png", a1_hdr)
            files_tab = page.get_by_role("button", name="Files", exact=True)
            if files_tab.count() > 0:
                files_tab.first.click()
                time.sleep(0.2)

        # Agent 2 panel
        a2_hdr = page.locator("h2", has_text="Agent 2:")
        snap(page, "09_agent2_code_analysis.png", a2_hdr.first)

        # Expand Security section in Agent 2 if present
        sec_btn = page.locator("button", has_text="Security")
        for i in range(sec_btn.count()):
            txt = sec_btn.nth(i).inner_text()
            if "Security" in txt and ("Finding" in txt or "Observation" in txt or "Scanning" in txt or "Vulnerability" in txt):
                sec_btn.nth(i).scroll_into_view_if_needed()
                sec_btn.nth(i).click()
                time.sleep(0.5)
                snap(page, "10_agent2_security_findings.png", sec_btn.nth(i))
                break

        # Check Dependency Graph modal button in Agent 2
        graph_btn = page.get_by_role("button", name="View Dependency Graph")
        if graph_btn.count() == 0:
            graph_btn = page.locator("button", has_text="Dependency Graph")
        if graph_btn.count() > 0:
            graph_btn.first.scroll_into_view_if_needed()
            graph_btn.first.click()
            time.sleep(1.2)
            snap(page, "11_agent2_dependency_graph_modal.png")
            close_btn = page.locator("button[aria-label='Close'], button:has-text('Close')").first
            if close_btn.count() > 0:
                close_btn.click()
                time.sleep(0.3)
            else:
                page.keyboard.press("Escape")
                time.sleep(0.3)

        # Agent 3 panel & Architecture diagram
        a3_hdr = page.get_by_text("Agent 3: Legacy System Current Architecture & Documentation").first
        snap(page, "12_agent3_architecture_diagram.png", a3_hdr)

        # Scroll down inside Agent 3 to show docs/metrics if visible
        a3_docs = page.get_by_text("Architectural Inventory")
        if a3_docs.count() > 0:
            snap(page, "13_agent3_inventory_and_docs.png", a3_docs.first)

        # Approval Gate 1
        snap(page, "14_approval_gate_1.png", gate1_heading)

        # 5. Test Gate 1 Rejection & Rework
        page.get_by_role("button", name="Reject & Revise").first.click()
        time.sleep(0.4)
        page.get_by_placeholder("Explain why you're rejecting this analysis").fill(
            "Diagram presentation is unclear, please clarify the architecture diagram."
        )
        time.sleep(0.3)
        snap(page, "15_gate1_rejection_form.png")
        page.get_by_role("button", name="Confirm Rejection").first.click()

        # Wait for rework banner ("AGENT_3 REVISED")
        revised_badge = page.get_by_text("AGENT_3 REVISED").first
        revised_badge.wait_for(state="visible", timeout=180000)
        time.sleep(1.5)
        snap(page, "16_gate1_rework_completed.png", revised_badge)

        # 6. Configure Target Stack & Approve Gate 1
        gate1_heading.scroll_into_view_if_needed()
        time.sleep(0.4)
        # Select Django 5.0 / Python 3.11 or FastAPI
        backend_select = page.locator("select").nth(1)
        # Let's check options and select FastAPI 0.104 / Python 3.11 if present, else Django
        options_text = backend_select.inner_text()
        if "FastAPI 0.104 / Python 3.11" in options_text:
            backend_select.select_option("FastAPI 0.104 / Python 3.11")
        elif "Django 5.0 / Python 3.11" in options_text:
            backend_select.select_option("Django 5.0 / Python 3.11")
        time.sleep(0.8)  # wait for debounced /validate-configuration/
        snap(page, "17_gate1_target_stack_validated.png", gate1_heading)

        page.get_by_role("button", name="Approve & Continue").first.click()

        # 7. Wait for Agent 4 + Gate 2
        gate2_heading = page.get_by_text("TARGET ARCHITECTURE & MODERNIZATION PLAN APPROVAL (GATE #2)").first
        gate2_heading.wait_for(state="visible", timeout=180000)
        time.sleep(1.5)

        a4_hdr = page.get_by_text("Agent 4: Modernization Planning & Target Architecture").first
        snap(page, "18_agent4_overview_and_stack.png", a4_hdr)

        # Agent 4 tabs
        page.get_by_role("button", name="Target Architecture").first.click()
        time.sleep(1.2)
        snap(page, "19_agent4_target_architecture.png", a4_hdr)

        page.get_by_role("button", name="Source → Target Mapping").first.click()
        time.sleep(0.5)
        snap(page, "20_agent4_component_mapping.png", a4_hdr)

        page.get_by_role("button", name="Migration Roadmap").first.click()
        time.sleep(0.5)
        snap(page, "21_agent4_migration_roadmap.png", a4_hdr)

        snap(page, "22_approval_gate_2.png", gate2_heading)

        # 8. Approve Gate 2 -> Agents 5 & 6
        page.get_by_role("button", name="Approve Plan & Proceed to Code Generation").first.click()

        # Wait for Workflow Complete banner (or Agent 6 panel)
        complete_banner = page.get_by_text("✓ Workflow Complete").first
        complete_banner.wait_for(state="visible", timeout=240000)
        time.sleep(1.5)

        # 9. Capture Agents 5 & 6 and Export
        a5_hdr = page.get_by_text("Agent 5: Code Generation & Modernization").first
        snap(page, "23_agent5_generated_code.png", a5_hdr)

        # Trigger ZIP download
        export_btn = page.get_by_role("button", name="Export Project (ZIP)").first
        if export_btn.count() > 0 and export_btn.is_enabled():
            with page.expect_download(timeout=30000) as download_info:
                export_btn.click()
            download = download_info.value
            export_dest = EVIDENCE_DIR / download.suggested_filename
            download.save_as(str(export_dest))
            print(f"[EXPORT] Saved ZIP to {export_dest}")

        a6_hdr = page.get_by_text("Agent 6: Validation, Verification & QA").first
        snap(page, "24_agent6_validation_overview.png", a6_hdr)

        # Agent 6 Findings / API tabs if available
        for tab_name, fname in [
            ("API Parity", "25_agent6_api_parity.png"),
            ("Build & Tests", "26_agent6_build_tests.png"),
        ]:
            tab = page.locator("button", has_text=tab_name)
            if tab.count() > 0:
                tab.first.click()
                time.sleep(0.4)
                snap(page, fname, a6_hdr)

        # Completed banner & top AI status
        page.evaluate("window.scrollTo(0, 0)")
        time.sleep(0.5)
        snap(page, "27_workflow_completed_ai_status.png")

        # History / Analysis Detail page
        page.goto(f"{BASE_URL}/analysis/{request_id}/history", wait_until="networkidle")
        time.sleep(1.0)
        snap(page, "28_analysis_detail_history.png")

        # Dashboard with completed run
        page.goto(f"{BASE_URL}/dashboard", wait_until="networkidle")
        time.sleep(1.0)
        snap(page, "29_dashboard_with_completed_run.png")

        summary = {
            "request_id": request_id,
            "captured_screenshots": captured,
            "console_errors": console_errors,
            "page_errors": page_errors,
            "failed_responses": failed_responses,
        }
        (EVIDENCE_DIR / "live_ui_walkthrough_summary.json").write_text(
            json.dumps(summary, indent=2), encoding="utf-8"
        )
        print(f"[DONE] Captured {len(captured)} screenshots. Console errors: {len(console_errors)}, Page errors: {len(page_errors)}, Failed HTTP: {len(failed_responses)}")
        browser.close()


if __name__ == "__main__":
    main()
