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
const ARGS = ["--use-gl=angle", "--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--enable-webgl", "--no-sandbox", "--disable-dev-shm-usage"];
const report = {
  schema_version: 1, kind: "APGGE_R6_GPU_PROFILE", loop_revision: "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION", captured_at: new Date().toISOString(),
  base_commit_audited: "5f90fddd561b590337a98416b5b993147fcf0fb6",
  hardware_profile: { requested_renderer: "ANGLE D3D11 hardware GPU", chrome_path: chromePath, launch_args: ARGS },
  webgl: null, games: {}, screenshots: [], external_requests: [], console_errors: [], page_errors: [],
  claim_scope: "TEST_ENV_ONLY_LOCAL_HARDWARE_GPU", formal_qualification: false, host_authenticity_verified: false,
  can_accept_mission: false, verdict: "FAIL"
};

async function snapshotMetrics(page, shotName) {
  const file = path.join(SHOTS, shotName);
  await page.screenshot({ path: file, type: "png" });
  const b64 = fs.readFileSync(file).toString("base64");
  const visual = await page.evaluate(async (imageBase64) => {
    const img = new Image(); img.src = `data:image/png;base64,${imageBase64}`; await img.decode();
    const w = 240, h = 150; const canvas = document.createElement("canvas"); canvas.width = w; canvas.height = h;
    const ctx = canvas.getContext("2d"); ctx.drawImage(img, 0, 0, w, h);
    const data = ctx.getImageData(0, 0, w, h).data; const colors = new Set();
    let sum = 0, sumSq = 0, edge = 0, satSum = 0, n = 0, bright = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4; const r = data[i], g = data[i+1], b = data[i+2];
      colors.add(((r >> 4) << 8) | ((g >> 4) << 4) | (b >> 4));
      const l = 0.2126*r + 0.7152*g + 0.0722*b; sum += l; sumSq += l*l; if (l > 190) bright++;
      const mx = Math.max(r,g,b), mn = Math.min(r,g,b); satSum += mx === 0 ? 0 : (mx - mn) / mx;
      n++;
      if (x + 1 < w) { const j = i + 4; const l2 = 0.2126*data[j] + 0.7152*data[j+1] + 0.0722*data[j+2]; edge += Math.abs(l - l2); }
      if (y + 1 < h) { const j = i + w*4; const l2 = 0.2126*data[j] + 0.7152*data[j+1] + 0.0722*data[j+2]; edge += Math.abs(l - l2); }
    }
    const mean = sum / n; const variance = Math.max(0, sumSq / n - mean * mean);
    return { distinct_colors_12bit: colors.size, mean_luma: +mean.toFixed(2), std_luma: +Math.sqrt(variance).toFixed(2),
      edge_energy: +(edge / n * 100).toFixed(2), saturation_mean: +(satSum / n).toFixed(3), bright_fraction: +(bright / n).toFixed(3) };
  }, b64);
  const rec = { name: shotName, path: path.relative(ROOT, file).replaceAll("\\", "/"), bytes: fs.statSync(file).size, sha256: null, visual };
  const crypto = await import("node:crypto");
  rec.sha256 = crypto.createHash("sha256").update(fs.readFileSync(file)).digest("hex");
  report.screenshots.push(rec);
  return rec;
}

