import fs from "node:fs";
import path from "node:path";
import process from "node:process";
import { preview } from "vite";
import { chromium } from "playwright-core";

const ROOT = process.cwd();
const OUT = path.join(ROOT, "evidence", "loop", "r6");
const SHOTS = path.join(OUT, "captures");
fs.mkdirSync(SHOTS, { recursive: true });
const chromePath = process.env.CHROME_PATH || "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const report = {
  schema_version: 1,
  kind: "APGGE_R6_BENCHMARK_A_FAILURE_RETRY_SAVE",
  loop_revision: "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
  status: "FAIL_CLOSED",
  started_at: new Date().toISOString(),
  waypoints: [],
  events: [],
  errors: [],
  claim_scope: "TEST_ENV_ONLY_LOCAL_HARDWARE_GPU",
  formal_qualification: false,
  host_authenticity_verified: false,
};
let keyEvents = 0;
async function tap(page, keys, ms) {
  for (const k of keys) { await page.keyboard.down(k); keyEvents++; }
  await page.waitForTimeout(ms);
  for (const k of keys) { await page.keyboard.up(k); }
}
async function state(page) { return await page.evaluate(() => window.__APGGE__.getState()); }
async function pos(page) { return await page.evaluate(() => window.__APGGE__.debug.position()); }
async function driveTo(page, label, tx, tz, tol, timeoutMs) {
  const t0 = Date.now(); let taps = 0; let lastDist = 1e9; let stuck = 0;
  while (Date.now() - t0 < timeoutMs) {
    const p = await pos(page);
    const dx = tx - p.x, dz = tz - p.z; const dist = Math.hypot(dx, dz);
    if (dist <= tol) {
      report.waypoints.push({ label, target: [tx, tz], reached: [Number(p.x.toFixed(2)), Number(p.z.toFixed(2))], tolerance: tol, taps, seconds: +((Date.now() - t0) / 1000).toFixed(2) });
      return p;
    }
    if (dist > lastDist - 0.005) stuck++; else stuck = 0;
    lastDist = Math.min(lastDist, dist);
    let keys = [];
    if (Math.abs(dx) > 0.28 && Math.abs(dz) > 0.28) {
      if (Math.abs(dx) > Math.abs(dz) || stuck > 4) keys = [dx > 0 ? "KeyD" : "KeyA"];
      else keys = [dz > 0 ? "KeyS" : "KeyW"];
    } else {
      if (Math.abs(dx) > 0.22) keys.push(dx > 0 ? "KeyD" : "KeyA");
      if (Math.abs(dz) > 0.22) keys.push(dz > 0 ? "KeyS" : "KeyW");
    }
    if (!keys.length) keys = [dx > 0 ? "KeyD" : "KeyA"];
    await tap(page, keys, 65);
    taps++;
  }
  const p = await pos(page);
  throw new Error(`driveTo timeout ${label}: target ${tx},${tz} at ${p.x.toFixed(2)},${p.z.toFixed(2)}`);
}

