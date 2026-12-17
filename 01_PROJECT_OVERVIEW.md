# 01. TỔNG QUAN DỰ ÁN PIGORA WORLD (PROJECT OVERVIEW)

> **Phạm vi kiểm toán:** L0 – Read-only Research & Audit phục vụ đánh giá và tái thiết kế Gameplay / Game Design Document (GDD).  
> **Đối tượng đọc:** ChatGPT – Independent Game Designer & Product Strategy Reviewer và Chủ dự án PIGORA WORLD.  
> **Trạng thái nguồn dữ liệu:** Kiểm tra trực tiếp mã nguồn tại `c:\Users\Admin\Downloads\SOURCE\SoucePigFarmGame` (nhánh `main`, commit `c23285d`), cộng với ghi nhận minh bạch **25 file đang sửa trong working tree (Wave 219 — `GAMEPLAY-L2-001`)** và tiến trình production đang chạy `PID 22972`.

---

## 1. Mục tiêu và Định hướng Hiện tại của PIGORA WORLD

1. **Định hướng ngắn–trung hạn (`Đã hoàn thành nền tảng & đang tối ưu Gameplay`):**
   - Xây dựng game mô phỏng nông trại nuôi heo 3D theo phong cách **Premium Cute Cartoon 3D** (*Concept A – Cozy Enchanted Farm*), kết hợp thu thập – lai tạo bộ sưu tập **66 loài heo** (7 bậc độ hiếm từ `Common` đến `Celestial`), trang trí chuồng 3D và tương tác hàng xóm nhẹ nhàng.
   - Đã hoàn tất chuyển đổi thương hiệu sang **PIGORA WORLD** (`appId: com.pigoraworld.farm3d` trong `client/capacitor.config.ts`).
2. **Định hướng dài hạn (`Đã duyệt Stage 3 / Đang triển khai Stage 4`):**
   - Chuyển từ game nuôi heo đơn lẻ sang **Hybrid Farming World đa lĩnh vực**: mở rộng bản đồ `72m × 56m` gồm 6 Zone (Main Farm, Animal Farm, Crop Farm, Aqua Farm, Collection Sanctuary, Expansion Territory) với trồng trọt, cây ăn quả, nhà kính, thủy sản và khu bảo tồn sinh vật quý hiếm (`client/src/game/worldV4Environment.ts`, `shared/crops.ts`, `shared/aqua.ts`, `shared/sanctuary.ts`).

---

## 2. Thể loại, Đối tượng Người chơi & Nền tảng Hỗ trợ

| Hạng mục | Chi tiết xác minh từ mã nguồn & tài liệu | Trạng thái |
| :--- | :--- | :--- |
| **Thể loại game** | Cozy 3D Creature-Collector Farming Sim (Nuôi heo + Lai tạo + Sưu tầm 66 loài + Trang trí nông trại + Mini-game + Mở rộng Trồng trọt/Thủy sản/Thánh địa) | `Đã hoàn thành và đang hoạt động` (Lõi heo); `Đang phát triển` (Đa lĩnh vực 3D) |
| **Đối tượng mục tiêu** | Casual / Mid-core Collector trên Mobile (ưu tiên Portrait 1 tay) & PC/Web; người chơi yêu thích sưu tầm sinh vật dễ thương, trang trí nông trại và mở khóa công thức hiếm | `Mới có thiết kế hoặc ý tưởng` / `UNKNOWN` *(chưa có dữ liệu user survey thực tế)* |
| **Web Desktop & Mobile Browser** | React SPA responsive 3 chế độ (`1280x720` Desktop, `844x390` Mobile Landscape, `390x844` Mobile Portrait Playable), kiểm chứng qua `scripts/verify-multi-viewport-ui.mjs` | `Đã hoàn thành và đang hoạt động` *(trên Chrome giả lập; thiết bị thật chưa test)* |
| **PWA (Progressive Web App)** | Service Worker `client/public/sw.js` (v85 theo `reports/phase2/2026-12-13_e2e_metrics.json` T13), manifest & icons | `Đã hoàn thành và đang hoạt động` |
| **Android / iOS Native App** | Đã cấu hình Capacitor (`client/capacitor.config.ts`) + GitHub Actions CI (`.github/workflows/android-aab-build.yml`, `.github/workflows/ios-ipa-build.yml`), nhưng chưa xuất bản lên Google Play / App Store và chưa kiểm thử trên máy iOS/Android vật lý | `Đang phát triển` (build pipeline sẵn sàng, QA thiết bị thật = `UNTESTED`) |

