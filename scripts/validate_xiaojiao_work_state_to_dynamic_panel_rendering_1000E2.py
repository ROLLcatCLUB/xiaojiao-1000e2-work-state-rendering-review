from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

STAGE_CODE = '1000E2_WORK_STATE_TO_DYNAMIC_PANEL_RENDERING'
FINAL_STATUS = 'XIAOJIAO_WORK_STATE_TO_DYNAMIC_PANEL_RENDERING_PASS'
SLUG = 'xiaojiao_work_state_to_dynamic_panel_rendering_1000E2'
MARKER = 'ALL_1000E2_WORK_STATE_TO_DYNAMIC_PANEL_RENDERING_CHECKS_OK'
NEXT_STAGE = '1000E2_REVIEW_PENDING_BEFORE_1000E3'
REQUIRED_FILES = ['docs/foundation/xiaojiao_art_teacher_pre_class_workbench_implementation_blueprint_1000E0.json', 'docs/foundation/xiaojiao_art_teacher_pre_class_workbench_guided_onboarding_static_mock_1000E1_R1.json', 'docs/foundation/xiaojiao_dynamic_work_panel_contract_1000C.json', 'docs/foundation/xiaojiao_agent_action_policy_and_work_state_contract_1000D.json', 'docs/foundation/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2.md', 'docs/foundation/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2.json', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/work_state_fixture_1000E2.json', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/work_view_composer_contract_1000E2.json', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/work_state_renderer_1000E2.js', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/work_state_renderer_1000E2.css', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/sample_index_1000E2.json', 'docs/audit/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_report.md', 'docs/audit/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_result.json', 'docs/audit/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_checklist.json', 'docs/audit_packages/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_manifest.json', 'scripts/validate_xiaojiao_work_state_to_dynamic_panel_rendering_1000E2.py', 'scripts/visual_smoke_xiaojiao_work_state_to_dynamic_panel_rendering_1000E2.js', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_welcome_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_role_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_scope_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_rhythm_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_events_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_materials_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_completion_1000E2.html', 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_dashboard_preview_1000E2.html', 'docs/audit/visual_smoke/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_summary.json', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/welcome_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/role_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/scope_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/rhythm_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/events_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/materials_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/completion_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/dashboard_preview_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/welcome_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/role_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/scope_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/rhythm_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/events_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/materials_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/completion_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/dashboard_preview_mobile.png', 'docs/audit_packages/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2.zip']
SCREENSHOTS = ['docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/welcome_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/role_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/scope_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/rhythm_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/events_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/materials_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/completion_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/dashboard_preview_desktop.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/welcome_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/role_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/scope_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/rhythm_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/events_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/materials_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/completion_mobile.png', 'docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/dashboard_preview_mobile.png']
STATE_ORDER = ['welcome', 'role', 'scope', 'rhythm', 'events', 'materials', 'completion', 'dashboard_preview']
BOUNDARY_FALSE_KEYS = ['real_ui_implemented', 'real_frontend_modified', 'runtime_connected', 'provider_called', 'database_written', 'memory_written', 'feishu_written', 'formal_export_created', 'classroom_student_runtime_connected', 'old_sealed_stage_modified', 'full_repo_blind_rename_performed', 'entered_1000E3', 'entered_1000F']
FORBIDDEN_VISIBLE = ["Sufficiency Gate", "blocking_required", "precision_required", "validator", "static mock", "provider", "runtime", "database", "memory", "Feishu", "Jarvis", "小备", "Step "]

