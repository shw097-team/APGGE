#!/usr/bin/env node
/**
 * APGGE R6 — Benchmark C (Tideglass Foundry) real-keyboard browser journey.
 *
 * Runs the built production page without QA mode. All game actions are issued
 * through real keyboard events (WASD, E, X, Space, R, M) and HUD save/load/
 * restart controls. This closes the local browser-route evidence gap, but it
 * does NOT prove external custodian custody or unseen evaluation: the report
 * keeps sealed=false and external_custody_required=true.
 */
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
const PORT = 4178;
const BASE = `http://127.0.0.1:${PORT}`;

const report = {
  schema_version: 1,
  kind: "APGGE_R6_BENCHMARK_C_BROWSER_JOURNEY",
  loop_revision: "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
  status: "FAIL_CLOSED",
  started_at: new Date().toISOString(),
  base_url: BASE,
  input_mode: "real-keyboard-and-hud-buttons-production-page-no-qa-mode",
  claim_scope: "TEST_ENV_ONLY_LOCAL_BROWSER_ROUTE_NOT_SEALED_ACCEPTANCE",
  sealed: false,
  sealed_claim_supported: false,
  external_custody_required: true,
  formal_qualification: false,
  host_authenticity_verified: false,
  events: [],
  waypoints: [],
  errors: [],
};
let keyEvents = 0;

const KEY_FOR = {
  "0,1": "KeyS",
  "0,-1": "KeyW",
  "1,0": "KeyD",
  "-1,0": "KeyA",
};

function k(p) {
  return `${p.x},${p.y}`;
}

function findPath(start, target, hazards, cols = 6, rows = 6) {
  const blocked = new Set(hazards.map(k));
  blocked.delete(k(start));
  if (k(start) === k(target)) return [];
  const q = [{ x: start.x, y: start.y }];
  const prev = new Map([[k(start), null]]);
  while (q.length) {
    const cur = q.shift();
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nx = cur.x + dx;
      const ny = cur.y + dy;
      if (nx < 0 || ny < 0 || nx >= cols || ny >= rows) continue;
      const nk = `${nx},${ny}`;
      if (blocked.has(nk) || prev.has(nk)) continue;
      prev.set(nk, { x: cur.x, y: cur.y });
      if (nk === k(target)) {
        const steps = [];
        let p = { x: nx, y: ny };
        while (k(p) !== k(start)) {
          const n = prev.get(k(p));
          steps.push({ from: n, to: p, key: KEY_FOR[`${p.x - n.x},${p.y - n.y}`] });
          p = n;
        }
        return steps.reverse();
      }
      q.push({ x: nx, y: ny });
    }
  }
  throw new Error(`no path from ${k(start)} to ${k(target)} avoiding hazards`);
}

async function getState(page) {
  return page.evaluate(() => window.__APGGE__.getState());
}

async function pressAndWait(page, key, predicate, label, timeoutMs = 20000) {
  const before = await getState(page);
  await page.keyboard.press(key);
  keyEvents++;
  const t0 = Date.now();
  while (Date.now() - t0 < timeoutMs) {
    await page.waitForTimeout(120);
    const after = await getState(page);
    if (predicate(after, before)) return after;
  }
  throw new Error(`timeout waiting for ${label} after key ${key}; state=${JSON.stringify(await getState(page))}`);
}

async function ensureAP(page, need) {
  let s = await getState(page);
  while (s.actionPoints < need) {
    if (s.status !== "playing") throw new Error(`cannot continue: status=${s.status}`);
    const turn = s.turn;
    s = await pressAndWait(page, "Space", (n) => n.turn === turn + 1, "end turn");
    report.events.push({ type: "endTurn", turn: s.turn, actionPoints: s.actionPoints });
  }
  return s;
}

async function moveAlong(page, steps, label) {
  for (const step of steps) {
    await ensureAP(page, 1);
    await pressAndWait(
      page,
      step.key,
      (n) => n.player.x === step.to.x && n.player.y === step.to.y,
      `${label} move ${k(step.from)}->${k(step.to)}`
    );
  }
}

async function moveTo(page, target, label) {
  const s = await getState(page);
  const steps = findPath(s.player, target, s.hazards, s.cols, s.rows);
  await moveAlong(page, steps, label);
  const after = await getState(page);
  report.waypoints.push({ label, target, reached: after.player, steps: steps.length, turn: after.turn, actionPoints: after.actionPoints });
  return after;
}

async function collect(page, label) {
  const before = await getState(page);
  const s = await pressAndWait(page, "KeyE", (n) => n.shardsHeld === before.shardsHeld + 1, `${label} collect`);
  report.events.push({ type: "collect", label, at: s.player, shardsHeld: s.shardsHeld, shardsCollected: s.shards.filter((x) => x.collected).length });
  return s;
}

