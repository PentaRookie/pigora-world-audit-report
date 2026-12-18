#!/usr/bin/env node
// CREATURE-002 Phase 2: Isolated Viewer Server, Evidence Capture, Video Recorder & Benchmark Suite
// Strictly READ-ONLY on production server, DB, and approved assets.

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire('c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/package.json');
const { chromium } = require('playwright-core');

const REPO_ROOT = 'c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame';
const PROTO_DIR = path.join(REPO_ROOT, 'docs/game_audit/CREATURE_002_TECHNICAL_ART_PHASE2/prototype');
const C1_PARTS_DIR = path.join(REPO_ROOT, 'docs/game_audit/creature_001/prototype/assets/parts');
const RENDERS_DIR = path.join(PROTO_DIR, 'renders');
const DATA_DIR = path.join(PROTO_DIR, 'data');
const ARTIFACT_DIR = 'C:/Users/Admin/.gemini/antigravity/brain/3e780306-daad-4c2f-bc46-917adf82d202';

fs.mkdirSync(RENDERS_DIR, { recursive: true });
fs.mkdirSync(DATA_DIR, { recursive: true });

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.glb': 'model/gltf-binary',
  '.wasm': 'application/wasm',
  '.png': 'image/png'
};

function resolveSafePath(urlPath) {
  const clean = decodeURIComponent(urlPath.split('?')[0]);
  if (clean === '/' || clean === '/viewer.html') return path.join(PROTO_DIR, 'src/viewer.html');
  if (clean.startsWith('/vendor/three/')) return path.join(REPO_ROOT, 'client/node_modules/three', clean.slice('/vendor/three/'.length));
  if (clean.startsWith('/draco/')) return path.join(REPO_ROOT, 'client/public/draco', clean.slice('/draco/'.length));
  if (clean.startsWith('/basis/')) return path.join(REPO_ROOT, 'client/public/basis', clean.slice('/basis/'.length));
  if (clean.startsWith('/creature1-parts/')) return path.join(C1_PARTS_DIR, clean.slice('/creature1-parts/'.length));
  return path.join(PROTO_DIR, clean.replace(/^\/+/, ''));
}

const server = http.createServer((req, res) => {
  const cleanUrl = (req.url || '/').split('?')[0];
  if (cleanUrl === '/favicon.ico') {
    res.writeHead(204);
    res.end();
    return;
  }
  const filePath = resolveSafePath(req.url || '/');
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    res.writeHead(404);
    res.end(`Not found: ${req.url}`);
    return;
  }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
  fs.createReadStream(filePath).pipe(res);
});

await new Promise((resolve) => server.listen(4198, '127.0.0.1', resolve));
console.log('CREATURE-002 viewer server listening on http://127.0.0.1:4198');

const chromeExe = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const consoleErrors = [];
const pageErrors = [];

const staticShots = [
  { view: 'hero_turnaround',   file: 'p2_01_hero_turnaround.png',     width: 1480, height: 820 },
  { view: 'before_after',      file: 'p2_02_before_after.png',        width: 1420, height: 640 },
  { view: 'parts_showcase',    file: 'p2_03_parts_showcase.png',      width: 1560, height: 860 },
  { view: 'rig_animations',    file: 'p2_04_rig_animations_sheet.png', width: 1620, height: 660, saveClearance: true },
  { view: 'required_hybrid',   file: 'p2_06_required_hybrid.png',     width: 1480, height: 820 },
  { view: 'offspring_pairs_1', file: 'p2_07_offspring_pairs_1_5.png', width: 1660, height: 1320 },
  { view: 'offspring_pairs_2', file: 'p2_08_offspring_pairs_6_10.png', width: 1660, height: 1320 }
];

// Prefer hardware GPU D3D11 first so Desktop vs Mobile/Software checks are real; fallback cleanly if needed
const browser = await chromium.launch({
  executablePath: chromeExe,
  headless: true,
  args: ['--enable-webgl', '--ignore-gpu-blocklist', '--use-gl=angle', '--use-angle=d3d11']
});