async function run() {
  const server = await preview({ root: ROOT, preview: { host: "127.0.0.1", port: 4177, strictPort: true } });
  let browser;
  try {
    browser = await chromium.launch({
      executablePath: chromePath,
      headless: true,
      args: ["--use-gl=angle", "--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--enable-webgl", "--no-sandbox", "--disable-dev-shm-usage"],
    });
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.setDefaultTimeout(30000);
    const consoleErrors = [];
    const pageErrors = [];
    page.on("console", (m) => { if (m.type() === "error") consoleErrors.push(m.text()); });
    page.on("pageerror", (e) => pageErrors.push(String(e)));
    // No ?qa=1 and no localStorage QA flag: this is the production page.
    await page.goto("http://127.0.0.1:4177/breakwater.html", { waitUntil: "networkidle" });
    await page.waitForFunction(() => window.__APGGE__ && window.__APGGE__.ready === true, null, { timeout: 30000 });
    await page.waitForTimeout(300);

    const productionSurface = await page.evaluate(() => {
      const api = window.__APGGE__;
      const debug = api && api.debug ? api.debug : {};
      return {
        debugKeys: Object.keys(debug).sort(),
        exposedMutators: Object.keys(debug).filter((k) => !["position", "cellVisuals"].includes(k) && typeof debug[k] === "function"),
        loadIsStub: api && typeof api.load === "function" ? api.load("{}") === false : false,
      };
    });
    report.production_surface = productionSurface;

    await driveTo(page, "hazard-east-lane", 10, 10.5, 0.7, 15000);
    await driveTo(page, "hazard-entry", 10, 9.2, 0.5, 8000);
    const hazardStart = Date.now();
    let lost;
    while (Date.now() - hazardStart < 20000) {
      lost = await state(page);
      if (lost.status === "lost") break;
      await page.waitForTimeout(250);
    }
    report.hazard_exposure = {
      status: lost?.status,
      stability: lost?.stability,
      seconds: +((Date.now() - hazardStart) / 1000).toFixed(2),
    };
    await page.screenshot({ path: path.join(SHOTS, "benchmark-a-lost.png"), type: "png" });
    if (lost?.status !== "lost") throw new Error(`expected hazard loss, got ${JSON.stringify(lost)}`);

    await page.keyboard.press("KeyR");
    keyEvents++;
    await page.waitForTimeout(350);
    const retried = await state(page);
    report.retry_state = { status: retried.status, stability: retried.stability, cells: retried.cells, breakers: retried.breakers };
    if (retried.status !== "playing" || retried.stability !== 100 || retried.breakers.some(Boolean)) {
      throw new Error(`keyboard retry did not reset: ${JSON.stringify(retried)}`);
    }

    // Save/load via F5/F9 keyboard shortcuts after collecting one cell.
    await driveTo(page, "center-lane-z6", 0, 6, 0.5, 12000);
    await driveTo(page, "cell-left", -12, 6, 0.85, 14000);
    await page.keyboard.press("KeyE");
    keyEvents++;
    await page.waitForTimeout(200);
    const afterCollect = await state(page);
    report.after_collect = { status: afterCollect.status, cells: afterCollect.cells, cellActive: afterCollect.collectedCells };
    await page.keyboard.press("F5");
    keyEvents++;
    await page.waitForTimeout(200);
    // Shift+R is the documented reset shortcut while still playing.
    await page.keyboard.press("Shift+KeyR");
    keyEvents++;
    await page.waitForTimeout(250);
    const afterReset = await state(page);
    report.after_reset = { status: afterReset.status, cells: afterReset.cells };
    await page.keyboard.press("F9");
    keyEvents++;
    await page.waitForTimeout(300);
    const afterLoad = await state(page);
    report.after_load = { status: afterLoad.status, cells: afterLoad.cells, collectedCells: afterLoad.collectedCells };
    if (afterCollect.cells !== 1 || afterReset.cells !== 0 || afterLoad.cells !== 1) {
      throw new Error(`F5/F9 keyboard save/load failed: collect=${afterCollect.cells} reset=${afterReset.cells} load=${afterLoad.cells}`);
    }
    if (productionSurface.exposedMutators.length !== 0) throw new Error(`production mutators exposed: ${productionSurface.exposedMutators.join(",")}`);
    if (consoleErrors.length || pageErrors.length) throw new Error(`console=${consoleErrors.length} page=${pageErrors.length}`);
    report.key_events = keyEvents;
    report.console_errors = consoleErrors;
    report.page_errors = pageErrors;
    report.status = "PASS_LOCAL";
    await page.screenshot({ path: path.join(SHOTS, "benchmark-a-retry-save.png"), type: "png" });
  } finally {
    if (browser) await browser.close();
    if (server.httpServer) await new Promise((r) => server.httpServer.close(r));
  }
}
try {
  await run();
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-a-failure-retry-save.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.log(JSON.stringify({ status: report.status, key_events: report.key_events, hazard: report.hazard_exposure, retry: report.retry_state, after_load: report.after_load, production_surface: report.production_surface }, null, 2));
} catch (e) {
  report.status = "FAIL_CLOSED";
  report.error = String(e?.stack || e);
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-a-failure-retry-save.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.error(report.error);
  process.exit(1);
}