---

## 3. Công nghệ đang Sử dụng

| Tầng | Công nghệ & Phiên bản (`package.json`) | Vai trò thực tế |
| :--- | :--- | :--- |
| **Frontend UI** | React `19.0.0`, TypeScript `~5.8.2`, Tailwind CSS `4.0.9`, Lucide React `0.475.0`, Vite `6.2.0` (`6.4.6` resolved) | 51 component UI (`client/src/components/*.tsx`), lazy-load modal theo chunk |
| **3D Engine** | Three.js `0.187.0` (`WebGLRenderer`, `PCFSoftShadowMap`, `DRACOLoader`, `KTX2Loader` + BasisU transcoder, `EffectComposer`/Bloom trên desktop-high) | Dựng bản đồ Concept A (`worldV4Environment.ts`), 66 loài heo (`sculptedPig3d.ts`, `pigRenderer.ts`), 53 GLB trang phục, 24 GLB môi trường |
| **2D / Legacy Dep** | `pixi.js ^8.8.1` vẫn khai báo trong `client/package.json` | **Thừa / Không sử dụng**: `T09` xác nhận `0 pixi-*.js bundles` lúc build |
| **Audio** | Web Audio API procedural synth + manifest JSON (`client/src/audio.ts`, `client/public/audio/manifest.json`) | Hybrid Audio Engine 2.0; hiện `manifest.json` đang rỗng `{ "bgm": {}, "sfx": {} }`, chạy 100% âm thanh synth lập trình |
| **Backend API** | Node.js (v24.14.0 trên máy dev), Express `4.21.2`, Zod `3.24.2`, `jsonwebtoken ^9.0.9`, Multer `1.4.5-lts.2`, `tsx` | 26 router files với **129 route endpoints** (+ `/api/health`), validation Zod, rate-limiter, SSE live stream |
| **Database** | SQLite tích hợp Node (`node:sqlite`, WAL mode, `server/data/un-in.db`) | **57 bảng** (`CREATE TABLE IF NOT EXISTS`), transaction nguyên tử (`runInTransaction`), migration versioned |
| **Đóng gói Mobile** | Capacitor (`@capacitor/core`, `@capacitor/cli`, `@capacitor/android`, `@capacitor/ios` trong `client/package.json`) | Cấu hình sẵn trong `client/capacitor.config.ts` |
| **Tối ưu Asset 3D** | glTF 2.0 + Draco (`client/public/draco/`) + KTX2/BasisU (`client/public/basis/`) | Giảm dung lượng 53 outfit GLBs (`max 216,964 B`), Golden Azure Dragon V5.2 (`664,532 B` / `0.63 MiB`) |
| **Hosting / Infra** | Scripts triển khai VPS trong `deploy/` (`Caddyfile`, `nginx.conf`, `systemd`, `litestream.yml`); hiện tại chạy local port `4000` + Cloudflare Tunnel (`cloudflared`) | Chưa deploy lên VPS thương mại chính thức (`PD-003`) |

---

## 4. Kiến trúc Tổng thể Client – Server – Database

