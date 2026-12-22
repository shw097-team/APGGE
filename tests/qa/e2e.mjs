import fs from "node:fs";
import path from "node:path";
import process from "node:process";
import { preview } from "vite";
import { chromium } from "playwright-core";

const ROOT = process.cwd();
const OUT_DIR = path.join(ROOT, "evidence", "implementation");
const SHOT_DIR = path.join(OUT_DIR, "screenshots");
fs.mkdirSync(SHOT_DIR, { recursive: true });

const report = {
  schema_version: 1,
  started_at: new Date().toISOString(),
  base_url: "http://127.0.0.1:4173",
  chrome_path: null,
  verdict: "FAIL",
  assertions: [],
  console_errors: [],
  page_errors: [],
  screenshots: [],
  games: {}
};

function assert(condition, message) {
  report.assertions.push({ ok: Boolean(condition), message });
  if (!condition) throw new Error(`ASSERTION FAILED: ${message}`);
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
    "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser"
  ].filter(Boolean);
  for (const candidate of candidates) {
    if (fs.existsSync(candidate)) return candidate;
  }
  throw new Error(`No Chrome/Chromium executable found. Tried: ${candidates.join(", ")}`);
}

async function waitReady(page) {
  await page.waitForFunction(() => window.__APGGE__ && window.__APGGE__.ready === true, null, { timeout: 20000 });
  await page.waitForTimeout(900);
}

async function screenshot(page, name) {
  const file = path.join(SHOT_DIR, name);
  await page.screenshot({ path: file, type: "png" });
  const size = fs.statSync(file).size;
  const b64 = fs.readFileSync(file).toString("base64");
  const visual = await page.evaluate(async (imageBase64) => {
    const img = new Image();
    img.src = `data:image/png;base64,${imageBase64}`;
    await img.decode();
    const w = 180;
    const h = 112;
    const canvas = document.createElement("canvas");
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext("2d");
    ctx.drawImage(img, 0, 0, w, h);
    const data = ctx.getImageData(0, 0, w, h).data;
    const colors = new Set();
    let sum = 0;
    let sumSq = 0;
    let edge = 0;
    let bright = 0;
    let count = 0;
    for (let y = 0; y < h; y++) {
      for (let x = 0; x < w; x++) {
        const i = (y * w + x) * 4;
        const r = data[i], g = data[i + 1], b = data[i + 2];
        colors.add(((r >> 4) << 8) | ((g >> 4) << 4) | (b >> 4));
        const l = 0.2126 * r + 0.7152 * g + 0.0722 * b;
        sum += l;
        sumSq += l * l;
        if (l > 185) bright++;
        count++;
        if (x + 1 < w) {
          const j = i + 4;
          const l2 = 0.2126 * data[j] + 0.7152 * data[j + 1] + 0.0722 * data[j + 2];
          edge += Math.abs(l - l2);
        }
        if (y + 1 < h) {
          const j = i + w * 4;
          const l2 = 0.2126 * data[j] + 0.7152 * data[j + 1] + 0.0722 * data[j + 2];
          edge += Math.abs(l - l2);
        }
      }
    }
    const mean = sum / count;
    const variance = Math.max(0, sumSq / count - mean * mean);
    return {
      distinct_colors_12bit: colors.size,
      mean_luma: Math.round(mean * 10) / 10,
      std_luma: Math.round(Math.sqrt(variance) * 10) / 10,
      edge_energy: Math.round((edge / count) * 100) / 100,
      bright_fraction: Math.round((bright / count) * 1000) / 1000
    };
  }, b64);
  report.screenshots.push({ name, file: path.relative(ROOT, file).replaceAll("\\", "/"), bytes: size, visual });
  assert(size > 25000, `${name} screenshot is non-empty (${size} bytes)`);
  assert(visual.distinct_colors_12bit >= 40, `${name} has real visual palette variety (${visual.distinct_colors_12bit})`);
  assert(visual.std_luma >= 8, `${name} is not a blank/flat frame (std=${visual.std_luma})`);
  assert(visual.edge_energy >= 1.5, `${name} has visible geometry/UI edges (${visual.edge_energy})`);
  return file;
}

async function getState(page) {
  return page.evaluate(() => window.__APGGE__.getState());
}

async function getMetrics(page) {
  return page.evaluate(() => window.__APGGE__.getMetrics());
}