def fail(message: str) -> None:
    raise SystemExit(f"VALIDATION_FAILED: {message}")

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def png_size(path: Path):
    data = path.read_bytes()
    if data[:8].hex() != "89504e470d0a1a0a":
        fail(f"not png: {path}")
    return len(data)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=None)
    args = parser.parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")

    contract = load_json(root / f"docs/foundation/{SLUG}.json")
    result = load_json(root / f"docs/audit/{SLUG}_result.json")
    manifest = load_json(root / f"docs/audit_packages/{SLUG}_manifest.json")
    fixture = load_json(root / f"samples/{SLUG}/work_state_fixture_1000E2.json")
    composer = load_json(root / f"samples/{SLUG}/work_view_composer_contract_1000E2.json")
    visual = load_json(root / "docs/audit/visual_smoke/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_summary.json")
    html_text = "\n".join((root / page["file"]).read_text(encoding="utf-8") for page in [{'state_id': 'welcome', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_welcome_1000E2.html', 'title': 'welcome'}, {'state_id': 'role', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_role_1000E2.html', 'title': 'role'}, {'state_id': 'scope', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_scope_1000E2.html', 'title': 'scope'}, {'state_id': 'rhythm', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_rhythm_1000E2.html', 'title': 'rhythm'}, {'state_id': 'events', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_events_1000E2.html', 'title': 'events'}, {'state_id': 'materials', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_materials_1000E2.html', 'title': 'materials'}, {'state_id': 'completion', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_completion_1000E2.html', 'title': 'completion'}, {'state_id': 'dashboard_preview', 'file': 'samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_dashboard_preview_1000E2.html', 'title': 'dashboard preview'}])
    visible_html_text = re.sub(r"<script[\s\S]*?</script>", "", html_text)

    if contract.get("stage_code") != STAGE_CODE or contract.get("stage_type") != "state_driven_static_renderer_only":
        fail("contract identity mismatch")
    if result.get("final_status") != FINAL_STATUS or result.get("pass") is not True or result.get("marker") != MARKER:
        fail("result mismatch")
    if contract.get("next_stage") != NEXT_STAGE or result.get("next_stage") != NEXT_STAGE:
        fail("next_stage mismatch")
    for key in BOUNDARY_FALSE_KEYS:
        if result.get("boundary_flags", {}).get(key) is not False:
            fail(f"unsafe boundary flag: {key}")
    if [state["state_id"] for state in fixture.get("states", [])] != STATE_ORDER:
        fail("state order mismatch")
    required_fields = set(composer.get("required_state_fields", []))
    for state in fixture["states"]:
        if not required_fields.issubset(state.keys()):
            fail(f"state missing required fields: {state.get('state_id')}")
        if state["state_id"] != "dashboard_preview" and state.get("dynamic_panels"):
            fail("dynamic panels should only appear in dashboard preview fixture")
    dashboard = fixture["states"][-1]
    panel_ids = [panel["panel_id"] for panel in dashboard.get("dynamic_panels", [])]
    for panel_id in ["teaching_work_plan", "week_work_graph", "today_items"]:
        if panel_id not in panel_ids:
            fail(f"missing dashboard panel: {panel_id}")
    for bad in FORBIDDEN_VISIBLE:
        if bad in visible_html_text:
            fail(f"forbidden teacher visible term: {bad}")
    if 'selected' in visible_html_text:
        fail("default selected choice appears")
    renderer_text = (root / f"samples/{SLUG}/work_state_renderer_1000E2.js").read_text(encoding="utf-8")
    runtime_source = html_text + "\n" + renderer_text + "\n" + json.dumps(fixture, ensure_ascii=False)
    for leaked in ["draft_available", "waiting_plan", "waiting_week_graph", "draft_status", "missing_info", "available_actions", "teaching_focus", "prep_tasks", "evaluation_tasks", "carry_over", "priority", "task_type"]:
        if leaked in visible_html_text:
            fail(f"internal field leaked into visible html: {leaked}")
    if "第 ${state.step_index} / 5 步" not in runtime_source or "稍后再补，不急" not in runtime_source or "小教建议" not in runtime_source:
        fail("expected E2 teacher-visible labels missing")
    if visual.get("visual_smoke_completed") is not True:
        fail("visual smoke not completed")
    if len(visual.get("screenshots", [])) != 16:
        fail("expected sixteen screenshots")
    for rel in SCREENSHOTS:
        if png_size(root / rel) < 5000:
            fail(f"screenshot too small: {rel}")

    with zipfile.ZipFile(root / f"docs/audit_packages/{SLUG}.zip", "r") as zf:
        zip_entries = zf.namelist()
    for entry in zip_entries:
        normalized = entry.replace("\\", "/")
        if normalized.startswith("/") or ":" in normalized:
            fail(f"unsafe ZIP path: {entry}")
        if any(part in normalized.lower() for part in [".env", "token", "secret", "node_modules", "__pycache__", ".db", ".sqlite"]):
            fail(f"forbidden ZIP entry: {entry}")
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        fail("manifest alignment fields not empty")
    if sorted(manifest.get("zip_entries", [])) != sorted(zip_entries):
        fail("manifest entries mismatch zip")
    print(MARKER)
    return 0

if __name__ == "__main__":
    sys.exit(main())