```mermaid
flowchart TB
  subgraph Client["Frontend SPA (React 19 + Vite + Three.js WebGL2 + PWA/Capacitor)"]
    UI["HUD & 35+ Feature Modals<br/>(Desktop / Mobile Portrait / Landscape)"]
    Canvas["BarnCanvas.tsx<br/>(Three.js Scene + Raycaster + AdaptiveFpsGovernor)"]
    World["worldV4Environment.ts<br/>(72m x 56m, 9x7 Chunks, P0/P1/P2 + 24 GLB)"]
    Pigs["pigRenderer.ts + sculptedPig3d.ts<br/>(53 Outfit GLB Draco + Dragon V5.2 + 66 SVG)"]
    Audio["audio.ts (Web Audio Synth + Manifest v2.0)"]
    ApiClient["client/src/api.ts (REST + Bearer JWT + SSE Client)"]
    UI --> ApiClient
    Canvas --> World
    Canvas --> Pigs
    UI --> Canvas
    UI --> Audio
  end

  subgraph Edge["Edge / Transport"]
    HTTP["Express Static SPA + /api/* + /uploads/* + /draco/* + /basis/*"]
    SSE["SSE EventStream (/api/social/live-stream)"]
    Tunnel["Local Port 4000 + cloudflared Tunnel (Tạm thời)"]
  end

  subgraph Server["Backend (Node.js + Express 4 + Zod)"]
    Auth["auth.ts + oauth.ts (JWT + Guest + Google/FB/Apple Dev/Prod)"]
    Sim["simulation.ts (Offline Tick 12h Cap, Growth, Decay, Breeding RNG)"]
    Routers["26 Route Modules / 129 Endpoints<br/>(game, crops, aqua, sanctuary, liveops, social, guilds, butler, hatchery...)"]
    Pay["payments.ts (VNPay / MoMo / Stripe Sandbox Webhook)"]
    Admin["admin.ts (Species/Recipes/Upload Skin/Broadcast/Analytics)"]
  end

  subgraph DB["Database & Storage"]
    SQLite[("SQLite WAL: un-in.db<br/>57 Bảng (users, user_pigs, user_eggs, crop_plots, aqua_pools, sanctuary_slots...)")]
    Files["Static & Skins<br/>server/uploads/skins/ (66 HD SVG)<br/>client/public/models/ (9+53+24 GLB)"]
  end

  ApiClient <-->|"HTTPS / JSON"| Tunnel --> HTTP
  Tunnel --> SSE
  HTTP --> Auth
  HTTP --> Routers
  HTTP --> Pay
  HTTP --> Admin
  Routers --> Sim
  Auth --> SQLite
  Sim --> SQLite
  Routers --> SQLite
  Pay --> SQLite
  HTTP --> Files
```

---

## 5. Các Module Chính của Dự án

- **Client (`client/src/`):**
  - `App.tsx`: Điều phối toàn bộ vòng đời đăng nhập, farm state, HUD chính (Desktop/Mobile Portrait & Landscape), Zone camera switcher, quick-ready badges, onboarding tracker, audio mute, quick menu & 35+ modal lazy-loaded.
  - `components/BarnCanvas.tsx`: Lõi render Three.js, ánh sáng golden-hour 3 điểm, pointer/touch pan-zoom, raycasting chạm vào heo / trạm 3D / Lucky Drop Táo Vàng, hiển thị tên heo & popup trạng thái.
  - `game/`: 10 module (`worldV4Environment.ts`, `sculptedPig3d.ts`, `pigRenderer.ts`, `butler3d.ts`, `barn3dThemes.ts`, `graphicsEngine.ts`, `assetLoaders.ts`, `pigNames.ts`, `vfx.ts`, `worldEnvironment.ts` [legacy]).
  - `components/`: 51 component TSX (Shop, Breeding, Hatchery, HeoDex, Wardrobe, Social, Guilds, Crops, Aqua, Sanctuary, BarnStations, Butler, PiggyPass, Gacha, Event, Bounty, DailyQuest, Checkin, Achievements, PhotoBooth, AppleCatchMiniGame, Store, Account, QuickGuide, OnboardingWidget, LiveStreamTicker, Admin...).
- **Shared (`shared/`):**
  - 20 file hợp đồng TypeScript & hằng số kinh tế/gameplay dùng chung giữa Client và Server (`types.ts`, `retention.ts`, `cosmetics.ts`, `liveops.ts`, `events.ts`, `crops.ts`, `aqua.ts`, `sanctuary.ts`, `stations.ts`, `butler.ts`, `hatchery.ts`, `bounty.ts`, `guilds.ts`, `minigames.ts`, `fashion.ts`, `achievements.ts`, `onboarding.ts`, `gemPerks.ts`, `items.ts`, `payments.ts`).
- **Server (`server/src/`):**
  - `index.ts`: Khởi tạo schema, chạy migrations & seed, mount 26 routers, rate limiter, security headers, phục vụ `/uploads`, `/draco`, `/basis`, SPA fallback.
  - Logic lõi (`simulation.ts`, `retention.ts`, `liveops.ts`, `butler.ts`, `crops.ts`, `aqua.ts`, `sanctuary.ts`, `stations.ts`, `hatchery.ts`, `fashion.ts`, `guilds.ts`, `events.ts`, `bounty.ts`, `achievements.ts`, `onboarding.ts`, `minigames.ts`, `payments.ts`, `oauth.ts`, `community.ts`, `mail.ts`, `gemPerks.ts`, `guestbook.ts`, `activityLog.ts`, `admin.ts`, `migrations.ts`, `seed.ts`, `security.ts`).

