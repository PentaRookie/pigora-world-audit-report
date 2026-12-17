# 09. KIẾN TRÚC KỸ THUẬT (TECHNICAL ARCHITECTURE)

---

## 1. Luồng Dữ liệu Từ Thao tác Người chơi đến Database & Render

```mermaid
sequenceDiagram
  actor Player as Người chơi (Web / Mobile PWA / Capacitor)
  participant UI as React 19 UI + Three.js BarnCanvas
  participant API as Express 4 REST API + Zod + Auth
  participant Sim as simulation.ts & Game Services
  participant DB as SQLite WAL (un-in.db - 57 bảng)
  participant SSE as SSE Stream (/api/social/live-stream)

  Player->>UI: Chạm heo 3D / Bấm Cho Ăn / Lai Tạo / Thu Nông Sản
  UI->>UI: Phát Audio Synth + Raycast/Optimistic VFX (Chưa ghi DB)
  UI->>API: POST /api/... + Bearer JWT
  API->>API: Rate Limiter + Zod Schema Validation + requireAuth
  API->>Sim: Mở Atomic Transaction (runInTransaction)
  Sim->>DB: tickUserPigs() -> Cập nhật Đói/Sạch/Lớn (Cap 12h/24h)
  Sim->>DB: UPDATE có điều kiện (gold >= cost / changes === 1 chống race)
  Sim->>DB: Ghi kết quả + XP + Quests + Pass XP + PiggyBank + ActivityLog
  DB-->>Sim: Commit Transaction thành công
  alt Nếu sự kiện Hiếm / Khám phá Mới
    Sim->>SSE: Broadcast sự kiện tới các client đang kết nối
  end
  Sim-->>API: Trả về FarmStateResponse đầy đủ mới nhất
  API-->>UI: HTTP 200/201 JSON State
  UI->>UI: Đồng bộ State -> Cập nhật 3D Entities, Badges & Modals
```

---

## 2. Chi tiết Các Tầng Kỹ thuật

### 2.1. Frontend (`client/`)
- **Framework & Build:** React `19.0.0`, TypeScript, Vite `6.4.6`, Tailwind CSS `4.0.9`. Code splitting thành `react-vendor`, `three-addons`, `three-decoders-extra`, `icons`, và chunk riêng cho từng Modal (tổng bundle gọn, `BarnCanvas` ~`115.27 kB` uncompressed / `41.27 kB` gzip).
- **3D Rendering Pipeline (`graphicsEngine.ts`, `assetLoaders.ts`, `BarnCanvas.tsx`):**
  - `WebGLRenderer` với `ACESFilmicToneMapping`, `PCFSoftShadowMap`, tight shadow frustum tracking camera (`updateTightShadowFrustum`).
  - `AdaptiveFpsGovernor` tự điều chỉnh chất lượng render (`gpuTier`: `desktop-high` bật Bloom, `mobile-low` tắt Bloom để giữ FPS).
  - Pre-warm shader & WebGL context recovery (`bindWebGLContextRecovery`).
  - Bỏ hoàn toàn runtime `pixi.js` (chỉ còn sót khai báo trong `client/package.json`).
- **Asset & GLB/GLTF Pipeline:**
  - `DRACOLoader` tại `/draco/` (`draco_decoder.wasm` 192.42 KB, `draco_wasm_wrapper.js` 58.46 KB).
  - `KTX2Loader` tại `/basis/` (`basis_transcoder.wasm` 527.33 KB) phục vụ texture giải mã trực tiếp trên GPU cho 25 textured GLBs.
  - Tổng tài sản tĩnh: `client/public/models/*.glb` (9 file, `2.47 MB`), `outfits/*.glb` (53 file Draco, `8.19 MB`, max `216,964 B`), `world_v4/*.glb` (24 file, `19.14 MB`).
- **Audio & Save/Load:**
  - Audio (`client/src/audio.ts`): Hybrid Audio Engine 2.0 (hiện tại `manifest.json` trống, chạy synth).
  - Save/Load: **100% Server-authoritative**. Client chỉ lưu `JWT token` và lựa chọn UI cục bộ (như `mute`, `showPigNames`) trong `localStorage`; mọi tiến trình game đều tải từ `GET /api/farm`.

### 2.2. Backend (`server/`)
- **Server Runtime:** Node.js + Express `4.21.2` (`tsx`), TypeScript strict check (`tsc --noEmit`).
- **API Architecture:** `server/src/index.ts` mount **26 router files** với **129 route endpoints** (+ `/api/health`, `/privacy`, `/terms`, `/delete-account`).
  - Đầy đủ lớp bảo vệ: `securityHeadersMiddleware`, `express.json({ limit: '128kb' })`, `apiRateLimiter`, `authRateLimiter`, `uploadsSecurityHeaders`, kiểm tra ID đầu vào `isValidIdParam`, và bắt lỗi tập trung.