try {
  // 1. Capture high-res PNG renders & animation clearance audit
  for (const s of staticShots) {
    const page = await browser.newPage({ viewport: { width: s.width, height: s.height }, deviceScaleFactor: 1 });
    page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(`${s.view}: ${m.text()}`); });
    page.on('pageerror', (e) => pageErrors.push(`${s.view}: ${e.message}`));

    await page.goto(`http://127.0.0.1:4198/viewer.html?view=${s.view}`, { waitUntil: 'networkidle' });
    await page.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 30000 });
    await page.waitForTimeout(250);

    if (s.saveClearance) {
      const clearance = await page.evaluate(() => window.__CLEARANCE_REPORT__);
      fs.writeFileSync(path.join(DATA_DIR, 'animation_clearance_report.json'), JSON.stringify(clearance, null, 2), 'utf8');
      console.log(`Clearance checks: ${clearance.summary.passed}/${clearance.summary.totalChecks} PASS`);
    }

    const outPath = path.join(RENDERS_DIR, s.file);
    await page.screenshot({ path: outPath, fullPage: true });
    fs.copyFileSync(outPath, path.join(ARTIFACT_DIR, s.file));
    console.log(`Captured ${s.file} (${fs.statSync(outPath).size} B)`);
    await page.close();
  }

  // 2. Record live Shared Rig 10-Animation Video across all 5 Configs (.webm)
  const vidTmpDir = path.join(RENDERS_DIR, '_vidtmp');
  fs.mkdirSync(vidTmpDir, { recursive: true });
  const vidCtx = await browser.newContext({
    viewport: { width: 1280, height: 720 },
    recordVideo: { dir: vidTmpDir, size: { width: 1280, height: 720 } }
  });
  const vPage = await vidCtx.newPage();
  vPage.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(`anim_video: ${m.text()}`); });
  vPage.on('pageerror', (e) => pageErrors.push(`anim_video: ${e.message}`));
  await vPage.goto('http://127.0.0.1:4198/viewer.html?view=anim_video', { waitUntil: 'networkidle' });
  await vPage.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 30000 });
  await vPage.waitForFunction(() => window.__VIDEO_DONE__ === true, null, { timeout: 25000 });
  await vPage.waitForTimeout(400);
  const rawVidPath = await vPage.video().path();
  await vidCtx.close();
  const finalVidPath = path.join(RENDERS_DIR, 'p2_05_shared_rig_animations_live.webm');
  if (fs.existsSync(finalVidPath)) fs.unlinkSync(finalVidPath);
  fs.renameSync(rawVidPath, finalVidPath);
  fs.rmSync(vidTmpDir, { recursive: true, force: true });
  console.log(`Recorded live video p2_05_shared_rig_animations_live.webm (${fs.statSync(finalVidPath).size} B)`);

  // 3. Benchmark Suite: 1, 10, 20, 40 Creatures x (UNMERGED vs OPTIMIZED) across Desktop & Mobile 4x CPU Throttle
  const counts = [1, 10, 20, 40];
  const modes = ['unmerged', 'optimized'];
  const desktopResults = [];
  const mobileResults = [];

  // 3A. Desktop Profile (1280x720, DPR 1, Full CPU)
  for (const mode of modes) {
    for (const count of counts) {
      const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
      page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(`bench_desk_${mode}_${count}: ${m.text()}`); });
      page.on('pageerror', (e) => pageErrors.push(`bench_desk_${mode}_${count}: ${e.message}`));
      await page.goto(`http://127.0.0.1:4198/viewer.html?view=benchmark&count=${count}&mode=${mode}`, { waitUntil: 'networkidle' });
      await page.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 45000 });
      const res = await page.evaluate(() => window.__BENCH_RESULT__);
      res.profile = 'Desktop_1280x720_DPR1';
      desktopResults.push(res);
      if (count === 40 && mode === 'optimized') {
        const bPng = path.join(RENDERS_DIR, 'p2_09_benchmark_40_optimized.png');
        await page.screenshot({ path: bPng });
        fs.copyFileSync(bPng, path.join(ARTIFACT_DIR, 'p2_09_benchmark_40_optimized.png'));
      }
      if (count === 40 && mode === 'unmerged') {
        const bPng = path.join(RENDERS_DIR, 'p2_10_benchmark_40_unmerged.png');
        await page.screenshot({ path: bPng });
        fs.copyFileSync(bPng, path.join(ARTIFACT_DIR, 'p2_10_benchmark_40_unmerged.png'));
      }
      console.log(`[Desktop] ${mode.padEnd(9)} n=${String(count).padStart(2)} | fps=${res.avgFps} | dc=${res.avgDrawCalls} | tris=${res.triangles} | heap=${res.jsHeapMB}MB | anim=${res.avgAnimUpdateMs}ms`);
      await page.close();
    }
  }

  // 3B. Mobile Mid-Tier Profile (390x844, DPR 2, CDP 4x CPU Throttle)
  for (const mode of modes) {
    for (const count of counts) {
      const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
      const page = await ctx.newPage();
      const cdp = await ctx.newCDPSession(page);
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(`bench_mob_${mode}_${count}: ${m.text()}`); });
      page.on('pageerror', (e) => pageErrors.push(`bench_mob_${mode}_${count}: ${e.message}`));
      await page.goto(`http://127.0.0.1:4198/viewer.html?view=benchmark&count=${count}&mode=${mode}`, { waitUntil: 'networkidle' });
      await page.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 60000 });
      const res = await page.evaluate(() => window.__BENCH_RESULT__);
      res.profile = 'Mobile_390x844_DPR2_CPU4x';
      mobileResults.push(res);
      console.log(`[Mobile 4x] ${mode.padEnd(9)} n=${String(count).padStart(2)} | fps=${res.avgFps} | dc=${res.avgDrawCalls} | tris=${res.triangles} | heap=${res.jsHeapMB}MB | anim=${res.avgAnimUpdateMs}ms`);
      await ctx.close();
    }
  }

  const benchSummary = {
    generatedAt: new Date().toISOString(),
    environment: {
      cpu: 'Intel Core i5-14400F',
      ramGB: 15.8,
      hostGpu: 'NVIDIA GeForce RTX 3070',
      chromeExecutable: chromeExe,
      threeVersion: '0.187.0',
      note: 'Mobile profile simulates 390x844 DPR=2 viewport + CDP 4x CPU throttle; GPU rasterizer stays host desktop GPU unless SwiftShader is forced.'
    },
    desktopResults,
    mobileResults
  };
  fs.writeFileSync(path.join(DATA_DIR, 'benchmark_results.json'), JSON.stringify(benchSummary, null, 2), 'utf8');
} finally {
  await browser.close();
  server.close();
}

