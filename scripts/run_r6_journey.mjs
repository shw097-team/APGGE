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
  schema_version: 1, kind: "APGGE_R6_BENCHMARK_A_BREAKWATER", loop_revision: "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION", base_commit_audited: "5f90fddd561b590337a98416b5b993147fcf0fb6",
  game: "Breakwater Protocol", benchmark: "A", status: "FAIL_CLOSED", verifier: "scripts/run_r6_journey.mjs",
  real_input_only: false, teleport_used: false, direct_state_mutation: false, keyboard_only_navigation: false,
  started_at: new Date().toISOString(), waypoints: [], events: [], errors: [],
  claim_scope: "TEST_ENV_ONLY_LOCAL_HARDWARE_GPU", formal_qualification: false, host_authenticity_verified: false,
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
      const s = await state(page);
      report.waypoints.push({ label, target: [tx, tz], reached: [Number(p.x.toFixed(2)), Number(p.z.toFixed(2))], tolerance: tol, taps, seconds: +((Date.now()-t0)/1000).toFixed(2), status: s.status, breakers: s.breakers.filter(Boolean).length, cells: s.cells });
      return p;
    }
    if (dist > lastDist - 0.005) stuck++; else stuck = 0;
    lastDist = Math.min(lastDist, dist);
    // If blocked, step orthogonally toward the larger remaining delta first.
    let keys = [];
    if (Math.abs(dx) > 0.28 && Math.abs(dz) > 0.28) {
      // prefer the axis with larger remaining distance; alternate if stuck
      if (Math.abs(dx) > Math.abs(dz) || stuck > 4) keys = [dx > 0 ? "KeyD" : "KeyA"]; else keys = [dz > 0 ? "KeyS" : "KeyW"];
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
async function interact(page, label) {
  const before = await state(page);
  await page.keyboard.press("KeyE"); keyEvents++;
  await page.waitForTimeout(140);
  const after = await state(page);
  report.events.push({ label, action: "KeyE", before: { status: before.status, cells: before.cells, breakers: before.breakers }, after: { status: after.status, cells: after.cells, breakers: after.breakers, gateOpen: after.gateOpen }, at: await pos(page) });
  return after;
}
async function run() {
  const server = await preview({ root: ROOT, preview: { host: "127.0.0.1", port: 4176, strictPort: true } });
  let browser;
  try {
    browser = await chromium.launch({ executablePath: chromePath, headless: true, args: ["--use-gl=angle", "--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--enable-webgl", "--no-sandbox", "--disable-dev-shm-usage"] });
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.setDefaultTimeout(30000);
    const consoleErrors = []; const pageErrors = [];
    page.on("console", (m) => { if (m.type() === "error") consoleErrors.push(m.text()); });
    page.on("pageerror", (e) => pageErrors.push(String(e)));
    await page.goto("http://127.0.0.1:4176/breakwater.html", { waitUntil: "networkidle" });
    await page.waitForFunction(() => window.__APGGE__ && window.__APGGE__.ready === true, null, { timeout: 30000 });
    await page.waitForTimeout(600);
    // Instrument every exposed mutator so the no-shortcut claims are measured
    // rather than asserted before the run.
    await page.evaluate(() => {
      const audit = { teleport: 0, interact: 0, move: 0, act: 0, collect: 0, pulse: 0, repair: 0, load: 0, restart: 0 };
      const api = window.__APGGE__;
      if (api && api.debug) {
        for (const key of Object.keys(api.debug)) {
          const original = api.debug[key];
          if (typeof original !== "function") continue;
          api.debug[key] = (...args) => {
            if (Object.prototype.hasOwnProperty.call(audit, key)) audit[key] += 1;
            return original(...args);
          };
        }
      }
      for (const key of ["load", "restart"]) {
        const original = api && api[key];
        if (typeof original !== "function") continue;
        api[key] = (...args) => {
          audit[key] += 1;
          return original(...args);
        };
      }
      window.__APGGE_MUTATION_AUDIT__ = audit;
    });
    const glInfo = await page.evaluate(() => { const c=document.createElement("canvas"); const gl=c.getContext("webgl2"); const e=gl.getExtension("WEBGL_debug_renderer_info"); return e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : "unknown"; });
    report.renderer = glInfo;
    const initial = await state(page);
    report.initial_state = initial;
    await page.screenshot({ path: path.join(SHOTS, "benchmark-a-start.png") });
    const t0 = Date.now();
    // 1) center cell at (0,10) then console at (0,-12)
    await driveTo(page, "cell-center", 0, 10, 0.9, 12000);
    await interact(page, "collect-cell-center");
    await driveTo(page, "console-center-approach", 0, -10.6, 0.5, 16000);
    await interact(page, "repair-breaker-center");
    // 2) left cell (-12,6) via center x=0,z=6 lane then left
    await driveTo(page, "center-lane-z6", 0, 6, 0.5, 14000);
    await driveTo(page, "cell-left", -12, 6, 0.85, 14000);
    await interact(page, "collect-cell-left");
    await driveTo(page, "console-left-lane", -8, 6, 0.5, 9000);
    await driveTo(page, "console-left-approach", -8, -3.55, 0.5, 14000);
    await interact(page, "repair-breaker-left");
    // 3) right cell (12,5) via z=0 lane then up
    await driveTo(page, "left-lane-z0", -8, 0, 0.5, 9000);
    await driveTo(page, "right-lane-z0", 12, 0, 0.5, 20000);
    await driveTo(page, "cell-right", 12, 5, 0.85, 9000);
    await interact(page, "collect-cell-right");
    await driveTo(page, "console-right-lane", 8, 5, 0.5, 9000);
    await driveTo(page, "console-right-approach", 8, -4.55, 0.5, 14000);
    const s3 = await interact(page, "repair-breaker-right");
    report.after_breakers = s3;
    // 4) gate extraction approach via x=2.2 lane then back to x=0 near gate
    await driveTo(page, "gate-lane-east", 2.2, -4.6, 0.5, 9000);
    await driveTo(page, "gate-lane-south", 2.2, -13.4, 0.5, 12000);
    await driveTo(page, "gate-lane-center", 0, -13.4, 0.5, 6000);
    // The extraction circle is centred at (0,-18) with radius 3.0; require the
    // real-keyboard runner to genuinely enter it instead of stopping at the edge
    // (the R5 run could stop at z=-14.91, 0.09 outside the trigger).
    // Walk forward with real W-key taps until the game reports win. The gate
    // arch physically stops the player near z=-15.0, so requiring an exact
    // coordinate below that can never succeed even when extraction triggers.
    let gateTaps = 0;
    while (gateTaps < 40) {
      const current = await state(page);
      if (current.status === "won") break;
      await tap(page, ["KeyW"], 65);
      gateTaps++;
      await page.waitForTimeout(40);
    }
    const gatePos = await pos(page);
    const gateState = await state(page);
    report.waypoints.push({
      label: "gate-approach-extraction",
      target: [0, -18],
      reached: [Number(gatePos.x.toFixed(2)), Number(gatePos.z.toFixed(2))],
      tolerance: 3.0,
      taps: gateTaps,
      status: gateState.status,
      breakers: gateState.breakers.filter(Boolean).length,
      cells: gateState.cells
    });
    await page.waitForTimeout(300);
    const final = await state(page);
    report.final_state = final;
    report.journey_seconds = +((Date.now() - t0) / 1000).toFixed(2);
    report.key_events = keyEvents;
    await page.screenshot({ path: path.join(SHOTS, "benchmark-a-win.png") });
    // Keyboard restart after win; no pointer click or direct-state restart helper.
    await page.keyboard.press("KeyR");
    keyEvents++;
    await page.waitForTimeout(250);
    const restarted = await state(page);
    const mutationAudit = await page.evaluate(() => window.__APGGE_MUTATION_AUDIT__ || {});
    report.mutation_audit = mutationAudit;
    report.teleport_used = (mutationAudit.teleport || 0) > 0;
    report.direct_state_mutation = ["interact", "move", "act", "collect", "pulse", "repair", "load", "restart"].some((key) => (mutationAudit[key] || 0) > 0);
    report.keyboard_only_navigation = !report.teleport_used && !report.direct_state_mutation;
    report.real_input_only = report.keyboard_only_navigation;
    report.restart_state = { status: restarted.status, cells: restarted.cells, breakers: restarted.breakers, timeRemaining: restarted.timeRemaining };
    report.console_errors = consoleErrors; report.page_errors = pageErrors;
    if (final.status !== "won") throw new Error(`Breakwater journey did not win: status=${final.status}, breakers=${final.breakers}, cells=${final.cells}, time=${final.timeRemaining}`);
    if (!final.breakers.every(Boolean)) throw new Error("breakers not all repaired");
    if (restarted.status !== "playing" || restarted.breakers.some(Boolean)) throw new Error("restart did not reset run");
    if (consoleErrors.length || pageErrors.length) throw new Error(`errors console=${consoleErrors.length} page=${pageErrors.length}`);
    if (!/NVIDIA|GTX|RTX/i.test(glInfo) || /SwiftShader/i.test(glInfo)) throw new Error(`not hardware GPU: ${glInfo}`);
    report.status = "PASS_LOCAL";
  } finally {
    if (browser) await browser.close();
    if (server.httpServer) await new Promise((r) => server.httpServer.close(r));
  }
}
try {
  await run();
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-a.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.log(JSON.stringify({ status: report.status, journey_seconds: report.journey_seconds, key_events: report.key_events, waypoints: report.waypoints.length, final: { status: report.final_state.status, breakers: report.final_state.breakers, cells: report.final_state.cells }, restart: report.restart_state }, null, 2));
} catch (e) {
  report.status = "FAIL_CLOSED"; report.error = String(e?.stack || e); report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-a.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.error(report.error); process.exit(1);
}