async function channel(page, label) {
  const before = await getState(page);
  await ensureAP(page, 2);
  const at = (await getState(page)).player;
  const idx = before.relays.findIndex((r) => !r.channeled && r.x === at.x && r.y === at.y);
  if (idx < 0) throw new Error(`${label}: no unchanneled relay at ${k(at)}`);
  const s = await pressAndWait(page, "KeyE", (n) => n.relays[idx].channeled === true, `${label} channel relay ${idx}`);
  report.events.push({ type: "channel", label, relay: idx, at, shardsHeld: s.shardsHeld, actionPoints: s.actionPoints, relaysChanneled: s.relays.filter((r) => r.channeled).length });
  return s;
}

async function run() {
  const server = await preview({ root: ROOT, preview: { host: "127.0.0.1", port: PORT, strictPort: true } });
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
    // Production page: no ?qa=1 and no localStorage QA flag.
    await page.goto(`${BASE}/sealed-holdout.html`, { waitUntil: "networkidle" });
    await page.waitForFunction(() => window.__APGGE__ && window.__APGGE__.ready === true, null, { timeout: 30000 });
    await page.waitForTimeout(400);

    const productionSurface = await page.evaluate(() => {
      const api = window.__APGGE__;
      const debug = api && api.debug ? api.debug : {};
      return {
        gameId: api?.id,
        debugKeys: Object.keys(debug).sort(),
        exposedMutators: Object.keys(debug).filter((key) => typeof debug[key] === "function"),
        loadIsStub: api && typeof api.load === "function" ? api.load("{}") === false : false,
      };
    });
    report.production_surface = productionSurface;
    if (productionSurface.gameId !== "sealed-holdout") throw new Error(`wrong game page: ${productionSurface.gameId}`);
    if (productionSurface.exposedMutators.length !== 0) throw new Error(`production mutators exposed: ${productionSurface.exposedMutators.join(",")}`);
    if (!productionSurface.loadIsStub) throw new Error("production load is not a read-only stub");

    const initial = await getState(page);
    report.initial_state = {
      gameId: initial.gameId,
      player: initial.player,
      turn: initial.turn,
      turnLimit: initial.turnLimit,
      actionPoints: initial.actionPoints,
      stability: initial.stability,
      shardsHeld: initial.shardsHeld,
      relaysChanneled: initial.relays.filter((r) => r.channeled).length,
    };
    if (initial.status !== "playing" || initial.turn !== 1 || initial.player.x !== 0 || initial.player.y !== 0) {
      throw new Error(`unexpected initial state: ${JSON.stringify(initial)}`);
    }

    // Mute / unmute keyboard feedback; verify the rendered toast text.
    await page.keyboard.press("KeyM");
    keyEvents++;
    await page.waitForFunction(() => document.querySelector('[data-hud="toast"]')?.textContent === "AUDIO MUTED", null, { timeout: 10000 });
    const mutedToast = await page.evaluate(() => document.querySelector('[data-hud="toast"]')?.textContent || "");
    await page.keyboard.press("KeyM");
    keyEvents++;
    await page.waitForFunction(() => document.querySelector('[data-hud="toast"]')?.textContent === "AUDIO ONLINE", null, { timeout: 10000 });
    const unmutedToast = await page.evaluate(() => document.querySelector('[data-hud="toast"]')?.textContent || "");
    report.audio_toggle = { mutedToast, unmutedToast };
    if (mutedToast !== "AUDIO MUTED" || unmutedToast !== "AUDIO ONLINE") {
      throw new Error(`audio toggle toast mismatch: ${JSON.stringify(report.audio_toggle)}`);
    }

    // 1. Collect shard S2 at (4,0).
    await moveTo(page, { x: 4, y: 0 }, "shard-S2");
    await collect(page, "S2");

    // 2. Deliberately step on hazard (4,1), take -8 stability, then use keyboard X rest twice (+4 each).
    await ensureAP(page, 1);
    await pressAndWait(page, "KeyS", (n) => n.player.x === 4 && n.player.y === 1 && n.stability === 92, "hazard step");
    report.hazard = { at: { x: 4, y: 1 }, stabilityAfterHit: (await getState(page)).stability };
    await ensureAP(page, 2);
    const r1 = await pressAndWait(page, "KeyX", (n, b) => n.stability === b.stability + 4, "rest 1");
    const r2 = await pressAndWait(page, "KeyX", (n, b) => n.stability === b.stability + 4, "rest 2");
    report.rest_actions = { afterFirst: { stability: r1.stability, actionPoints: r1.actionPoints }, afterSecond: { stability: r2.stability, actionPoints: r2.actionPoints } };
    if (r2.stability !== 100) throw new Error(`rest did not restore to 100: ${r2.stability}`);

    // 3. Collect S3 (3,1) and S4 (2,1).
    await moveTo(page, { x: 3, y: 1 }, "shard-S3");
    await collect(page, "S3");
    await moveTo(page, { x: 2, y: 1 }, "shard-S4");
    await collect(page, "S4");

    // 4. Channel relay R1 (1,3).
    await moveTo(page, { x: 1, y: 3 }, "relay-R1");
    await channel(page, "R1");

    // 5. Collect S1 (0,5), then channel R2 (0,2) and R3 (3,5).
    await moveTo(page, { x: 0, y: 5 }, "shard-S1");
    await collect(page, "S1");
    await moveTo(page, { x: 0, y: 2 }, "relay-R2");
    await channel(page, "R2");
    await moveTo(page, { x: 3, y: 5 }, "relay-R3");
    await channel(page, "R3");

    const beforeSave = await getState(page);
    if (beforeSave.relays.filter((r) => r.channeled).length !== 3 || beforeSave.shardsHeld !== 1) {
      throw new Error(`unexpected pre-exit state: relays=${JSON.stringify(beforeSave.relays)} held=${beforeSave.shardsHeld}`);
    }

    // 6. HUD save -> restart -> load round-trip, then reach exit with real movement keys.
    await page.click('[data-hud="save"]');
    await page.waitForTimeout(350);
    const saveToast = await page.evaluate(() => document.querySelector('[data-hud="toast"]')?.textContent || "");
    await page.click('[data-hud="restart"]');
    await page.waitForFunction(() => window.__APGGE__.getState().turn === 1 && window.__APGGE__.getState().shardsHeld === 0, null, { timeout: 10000 });
    const afterRestart = await getState(page);
    await page.click('[data-hud="load"]');
    await page.waitForFunction((turn) => { const s = window.__APGGE__.getState(); return s.turn === turn && s.relays.every((r) => r.channeled) && s.shardsHeld === 1; }, beforeSave.turn, { timeout: 10000 });
    const afterLoad = await getState(page);
    report.save_load_restart = {
      saveToast,
      restarted: { turn: afterRestart.turn, shardsHeld: afterRestart.shardsHeld, relaysChanneled: afterRestart.relays.filter((r) => r.channeled).length },
      loaded: { turn: afterLoad.turn, shardsHeld: afterLoad.shardsHeld, relaysChanneled: afterLoad.relays.filter((r) => r.channeled).length, player: afterLoad.player },
    };
    if (saveToast !== "CHECKPOINT SAVED" || afterRestart.turn !== 1 || afterLoad.turn !== beforeSave.turn) {
      throw new Error(`HUD save/restart/load mismatch: ${JSON.stringify(report.save_load_restart)}`);
    }

    await moveTo(page, { x: 5, y: 5 }, "extraction-exit");
    const won = await getState(page);
    report.final_state = {
      status: won.status,
      player: won.player,
      turn: won.turn,
      turnLimit: won.turnLimit,
      actionPoints: won.actionPoints,
      stability: won.stability,
      shardsCollected: won.shards.filter((s) => s.collected).length,
      shardsHeld: won.shardsHeld,
      relaysChanneled: won.relays.filter((r) => r.channeled).length,
      score: won.score,
    };
    if (won.status !== "won" || won.relays.filter((r) => r.channeled).length !== 3 || won.turn > won.turnLimit) {
      throw new Error(`Benchmark C journey did not win cleanly: ${JSON.stringify(won)}`);
    }
    await page.screenshot({ path: path.join(SHOTS, "benchmark-c-win.png"), type: "png" });

    // 7. Keyboard R restart after win proves replayability from the real keyboard handler.
    await pressAndWait(page, "KeyR", (n) => n.status === "playing" && n.turn === 1 && n.shardsHeld === 0 && n.relays.every((r) => !r.channeled), "replay restart");
    const replay = await getState(page);
    report.replay_state = { status: replay.status, turn: replay.turn, shardsHeld: replay.shardsHeld, relaysChanneled: replay.relays.filter((r) => r.channeled).length, player: replay.player, stability: replay.stability };

    if (consoleErrors.length || pageErrors.length) throw new Error(`console=${consoleErrors.length} page=${pageErrors.length}`);
    report.key_events = keyEvents;
    report.console_errors = consoleErrors;
    report.page_errors = pageErrors;
    report.status = "PASS_LOCAL";
  } finally {
    if (browser) await browser.close();
    if (server.httpServer) await new Promise((resolve) => server.httpServer.close(resolve));
  }
}

try {
  await run();
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-c-browser-journey.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.log(JSON.stringify({ status: report.status, key_events: report.key_events, turns: report.final_state.turn, score: report.final_state.score, production_surface: report.production_surface, rest: report.rest_actions, sealed: report.sealed, external_custody_required: report.external_custody_required }, null, 2));
} catch (error) {
  report.status = "FAIL_CLOSED";
  report.error = String(error?.stack || error);
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, "benchmark-c-browser-journey.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.error(report.error);
  process.exit(1);
}
