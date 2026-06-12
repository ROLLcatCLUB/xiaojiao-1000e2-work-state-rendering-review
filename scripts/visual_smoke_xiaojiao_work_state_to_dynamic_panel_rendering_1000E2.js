const fs = require("fs");
const path = require("path");
const childProcess = require("child_process");
const ROOT = path.resolve(__dirname, "..");
const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const PAGES = [{"id": "welcome", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_welcome_1000E2.html"}, {"id": "role", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_role_1000E2.html"}, {"id": "scope", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_scope_1000E2.html"}, {"id": "rhythm", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_rhythm_1000E2.html"}, {"id": "events", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_events_1000E2.html"}, {"id": "materials", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_materials_1000E2.html"}, {"id": "completion", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_completion_1000E2.html"}, {"id": "dashboard_preview", "file": "samples/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2/state_dashboard_preview_1000E2.html"}];
const VIEWPORTS = [{ id: "desktop", width: 1440, height: 1100 }, { id: "mobile", width: 390, height: 1100 }];
const OUT_DIR = path.join(ROOT, "docs/audit/screenshots/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2");
const SUMMARY = path.join(ROOT, "docs/audit/visual_smoke/xiaojiao_work_state_to_dynamic_panel_rendering_1000E2_summary.json");
function fileUrl(filePath) { return "file:///" + filePath.replace(/\\/g, "/"); }
function pngSize(buffer) {
  if (buffer.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") throw new Error("not a PNG");
  return { width: buffer.readUInt32BE(16), height: buffer.readUInt32BE(20) };
}
function main() {
  if (!fs.existsSync(CHROME)) throw new Error("Chrome not found: " + CHROME);
  fs.rmSync(OUT_DIR, { recursive: true, force: true });
  fs.mkdirSync(OUT_DIR, { recursive: true });
  fs.mkdirSync(path.dirname(SUMMARY), { recursive: true });
  const shots = [];
  for (const page of PAGES) {
    const html = path.join(ROOT, page.file);
    for (const viewport of VIEWPORTS) {
      const out = path.join(OUT_DIR, `${page.id}_${viewport.id}.png`);
      const run = childProcess.spawnSync(CHROME, [
        "--headless=new", "--disable-gpu", "--disable-extensions", "--disable-background-networking", "--disable-cache",
        "--disable-default-apps", "--no-first-run", `--window-size=${viewport.width},${viewport.height}`,
        `--screenshot=${out}`, fileUrl(html),
      ], { encoding: "utf8" });
      if (run.status !== 0) throw new Error(`screenshot failed: ${run.stderr}`);
      const buffer = fs.readFileSync(out);
      const size = pngSize(buffer);
      shots.push({ page_id: page.id, viewport: viewport.id, path: path.relative(ROOT, out).replace(/\\/g, "/"), width: size.width, height: size.height, bytes: buffer.length });
    }
  }
  fs.writeFileSync(SUMMARY, JSON.stringify({ stage_code: "1000E2_WORK_STATE_TO_DYNAMIC_PANEL_RENDERING", visual_smoke_completed: true, real_frontend_modified: false, runtime_connected: false, screenshots: shots }, null, 2));
  console.log("ALL_1000E2_WORK_STATE_TO_DYNAMIC_PANEL_RENDERING_CHECKS_OK_SCREENSHOTS_OK");
}
main();