async function frameStats(page, frames = 180) {
  return await page.evaluate((count) => new Promise((resolve) => {
    const times = []; let last = performance.now(); let n = 0;
    function step(now) {
      times.push(now - last); last = now; n++;
      if (n >= count) {
        const sorted = [...times].sort((a,b)=>a-b);
        const pct = (p) => sorted[Math.min(sorted.length-1, Math.floor(p * sorted.length))];
        const mean = times.reduce((a,b)=>a+b,0) / times.length;
        resolve({ frames: times.length, frame_ms_mean: +mean.toFixed(3), frame_ms_p50: +pct(0.5).toFixed(3),
          frame_ms_p95: +pct(0.95).toFixed(3), frame_ms_p99: +pct(0.99).toFixed(3),
          fps_p50: +(1000 / pct(0.5)).toFixed(2), fps_from_mean: +(1000 / mean).toFixed(2) });
      } else requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }), frames);
}

async function waitReady(page) {
  await page.waitForFunction(() => window.__APGGE__ && window.__APGGE__.ready === true, null, { timeout: 30000 });
  // Small settle window only; asset loading is awaited explicitly below.
  await page.waitForTimeout(250);
  try { await page.waitForFunction(() => !window.__APGGE__.getAssets || (window.__APGGE__.getAssets().loaded > 0), null, { timeout: 6000 }); } catch {}
}

async function run() {
  const server = await preview({ root: ROOT, preview: { host: "127.0.0.1", port: 4175, strictPort: true } });
  let browser;
  try {
    browser = await chromium.launch({ executablePath: chromePath, headless: true, args: ARGS });
    const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    const page = await context.newPage(); page.setDefaultTimeout(30000);
    page.on("pageerror", e => report.page_errors.push(String(e)));
    page.on("console", m => { if (m.type() === "error") report.console_errors.push(m.text()); });
    page.on("request", req => { const u = req.url(); if (!u.startsWith("http://127.0.0.1") && !u.startsWith("data:") && !u.startsWith("blob:")) report.external_requests.push(u); });

    const base = "http://127.0.0.1:4175";
    await page.goto(`${base}/index.html`, { waitUntil: "networkidle" });
    await waitReady(page);
    report.webgl = await page.evaluate(() => {
      const c = document.createElement("canvas"); const gl = c.getContext("webgl2") || c.getContext("webgl");
      const ext = gl && gl.getExtension("WEBGL_debug_renderer_info");
      const dbg = gl && gl.getExtension("WEBGL_debug_shaders");
      return { renderer: ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : null, vendor: ext ? gl.getParameter(ext.UNMASKED_VENDOR_WEBGL) : null, version: gl ? gl.getParameter(gl.VERSION) : null, shading_language: gl ? gl.getParameter(gl.SHADING_LANGUAGE_VERSION) : null };
    });
    const navStart = Date.now();
    const menuState = await page.evaluate(() => window.__APGGE__.getState());
    await snapshotMetrics(page, "01-menu.png");
    report.games.menu = { state: menuState, ready_ms_local: Date.now() - navStart, metrics: await page.evaluate(() => window.__APGGE__.getMetrics()) };

    for (const [id, shot] of [["breakwater", "02-breakwater.png"], ["windforge", "03-windforge.png"], ["holdout", "04-holdout.png"], ["sealed-holdout", "05-sealed-holdout.png"]]) {
      const t0 = Date.now();
      await page.goto(`${base}/${id}.html`, { waitUntil: "networkidle" });
      await waitReady(page);
      const readyMs = Date.now() - t0;
      const state = await page.evaluate(() => window.__APGGE__.getState());
      const metrics = await page.evaluate(() => window.__APGGE__.getMetrics());
      const assets = await page.evaluate(() => window.__APGGE__.getAssets ? window.__APGGE__.getAssets() : null);
      const pg = await page.evaluate(() => window.__APGGE__.getPgRuntime ? window.__APGGE__.getPgRuntime() : null);
      const frame = await frameStats(page);
      await snapshotMetrics(page, shot);
      report.games[id] = { ready_ms: readyMs, state_summary: { status: state.status, game: state.game ?? id }, metrics, assets, pg, frame };
    }

    const r = report.webgl?.renderer || "";
    if (!/NVIDIA|GTX|RTX|AMD|Radeon/i.test(r)) throw new Error(`Hardware GPU renderer not observed: ${r}`);
    if (report.page_errors.length || report.console_errors.length) throw new Error(`errors: page=${report.page_errors.length} console=${report.console_errors.length}`);
    if (report.external_requests.length) throw new Error(`external requests: ${report.external_requests.length}`);
    report.verdict = "PASS";
    report.completed_at = new Date().toISOString();
  } finally {
    if (browser) await browser.close();
    if (server.httpServer) await new Promise((res) => server.httpServer.close(res));
  }
}
try {
  await run();
  fs.writeFileSync(path.join(OUT, "gpu-profile.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.log(JSON.stringify({ verdict: report.verdict, renderer: report.webgl?.renderer, games: Object.fromEntries(Object.entries(report.games).filter(([k])=>k!=="menu").map(([k,v])=>[k,{frame:v.frame,metrics:{triangles:v.metrics?.triangles,calls:v.metrics?.calls},assets:v.assets,pg:v.pg}])) }, null, 2));
} catch (e) {
  report.verdict = "FAIL"; report.error = String(e?.stack || e);
  fs.writeFileSync(path.join(OUT, "gpu-profile.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
  console.error(report.error); process.exit(1);
}