---

## 6. Trạng thái Phát triển Hiện tại (Tách bạch 3 Trạng thái Thực tế)

| Lớp trạng thái | Mốc / Commit | Nội dung thực tế |
| :--- | :--- | :--- |
| **1. Git Committed Baseline** | `main` @ `c23285d` (2026-12-17) | Hoàn tất Wave 218: Concept A 6-Zone 3D world, 66 loài + 60 công thức, Portrait `390x844`, Stage 4 Backend + Modal (Crops/Aqua/Sanctuary), Quick-Ready Badges, Hybrid Audio Engine 2.0, KTX2/BasisU, `verify:all` 7/7 + `test:e2e` 19/19 PASS. |
| **2. Uncommitted Working Tree (`Đang phát triển — Chưa commit & Chưa deploy`)** | 25 file đang sửa (Wave 219 `GAMEPLAY-L2-001`) | Tiến hóa 3D 3 bậc cho Máng/Bồn/Ổ Ấp + UI `BarnStationsModal` cho Portrait; đại tu Heo Quản Gia (3 ngày dùng thử miễn phí, bỏ quảng cáo 15 phút HTTP 410, +15% tỷ lệ ra giống hiếm, +20% vàng thu hoạch Crop/Aqua/Táo Vàng, mô hình sculpted 3D + bảng tên 512x144); toggle `showPigNames`; showroom `GM • Gamemaster` giới hạn Top 20 (`10 Celestial + 10 Mythic`); pacing khởi đầu mới (`hunger=52`, `hygiene=40`, Táo Vàng Lucky Drop). Vừa pass `verify:all` 7/7 (`32.05s`) và `verify-multi-viewport-ui` (`23/23 PASS`) lúc `18:29` ngày 17/12/2026. |
| **3. Live Production đang chạy** | `PID 22972` (Node, start `2026-12-13 11:04`) + `PID 9220` (`cloudflared`, start `2026-12-11`) | Đang phục vụ `http://127.0.0.1:4000/api/health` HTTP 200 (`pigora-world-server v1.0.0-pigora`), **chưa restart** để nạp các commit gần nhất cũng như chưa có Wave 219. |

---

## 7. Tổng hợp Tính năng Đã hoàn thành vs Còn thiếu vs Vấn đề Kỹ thuật

### 7.1. Tính năng Đã hoàn thành (`Đã hoàn thành và đang hoạt động` ở bản repo `c23285d` + Wave 219)
- Tài khoản: Đăng ký, Đăng nhập, Chơi ngay (Guest), liên kết/đăng nhập OAuth (dev/mock khi chưa cấu hình secret thật), Đổi tên hiển thị, Xóa tài khoản, Pháp lý (`/privacy`, `/terms`, `/delete-account`).
- Vòng lặp nuôi heo 3D: Mua heo, Cho ăn (3 loại item), Tắm rửa (2 loại xà phòng + cơ chế hồi cân nặng), Nựng & Petting Fever (5-tap), Hũ Heo Đất (Piggy Bank), Thu Quà Cảm Ơn thụ động, Đổi tên & Bán heo lẻ / bán hàng loạt, Đổi khung cảnh (Barn Themes) & Trang trí (Props) & Phụ kiện/Aura.
- Lai tạo & Sưu tầm: 66 loài (7 độ hiếm), 60 công thức lai + fallback theo độ hiếm, Thuốc Đột Biến (`catalyst_mutation`), Ổ Ấp Trứng (`Hatchery`) với rút ngắn bằng quảng cáo mock, Sổ Tay `HeoDex`, `BreedingBounty` tuần, `PigPreview3DModal`, `PhotoBoothModal`.
- Hệ thống Giữ chân & LiveOps: Nhiệm vụ Tân Thủ (12 bước), Điểm danh 7 ngày, Nhiệm vụ Ngày (5 nhiệm vụ + 2 rương), Thành Tựu (12 mốc), Piggy Pass Mùa 1 (25 bậc + Nhiệm vụ Tuần), Gacha Fair Pity 10/50 (2 Banner + Đổi Token), Helper Pass 30 ngày, Sự kiện Trăng Rằm & Tết (đổi thưởng + Global Co-op 3 mốc), Mini-game Hứng Táo & Mochi (`3` lượt free + `2` lượt QC/ngày).
- Xã hội bất đồng bộ: Thăm nông trại người khác (read-only), Tặng tim / Cho ăn / Tắm hộ + Tình Bạn 3 cấp + Quà Tri Kỷ, Lai Ké (mượn giống + chia 30% phí qua Hòm Thư), Sổ Lưu Bút, Thi Thời Trang Tuần, Skin Showcase Vote, Bang Hội (tạo/gia nhập/góp vàng/quà tuần), Hòm Thư (`Mail`), Nhật ký hoạt động (`ActivityLog`), Live Stream Ticker SSE, Giới thiệu bạn bè & Chia sẻ nhận Kim Cương.
- Mở rộng Stage 4 (Backend + Modal): Trạm Chuồng 3D (Máng/Bồn/Ổ Lv.1–5), Zone 3 Trồng trọt (`6` ô đất, `4` loại cây), Zone 4 Thủy sản (`4` hồ, `4` loài thủy sản), Zone 5 Thánh Địa Trưng Bày (`4` bục nhận tribute mỗi `4` giờ).