// 4. Optional SwiftShader Weak-GPU Stress Check (count=10 & count=40) to observe software rasterizer limits
const swBrowser = await chromium.launch({
  executablePath: chromeExe,
  headless: true,
  args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist']
});
const server2 = http.createServer((req, res) => {
  const filePath = resolveSafePath(req.url || '/');
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    res.writeHead(404);
    res.end('Not found');
    return;
  }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(filePath).toLowerCase()] || 'application/octet-stream' });
  fs.createReadStream(filePath).pipe(res);
});
await new Promise((resolve) => server2.listen(4198, '127.0.0.1', resolve));

try {
  const swiftResults = [];
  for (const mode of ['unmerged', 'optimized']) {
    for (const count of [10, 40]) {
      const page = await swBrowser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
      await page.goto(`http://127.0.0.1:4198/viewer.html?view=benchmark&count=${count}&mode=${mode}`, { waitUntil: 'networkidle' });
      await page.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 60000 });
      const res = await page.evaluate(() => window.__BENCH_RESULT__);
      res.profile = 'WeakGPU_SwiftShader_390x844_DPR2';
      swiftResults.push(res);
      console.log(`[SwiftShader] ${mode.padEnd(9)} n=${String(count).padStart(2)} | fps=${res.avgFps} | dc=${res.avgDrawCalls} | tris=${res.triangles} | anim=${res.avgAnimUpdateMs}ms`);
      await page.close();
    }
  }
  const existing = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'benchmark_results.json'), 'utf8'));
  existing.swiftShaderReference = swiftResults;
  fs.writeFileSync(path.join(DATA_DIR, 'benchmark_results.json'), JSON.stringify(existing, null, 2), 'utf8');
} finally {
  await swBrowser.close();
  server2.close();
}

console.log(`ALL_CAPTURES_DONE | consoleErrors=${consoleErrors.length} | pageErrors=${pageErrors.length}`);
if (consoleErrors.length || pageErrors.length) {
  console.error({ consoleErrors, pageErrors });
  process.exit(1);
}
