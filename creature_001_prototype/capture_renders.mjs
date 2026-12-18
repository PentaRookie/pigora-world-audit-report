#!/usr/bin/env node
// Isolated HTTP server + Playwright headless Chrome 3D screenshot capture for CREATURE-001
// Strictly READ-ONLY on production game/DB/assets. Shuts down immediately after capturing 4 PNGs.

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire('c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/package.json');
const { chromium } = require('playwright-core');

const REPO_ROOT = 'c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame';
const PROTO_DIR = path.join(REPO_ROOT, 'docs/game_audit/creature_001/prototype');
const RENDERS_DIR = path.join(PROTO_DIR, 'renders');
const ARTIFACT_DIR = 'C:/Users/Admin/.gemini/antigravity/brain/3e780306-daad-4c2f-bc46-917adf82d202';
fs.mkdirSync(RENDERS_DIR, { recursive: true });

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
  if (clean === '/' || clean === '/index.html') return path.join(PROTO_DIR, 'index.html');
  if (clean.startsWith('/vendor/three/')) return path.join(REPO_ROOT, 'client/node_modules/three', clean.slice('/vendor/three/'.length));
  if (clean.startsWith('/draco/')) return path.join(REPO_ROOT, 'client/public/draco', clean.slice('/draco/'.length));
  if (clean.startsWith('/basis/')) return path.join(REPO_ROOT, 'client/public/basis', clean.slice('/basis/'.length));
  if (clean.startsWith('/prod-models/')) return path.join(REPO_ROOT, 'client/public/models', clean.slice('/prod-models/'.length));
  return path.join(PROTO_DIR, clean.replace(/^\/+/, ''));
}

const server = http.createServer((req, res) => {
  const filePath = resolveSafePath(req.url || '/');
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    res.writeHead(404);
    res.end('Not found');
    return;
  }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
  fs.createReadStream(filePath).pipe(res);
});

await new Promise((resolve) => server.listen(4199, '127.0.0.1', resolve));
console.log('Prototype viewer HTTP server listening on http://127.0.0.1:4199');

const chromeExe = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const browser = await chromium.launch({
  executablePath: chromeExe,
  headless: true,
  args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist']
});

const consoleErrors = [];
const pageErrors = [];

const shots = [
  { view: 'grid20', file: 'proto_01_20creatures_grid.png', width: 1600, height: 1060 },
  { view: 'parents_offspring', file: 'proto_02_same_parents_offspring.png', width: 1680, height: 760 },
  { view: 'skin_forms', file: 'proto_03_skin_and_forms_proof.png', width: 1560, height: 720 },
  { view: 'profile_ui', file: 'proto_04_creature_profile_ui.png', width: 1440, height: 860 }
];

try {
  for (const s of shots) {
    const page = await browser.newPage({ viewport: { width: s.width, height: s.height } });
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(`${s.view}: ${msg.text()}`);
    });
    page.on('pageerror', (err) => pageErrors.push(`${s.view}: ${err.message}`));

    await page.goto(`http://127.0.0.1:4199/index.html?view=${s.view}`, { waitUntil: 'networkidle' });
    await page.waitForFunction(() => window.__RENDER_READY__ === true, null, { timeout: 30000 });
    await page.waitForTimeout(300);

    const outPath = path.join(RENDERS_DIR, s.file);
    await page.screenshot({ path: outPath, fullPage: true });
    fs.copyFileSync(outPath, path.join(ARTIFACT_DIR, s.file));
    const size = fs.statSync(outPath).size;
    console.log(`Captured ${s.file} (${size} B)`);
    await page.close();
  }
} finally {
  await browser.close();
  server.close();
}

console.log(`CAPTURE_COMPLETE | consoleErrors=${consoleErrors.length} | pageErrors=${pageErrors.length}`);
if (consoleErrors.length > 0 || pageErrors.length > 0) {
  console.error('Errors:', { consoleErrors, pageErrors });
  process.exit(1);
}