### 7.2. Tính năng Còn thiếu (`Chưa triển khai` / `NOT IMPLEMENTED`)
1. **Tương tác 3D trực tiếp tại Zone 3, Zone 4, Zone 5:** Trồng cây, tưới nước, thả cá, cho cá ăn và đặt heo lên bục Thánh địa mới chỉ thực hiện qua Modal; cảnh quan 3D ở các khu này chưa thay đổi trạng thái theo cây/cá thực tế của người chơi (trừ khu vực chung của thế giới & Golden Azure Dragon mẫu ở Celestial Realm nếu chưa bind động theo slot).
2. **Thanh toán tiền thật & Quảng cáo thật:** VNPay/MoMo/Stripe chạy ở `sandboxMode` (chưa có merchant keys production); các nút "Xem quảng cáo" (`Hatchery`, `AppleCatch`) dùng timer/API giả lập, chưa tích hợp SDK AdMob / Unity Ads.
3. **OAuth Production & VPS chính thức:** Google/Facebook/Apple OAuth chạy Dev Callback hoặc chờ cấu hình secret; chưa deploy lên VPS + tên miền riêng (`OWNER-L3-003`).
4. **Âm nhạc & SFX chất lượng thương mại:** `client/public/audio/manifest.json` trống, thiếu file `.mp3/.ogg` thực tế.
5. **Thương mại P2P & Vòng lặp chế biến nông sản:** Chưa có Kho lưu trữ có giới hạn (`Warehouse`), Nhà bếp/Xưởng chế biến (`Processing`), Đơn hàng NPC / Chợ giao dịch người chơi, Kết bạn 2 chiều / Chat.
6. **Hướng dẫn tân thủ tương tác trực tiếp (Guided Spotlight):** Hiện `QuickGuideModal` và `OnboardingWidget` chỉ dừng ở bảng chữ liệt kê/theo dõi tiến độ, chưa spotlight khoanh vùng thẳng vào nút/vị trí tính năng trên màn hình.

### 7.3. Các Vấn đề Kỹ thuật Lớn Đang Tồn tại
1. **Độ lệch phiên bản Production (`PID 22972`) vs Repo (`c23285d`) vs Working Tree (Wave 219):** Người dùng truy cập bản production cũ (từ 13/12) không thấy các sửa lỗi/cải tiến mới nhất ở repo, gây sai lệch khi playtest.
2. **Chưa kiểm thử trên thiết bị di động thật (`UNTESTED`):** Chỉ kiểm tra giả lập Chrome (`T14`, `verify-multi-viewport-ui`); rủi ro hiệu năng WebGL (`2.25M triangles`, `150–186 textures`, `~434MB JS heap` ở 40 heo trên desktop) trên iPhone/Android tầm trung chưa được đo thực tế.
3. **Kiến trúc Single-Node SQLite:** Đang chạy 1 file `un-in.db` + một số state in-memory (`luckyDropCooldownMap` trong `server/src/routes/game.ts`), không scale ngang multi-instance được nếu chưa tách Redis/DB hoặc giữ sticky single-node.
4. **Tài liệu thiết kế cũ bị lệch mã nguồn:** Các file như `docs/GAME_DESIGN_DOCUMENT.md`, `docs/PROJECT_STATUS.md`, `docs/QA_REPORT.md` vẫn còn thông tin cũ (nhắc Skin Studio đã bỏ, thiếu Portrait/Stage 4/Audio 2.0).