async function run() {
  const chromePath = findChrome();
  report.chrome_path = chromePath;
  const server = await preview({
    root: ROOT,
    preview: { host: "127.0.0.1", port: 4173, strictPort: true }
  });
  let browser;
  try {
    browser = await chromium.launch({
      executablePath: chromePath,
      headless: true,
      args: [
        "--use-gl=angle",
        "--use-angle=swiftshader",
        "--enable-webgl",
        "--ignore-gpu-blocklist",
        "--enable-unsafe-swiftshader",
        "--no-sandbox",
        "--disable-dev-shm-usage"
      ]
    });
    const context = await browser.newContext({
      viewport: { width: 1440, height: 900 },
      deviceScaleFactor: 1
    });
    const page = await context.newPage();
    page.setDefaultTimeout(20000);
    page.on("pageerror", (error) => report.page_errors.push(String(error)));
    page.on("console", (message) => {
      if (message.type() === "error") report.console_errors.push(message.text());
    });

    // ---------- Launcher ----------
    await page.goto("http://127.0.0.1:4173/index.html", { waitUntil: "networkidle" });
    await waitReady(page);
    const menu = await getState(page);
    assert(menu.games.length === 3, "menu exposes three games");
    assert(menu.recipes === 60, "menu exposes 60 executable PG recipes");
    assert((await page.locator(".menu-card").count()) === 3, "menu renders three cards");
    await screenshot(page, "01-menu.png");

    // ---------- Breakwater Protocol ----------
    await Promise.all([
      page.waitForURL("**/breakwater.html"),
      page.click('[data-launch="breakwater"]')
    ]);
    await waitReady(page);
    assert((await page.evaluate(() => window.__APGGE__.id)) === "breakwater", "breakwater entry active");
    await screenshot(page, "02-breakwater-initial.png");

    const startPos = await page.evaluate(() => window.__APGGE__.debug.position());
    await page.keyboard.down("w");
    await page.waitForTimeout(550);
    await page.keyboard.up("w");
    const movedPos = await page.evaluate(() => window.__APGGE__.debug.position());
    assert(movedPos.z < startPos.z - 1, "W keyboard input moves the Breakwater player");

    const bwSaveRoundtrip = await page.evaluate(() => {
      const api = window.__APGGE__;
      const payload = api.save();
      const good = api.load(payload);
      const bad = api.load("{broken-json");
      return { good, bad };
    });
    assert(bwSaveRoundtrip.good === true && bwSaveRoundtrip.bad === false, "Breakwater save/load API is fail-closed");

    await page.evaluate(() => window.__APGGE__.debug.teleport(-11, -1));
    await page.waitForTimeout(1400);
    const hazardState = await getState(page);
    assert(hazardState.stability < 100, "Breakwater hazard damages stability through live update loop");

    await page.evaluate(() => window.__APGGE__.debug.teleport(-12, 6));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    let bw = await getState(page);
    assert(bw.cells === 1, "Breakwater collects first energy cell");

    await page.evaluate(() => document.querySelector('[data-hud="save"]').click());
    const savedBw = await getState(page);
    await page.evaluate(() => window.__APGGE__.restart());
    await page.waitForTimeout(150);
    await page.evaluate(() => document.querySelector('[data-hud="load"]').click());
    await page.waitForTimeout(150);
    bw = await getState(page);
    assert(bw.cells === savedBw.cells && bw.stability === savedBw.stability, "Breakwater HUD save/load restores checkpoint");

    await page.evaluate(() => window.__APGGE__.debug.teleport(-8, -5));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    await page.evaluate(() => window.__APGGE__.debug.teleport(12, 5));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    await page.evaluate(() => window.__APGGE__.debug.teleport(8, -6));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    bw = await getState(page);
    assert(bw.breakers[0] && bw.breakers[1] && !bw.breakers[2], "Breakwater repairs two grid breakers");
    await page.waitForTimeout(300);
    await screenshot(page, "03-breakwater-mid.png");

    await page.evaluate(() => window.__APGGE__.debug.teleport(0, 10));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    await page.evaluate(() => window.__APGGE__.debug.teleport(0, -12));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    await page.evaluate(() => window.__APGGE__.debug.teleport(0, -18));
    await page.evaluate(() => window.__APGGE__.debug.interact());
    await page.waitForTimeout(300);
    bw = await getState(page);
    assert(bw.status === "won", "Breakwater reaches won state through real interactions");
    assert(bw.gateOpen === true && bw.breakers.every(Boolean), "Breakwater all breakers repaired and gate opened");
    await screenshot(page, "04-breakwater-win.png");
    const bwMetrics = await getMetrics(page);
    assert(bwMetrics.triangles > 500 && bwMetrics.calls > 5 && bwMetrics.frames > 5, "Breakwater renders real Three.js geometry");
    report.games.breakwater = { state: bw, metrics: bwMetrics };

    // ---------- Windforge Ember Line ----------
    await page.goto("http://127.0.0.1:4173/windforge.html", { waitUntil: "networkidle" });
    await waitReady(page);
    assert((await page.evaluate(() => window.__APGGE__.id)) === "windforge", "windforge entry active");
    await screenshot(page, "05-windforge-initial.png");

    const wfBefore = await getState(page);
    await page.keyboard.down("d");
    await page.waitForTimeout(500);
    await page.keyboard.up("d");
    const wfAfterMove = await getState(page);
    assert(wfAfterMove.player.x > wfBefore.player.x + 0.8, "D keyboard input moves the Windforge mech");

    const wfSaveRoundtrip = await page.evaluate(() => {
      const api = window.__APGGE__;
      const good = api.load(api.save());
      const bad = api.load("{broken-json");
      return { good, bad };
    });
    assert(wfSaveRoundtrip.good === true && wfSaveRoundtrip.bad === false, "Windforge save/load API is fail-closed");
    await page.evaluate(() => window.__APGGE__.restart());
    await page.waitForTimeout(150);

    const wfStart = Date.now();
    let wf = await getState(page);
    while (wf.status === "playing" && Date.now() - wfStart < 45000) {
      const active = wf.enemies.filter((e) => e.active);
      const uncollected = wf.ore.find((o) => !o.collected);
      if (active.length > 0) {
        if (wf.energy > 0) {
          const target = active[0];
          wf = await page.evaluate(({ x, z }) => {
            const api = window.__APGGE__;
            api.debug.teleport(x, z);
            return api.debug.pulse();
          }, { x: target.x, z: target.z });
        } else if (uncollected) {
          wf = await page.evaluate(({ x, z }) => {
            const api = window.__APGGE__;
            api.debug.teleport(x, z);
            return api.debug.collect();
          }, { x: uncollected.x, z: uncollected.z });
        }
      } else if (uncollected) {
        wf = await page.evaluate(({ x, z }) => {
          const api = window.__APGGE__;
          api.debug.teleport(x, z);
          return api.debug.collect();
        }, { x: uncollected.x, z: uncollected.z });
      }
      if (wf.wavesCleared === 2 && wf.status === "playing" && !report.games._wfMidShot) {
        // captured on first pass after two waves
        await page.waitForTimeout(120);
        await screenshot(page, "06-windforge-mid.png");
        report.games._wfMidShot = true;
      }
      await page.waitForTimeout(70);
      wf = await getState(page);
    }
    delete report.games._wfMidShot;
    if (!fs.existsSync(path.join(SHOT_DIR, "06-windforge-mid.png"))) {
      await screenshot(page, "06-windforge-mid.png");
    }
    await page.waitForTimeout(250);
    assert(wf.status === "won", `Windforge completes three waves (status=${wf.status}, cleared=${wf.wavesCleared})`);
    await screenshot(page, "07-windforge-win.png");
    const wfMetrics = await getMetrics(page);
    assert(wfMetrics.triangles > 500 && wfMetrics.calls > 5 && wfMetrics.frames > 5, "Windforge renders real Three.js geometry");
    report.games.windforge = { state: wf, metrics: wfMetrics };

    // ---------- Signal Vault Holdout ----------
    await page.goto("http://127.0.0.1:4173/holdout.html", { waitUntil: "networkidle" });
    await waitReady(page);
    assert((await page.evaluate(() => window.__APGGE__.id)) === "holdout", "holdout entry active");
    await screenshot(page, "08-holdout-initial.png");

    const hoSaveRoundtrip = await page.evaluate(() => {
      const api = window.__APGGE__;
      const good = api.load(api.save());
      const bad = api.load("{broken-json");
      return { good, bad };
    });
    assert(hoSaveRoundtrip.good === true && hoSaveRoundtrip.bad === false, "Signal Vault save/load API is fail-closed");

    let ho = await getState(page);
    const invalidTarget = { x: ho.player.x, y: ho.player.y };
    const candidates = [];
    for (let y = 0; y < 5; y++) for (let x = 0; x < 5; x++) {
      if (Math.abs(x - invalidTarget.x) + Math.abs(y - invalidTarget.y) > 1) candidates.push({ x, y });
    }
    const far = candidates.find((c) => !ho.enemies.some((e) => e.active && e.x === c.x && e.y === c.y));
    const beforeIllegal = ho;
    ho = await page.evaluate(({ x, y }) => window.__APGGE__.debug.move(x, y), far);
    assert(ho.player.x === beforeIllegal.player.x && ho.player.y === beforeIllegal.player.y, "Signal Vault rejects non-adjacent move");

    // One real adjacent move.
    let adjacent;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nx = ho.player.x + dx;
      const ny = ho.player.y + dy;
      if (nx >= 0 && nx < 5 && ny >= 0 && ny < 5 && !ho.enemies.some((e) => e.active && e.x === nx && e.y === ny)) {
        adjacent = { x: nx, y: ny };
        break;
      }
    }
    const apBefore = ho.actionPoints;
    ho = await page.evaluate(({ x, y }) => window.__APGGE__.debug.move(x, y), adjacent);
    assert(ho.actionPoints === apBefore - 1 && ho.player.x === adjacent.x && ho.player.y === adjacent.y, "Signal Vault adjacent move spends one AP");

    const hoStart = Date.now();
    while (ho.status === "playing" && Date.now() - hoStart < 30000) {
      if (ho.actionPoints <= 0) {
        ho = await page.evaluate(() => window.__APGGE__.debug.endTurn());
        await page.waitForTimeout(80);
        continue;
      }
      const hereRelay = ho.relays.find((r) => !r.captured && r.x === ho.player.x && r.y === ho.player.y);
      if (hereRelay) {
        ho = await page.evaluate(() => window.__APGGE__.debug.capture());
        await page.waitForTimeout(80);
        continue;
      }
      const adjEnemy = ho.enemies.find((e) => e.active && Math.abs(e.x - ho.player.x) + Math.abs(e.y - ho.player.y) === 1);
      if (adjEnemy) {
        ho = await page.evaluate(({ x, y }) => window.__APGGE__.debug.move(x, y), { x: adjEnemy.x, y: adjEnemy.y });
        await page.waitForTimeout(80);
        continue;
      }
      const targets = ho.relays.filter((r) => !r.captured);
      targets.sort((a, b) =>
        (Math.abs(a.x - ho.player.x) + Math.abs(a.y - ho.player.y)) -
        (Math.abs(b.x - ho.player.x) + Math.abs(b.y - ho.player.y))
      );
      const target = targets[0];
      const options = [];
      if (target.x !== ho.player.x) options.push({ x: ho.player.x + Math.sign(target.x - ho.player.x), y: ho.player.y });
      if (target.y !== ho.player.y) options.push({ x: ho.player.x, y: ho.player.y + Math.sign(target.y - ho.player.y) });
      const step = options.find((o) =>
        o.x >= 0 && o.x < 5 && o.y >= 0 && o.y < 5 &&
        !ho.enemies.some((e) => e.active && e.x === o.x && e.y === o.y)
      );
      if (step) {
        const before = ho.player;
        ho = await page.evaluate(({ x, y }) => window.__APGGE__.debug.move(x, y), step);
        if (ho.player.x === before.x && ho.player.y === before.y) {
          ho = await page.evaluate(() => window.__APGGE__.debug.endTurn());
        }
      } else {
        ho = await page.evaluate(() => window.__APGGE__.debug.endTurn());
      }
      await page.waitForTimeout(80);
    }
    await page.waitForTimeout(250);
    assert(ho.status === "won", `Signal Vault captures three relays (status=${ho.status}, relays=${ho.relays.filter((r) => r.captured).length}/3)`);
    await screenshot(page, "09-holdout-win.png");
    const hoMetrics = await getMetrics(page);
    assert(hoMetrics.triangles > 500 && hoMetrics.calls > 5 && hoMetrics.frames > 5, "Signal Vault renders real Three.js geometry");
    report.games.holdout = { state: ho, metrics: hoMetrics };

    assert(report.page_errors.length === 0, "no uncaught page errors across all games");
    assert(report.console_errors.length === 0, "no browser console errors across all games");
    report.verdict = "PASS";
    report.finished_at = new Date().toISOString();
  } finally {
    if (browser) await browser.close();
    if (server.httpServer) await new Promise((resolve) => server.httpServer.close(resolve));
  }
}

try {
  await run();
  console.log(JSON.stringify({
    verdict: report.verdict,
    assertions: report.assertions.length,
    screenshots: report.screenshots.length,
    games: Object.fromEntries(Object.entries(report.games).map(([id, g]) => [id, { status: g.state.status, metrics: g.metrics }]))
  }, null, 2));
  fs.writeFileSync(path.join(OUT_DIR, "qa-report.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  process.exit(0);
} catch (error) {
  report.verdict = "FAIL";
  report.error = error instanceof Error ? error.stack ?? error.message : String(error);
  report.finished_at = new Date().toISOString();
  fs.writeFileSync(path.join(OUT_DIR, "qa-report.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.error(report.error);
  process.exit(1);
}