- **Auth & OAuth (`auth.ts`, `oauth.ts`):**
  - Password hashing chuẩn mạnh trong Node (`scrypt` + salt trong `auth.ts`), JWT ký bằng `JWT_SECRET`, Guest login nhanh, chặn đăng nhập tài khoản mẫu `NON_LOGINABLE_USERNAMES`.
  - OAuth Google / Facebook / Apple hỗ trợ flow đầy đủ và chế độ `devMode` fallback khi chưa cấu hình secret thật.
- **Realtime / Multiplayer:**
  - Không có WebSocket 2 chiều đồng bộ vị trí; chỉ có **SSE (Server-Sent Events)** 1 chiều tại `GET /api/social/live-stream` phát thông báo hiếm.
- **Telemetry & Admin (`routes/telemetry.ts`, `routes/admin.ts`):**
  - Ghi nhận lỗi client & FPS vào bảng `client_telemetry_events`.
  - API Admin (tạo/sửa species, recipe, upload SVG skin, broadcast thư toàn server, snapshot analytics hằng ngày).

### 2.3. Database (`node:sqlite` WAL — `server/data/un-in.db`)
- **Quy mô:** **57 bảng** SQLite bật chế độ `WAL` (`Write-Ahead Logging`), khóa ngoại & migration versioned (`schema_migrations`).
- **Chống gian lận & Race Condition:** Các giao dịch trừ Vàng/Kim Cương/Vật phẩm/Thu hoạch/Mở rương sử dụng `runInTransaction(db, ...)` + câu lệnh nguyên tử `WHERE ... AND gold >= ?` kiểm tra `changes === 1`. Đã vượt qua stress test 15x race condition song song cho Hatchery, Crop, Aqua và Sanctuary (chỉ `1` winner duy nhất).
- **Backup & Recovery:** Có cấu hình mẫu `deploy/litestream.yml` để replicate SQLite lên object storage, nhưng ở môi trường hiện tại chạy 1 file cục bộ `un-in.db`.

### 2.4. Hosting, Deployment & CI/CD
- **Hiện tại (Dev/Staging Live):** Chạy trực tiếp tiến trình Node (`PID 22972`, port `4000`) + `cloudflared` tunnel (`PID 9220`) trên máy Windows của dự án. **Không auto-deploy** khi commit Git.
- **Hạ tầng đích sẵn sàng (`deploy/`):** Có sẵn `Caddyfile`, `nginx.conf`, `systemd` service, script setup VPS Ubuntu, Litestream, và hướng dẫn deploy. Chưa kích hoạt vì đang chờ Chủ dự án cung cấp VPS & tên miền (`OWNER-L3-003`).
- **Mobile Build CI (`.github/workflows/`):** Đã cấu hình `ci-verify.yml`, `android-aab-build.yml`, `ios-ipa-build.yml` qua Capacitor (`com.pigoraworld.farm3d`).

### 2.5. Automated Testing (Mức độ phủ kiểm thử Rất Cao)
1. `npm run verify:all` (7 cổng, chạy lại lúc `18:28` 17/12/2026 trên Working Tree đều **PASS 100% trong `32.05s`**):
   - Gate 1: Server Typecheck (`tsc --noEmit`) — `2.08s`
   - Gate 2: Client Build (`tsc -b && vite build`) — `9.26s`
   - Gate 3: API Smoke Tests (`smoke-test.mjs`) — `2.52s`
   - Gate 4: Security, Race-Condition & Load Tests (`security-and-load-test.mjs`) — `10.08s`
   - Gate 5: Static 3D GLB & Draco Budget Check (55 GLBs verified, max outfit 216,964 B) — `0.06s`
   - Gate 6: Zone 3 Crop API & 15x Race Test (`raceWinners=1`) — `4.02s`
   - Gate 7: Zone 4 Aqua & Zone 5 Sanctuary API & 15x Race Tests (`raceWinners=1`) — `4.03s`
2. `npm run test:e2e`: **19/19 PASS** trên Chrome thực (`reports/phase2/2026-12-13_e2e_metrics.json`, chạy ngày 17/12/2026).
3. `node scripts/verify-multi-viewport-ui.mjs`: **23/23 PASS** across Desktop/Landscape/Portrait (chạy lại thành công ngày 17/12/2026 trong `task-27256`).
