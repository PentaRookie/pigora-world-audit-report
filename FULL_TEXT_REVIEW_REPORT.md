# PIGORA WORLD — BÁO CÁO KIỂM TOÁN & ĐÁNH GIÁ GAMEPLAY TOÀN DIỆN (BẢN TEXT CHI TIẾT)

> **Loại tài liệu:** Báo cáo đọc trực tiếp dạng văn bản (Text-Only Master Review — Không hình ảnh).  
> **Mức độ kiểm toán:** `L0 – Read-only Research & Audit` (Chủ động trích xuất và đối chiếu trực tiếp từ mã nguồn, cấu hình kinh tế, schema DB và báo cáo benchmark; không sửa đổi source code, DB, cấu hình hay production).  
> **Mục đích:** Cung cấp bức tranh sự thật 100% về mọi hệ thống hiện có, các điểm mạnh, lỗ hổng kinh tế/gameplay/UX, công nghệ, và dữ liệu gốc để Chủ dự án đọc chi tiết và làm đầu vào thiết kế lại Gameplay / GDD 2.0.

---

## MỤC LỤC NHANH

- **Phần I:** Metadata Kiểm Toán & Tách Bạch 3 Trạng Thái Hệ Thống
- **Phần II:** Tổng Quan Dự Án, Công Nghệ & Kiến Trúc Client–Server–Database
- **Phần III:** Kiểm Kê Chi Tiết Toàn Bộ 8 Phân Hệ Gameplay
- **Phần IV:** Phân Tích Chiều Sâu Vòng Lặp Gameplay (5–15 Phút / 1 Ngày / 7–30 Ngày)
- **Phần V:** Kiểm Toán Toàn Bộ Nền Kinh Tế Game (Số Liệu Gốc Đầy Đủ)
- **Phần VI:** Hệ Thống Tiến Trình & Giữ Chân Người Chơi (D1 / D7 / D30)
- **Phần VII:** Tương Tác Xã Hội (Đã Triển Khai vs Chưa Triển Khai)
- **Phần VIII:** Phân Tích Chi Tiết Bản Đồ 6 Zone (`72m x 56m`)
- **Phần IX:** Mỹ Thuật 3D, UI/UX, Âm Thanh & Benchmark Hiệu Năng WebGL
- **Phần X:** Danh Mục 15 Lỗi, Điểm Yếu, Nợ Kỹ Thuật & Nguyên Nhân Bỏ Game
- **Phần XI:** Định Hướng Mở Rộng Thành Thế Giới Farming Đa Lĩnh Vực
- **Phần XII:** Phân Tích Trải Nghiệm Giả Lập 3 Nhóm Người Chơi
- **Phần XIII:** Đánh Giá Tổng Thể & Ma Trận Hành Động GDD 2.0
- **Phần XIV:** Phụ Lục Dữ Liệu Gốc (66 Loài Heo, 60 Công Thức Lai, 9 Đề Xuất, 129 API Endpoints, 57 Bảng SQLite, Chỉ Mục Bằng Chứng)

---

## PHẦN I. METADATA KIỂM TOÁN & TÁCH BẠCH 3 TRẠNG THÁI HỆ THỐNG

Để tránh nhầm lẫn giữa "code đã commit", "code vừa sửa trên máy dev" và "bản đang chạy live cho người chơi thử", báo cáo tách bạch rạch ròi 3 lớp thực tế tại thời điểm **`2026-12-17 19:42 (UTC+7)`**:

1. **Git Committed Baseline (`main` @ `c23285d`):**
   - Bao gồm toàn bộ Wave 218 trở về trước: bản đồ 3D 6 Zone Concept A (`worldV4Environment.ts`), 66 loài heo / 60 công thức lai, Thanh Long Hoàng Kim V5.2 Option A Final, Portrait `390x844`, Stage 4 Z3 Crop / Z4 Aqua / Z5 Sanctuary (Backend + Modal), Quick-Ready Badges (`FEAT-L2-004`), Hybrid Audio Engine 2.0 (`UX-L2-105`), KTX2/BasisU.
2. **Uncommitted Working Tree (`Wave 219 / GAMEPLAY-L2-001` — 25 files đang sửa, `Đang phát triển — Chưa commit & Chưa deploy`):**
   - Tiến hóa 3D 3 bậc (`Lv.1 / Lv.3 / Lv.5`) cho Máng Ăn, Bồn Tắm, Ổ Ấp và nâng cấp UI `BarnStationsModal` cho Portrait.
   - Đại tu Heo Quản Gia: thêm **Dùng thử 3 ngày miễn phí 1 lần**, chặn nút xem QC 15 phút cũ (`HTTP 410`) nhằm bảo vệ công bằng, cộng thêm `+15%` tỷ lệ ra giống hiếm (`BUTLER_RARE_BREED_BONUS_PCT`) và `+20%` vàng thu hoạch Crop/Aqua/Táo Vàng (`BUTLER_FARM_HARVEST_BONUS_PCT`), nâng cấp model Quản Gia điêu khắc 3D + bảng tên `512x144`.
   - Thêm nút bật/tắt tên heo trên sân (`showPigNames`), giới hạn showroom `admin` thành `GM • Gamemaster` Top 20 (`10 Celestial + 10 Mythic`).
   - Điều chỉnh nhịp đầu game: `Bé Hồng` khởi đầu `hunger=52`, `Bò Sữa Ú` `hygiene=40` (thay vì `~85–90` ở `c23285d`), bổ sung cơ chế nhặt **Táo Vàng 3D (`POST /api/farm/lucky-drop`)** xuất hiện trên sân cỏ mỗi `20–38s`.
   - Đã chạy kiểm định tự động lại trên working tree: `npm run verify:all` đạt **7/7 PASS (`32.05s`)** và `verify-multi-viewport-ui.mjs` đạt **23/23 PASS**.
3. **Live Production đang chạy (`PID 22972` & `PID 9220`):**
   - Tiến trình Node `PID 22972` (cổng `4000`, khởi động từ `2026-12-13 11:04:04 AM`) + Cloudflare Tunnel `PID 9220` (khởi động từ `2026-12-11 06:57:08 AM`).
   - `GET http://127.0.0.1:4000/api/health` trả `HTTP 200` (`pigora-world-server v1.0.0-pigora`).
   - **Cảnh báo:** Bản live này **đang chạy build cũ hơn `c23285d`** và hoàn toàn chưa có các thay đổi mới của Wave 218–219.

### Quy ước nhãn phân loại sử dụng xuyên suốt báo cáo
- `[Đã hoàn thành và đang hoạt động]`
- `[Đã hoàn thành nhưng chưa tích hợp]`
- `[Đang phát triển]`
- `[Mới có thiết kế hoặc ý tưởng]`
- `[Chưa triển khai / NOT IMPLEMENTED]`
- `[Đang có lỗi]`
- `[UNKNOWN]` *(dữ liệu thực tế chưa đo hoặc không tồn tại)*

### Bảng tổng hợp các hạng mục `UNKNOWN` & `NOT IMPLEMENTED`

| Hạng mục | Nhãn | Chi tiết thực tế |
| :--- | :--- | :--- |
| Hiệu năng thực tế & tỷ lệ crash trên iPhone Safari / Android thật | `UNKNOWN` (`UNTESTED`) | Mọi benchmark FPS (`60 FPS`) hiện tại đều chạy trên Chrome Desktop GPU `NVIDIA RTX 3070`, kể cả lúc giả lập màn hình dọc `390x844`. |
| Chỉ số Retention D1/D7/D30 & hành vi user thật quy mô lớn | `UNKNOWN` | Chưa vận hành public marketing & thu thập cohort thật; Phần XII sử dụng phân tích giả lập từ mã nguồn. |
| Dữ liệu cá nhân/tài khoản thật trong `un-in.db` | Không trích xuất | Tuân thủ nguyên tắc bảo mật L0 không lộ PII hay secrets. |
| Tương tác 3D trực tiếp tại Zone 3 Crop, Zone 4 Aqua, Zone 5 Sanctuary & Zone 6 | `NOT IMPLEMENTED` | Mới hoàn thành ở API + Modal + địa hình tĩnh 3D; chưa thể bấm trồng cây/thả cá/xem bục trưng bày động trực tiếp trên cảnh 3D. |
| Cổng thanh toán tiền thật (`VNPay/MoMo/Stripe`), OAuth thật & Quảng cáo SDK (`AdMob/Unity`) | `NOT IMPLEMENTED` *(mới chạy Sandbox/Mock)* | Code khung đã có (`payments.ts`, `oauth.ts`, `hatchery.ts`), chưa có merchant keys / Ad SDK production. |
| Kho âm thanh BGM & SFX thu âm (`.mp3/.ogg`) | `NOT IMPLEMENTED` | `client/public/audio/manifest.json` chỉ là `{ "bgm": {}, "sfx": {} }`, 100% âm thanh đang phát bằng Web Audio synth lập trình. |
| Xưởng chế biến nông sản, Kho chứa giới hạn (`Warehouse`), Đơn hàng NPC & Chợ P2P | `NOT IMPLEMENTED` | Crop & Aqua hiện trả thẳng Vàng + Cám/Xà bông; chưa có chuỗi cung ứng chế biến. |
| Kết bạn 2 chiều, Chat / Chat Guild, Co-op thời gian thực, Comeback Bonus & Push Notif | `NOT IMPLEMENTED` | Xã hội chỉ dừng ở thăm nhà read-only, giúp đỡ hàng ngày, Lai Ké, Guestbook, Guild góp Vàng. |
| Hướng dẫn Tân thủ Chỉ tay trực tiếp (Guided Interactive Spotlight FTUE) | `NOT IMPLEMENTED` | Mới có bảng chữ `QuickGuideModal` và danh sách `OnboardingWidget`. |

---

## PHẦN II. TỔNG QUAN DỰ ÁN, CÔNG NGHỆ & KIẾN TRÚC

### 1. Mục tiêu, Thể loại & Đối tượng
- **Mục tiêu dài hạn:** Xây dựng **PIGORA WORLD** (`com.pigoraworld.farm3d`) thành thế giới Farming 3D đa lĩnh vực phong cách **Premium Cute Cartoon 3D** (*Concept A – Cozy Enchanted Farm*): kết hợp nuôi – lai tạo bộ sưu tập 66+ loài heo với trồng trọt, thủy sản, chế biến, thương mại và trưng bày sinh vật quý hiếm.
- **Trạng thái hiện tại:** Đã hoàn thiện rất vững phần **Chăn nuôi – Lai tạo 66 loài heo – LiveOps – Social bất đồng bộ**; phần **Trồng trọt / Thủy sản / Thánh địa** đã dựng xong cảnh quan 3D và logic Backend/Modal nhưng **chưa liên kết thành chuỗi gameplay trên không gian 3D**.
- **Nền tảng:** Web Desktop, Mobile Browser (hỗ trợ cả Landscape `844x390` và Portrait 1 tay `390x844`), PWA (`sw.js` v85), và cấu hình Capacitor đóng gói Android AAB / iOS IPA qua GitHub Actions CI.

### 2. Tech Stack chi tiết
- **Frontend:** React `19.0.0`, TypeScript `~5.8.2`, Tailwind CSS `4.0.9`, Lucide React `0.475.0`, Vite `6.4.6` (`51` file component UI, `10` module game 3D). Lưu ý nợ kỹ thuật: `pixi.js ^8.8.1` vẫn khai báo trong `client/package.json` nhưng không còn được import/bundle (`0 pixi-*.js chunks`).
- **3D Engine:** Three.js `0.187.0` (`WebGLRenderer`, `ACESFilmicToneMapping`, `PCFSoftShadowMap`), `DRACOLoader` (`/draco/draco_decoder.wasm` `192.42 KB`), `KTX2Loader` (`/basis/basis_transcoder.wasm` `527.33 KB`), `AdaptiveFpsGovernor`, `EffectComposer`/Bloom cho desktop-high.
- **Backend:** Node.js + Express `4.21.2` (`33` module nguồn, `26` router files, **129 route endpoints** + `/api/health`), validation bằng `Zod 3.24.2`, `jsonwebtoken ^9.0.9`, `Multer 1.4.5-lts.2`, SSE live stream.
- **Database:** SQLite tích hợp Node (`node:sqlite`, chế độ `WAL`, file `server/data/un-in.db`) với **57 bảng**, hỗ trợ `runInTransaction` nguyên tử chống race condition và migration versioned.

### 3. Sơ đồ Kiến trúc Client – Server – Database (ASCII Text Diagram)

```text
+-----------------------------------------------------------------------------------+
| CLIENT SPA (React 19 + Vite + Three.js WebGL2 + PWA/Capacitor)                    |
|  - HUD & 35+ Lazy Modals (App.tsx, BarnDrawer, Shop, Breeding, Crops, Aqua...)    |
|  - BarnCanvas.tsx (Scene 3D, Raycaster, AdaptiveFpsGovernor, Zone Camera Presets) |
|  - worldV4Environment.ts (72m x 56m, 9x7 Chunks, P0/P1/P2, 24 Hero/World GLBs)    |
|  - sculptedPig3d.ts + pigRenderer.ts (53 Outfit Draco GLBs + Dragon V5.2 + 66 SVG)|
|  - audio.ts (Hybrid Audio Engine 2.0 -> hien fallback 100% Web Audio Synth)       |
|  - api.ts (REST + Bearer JWT + SSE Client)                                        |
+-----------------------------------------+-----------------------------------------+
                                          | HTTPS / JSON + SSE (/api/social/live-stream)
                                          v
+-----------------------------------------------------------------------------------+
| EDGE & TRANSPORT                                                                  |
|  - Local Node HTTP Port 4000 + cloudflared Tunnel (Tam thoi)                      |
|  - deploy/ san sang cho VPS Ubuntu (Caddy/Nginx + systemd + Litestream backup)    |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
| BACKEND (Node.js + Express 4 + Zod Validation + Rate Limiter + Auth Middleware)   |
|  - 26 Route Modules / 129 Endpoints (game, crops, aqua, sanctuary, liveops...)    |
|  - simulation.ts: Offline tick (Cap 12h/24h), Growth, Decay, resolveBreeding()    |
|  - payments.ts (Sandbox VNPay/MoMo/Stripe) + oauth.ts (Dev/Prod Google/FB/Apple)  |
|  - security.ts (runInTransaction atomic checks, headers, rate limiting)           |
+-----------------------------------------+-----------------------------------------+
                                          | node:sqlite (WAL Mode)
                                          v
+-----------------------------------------------------------------------------------+
| DATABASE & STATIC STORAGE                                                         |
|  - server/data/un-in.db: 57 Bang SQLite (users, user_pigs, user_eggs, crop_plots, |
|    aqua_pools, sanctuary_slots, breeding_recipes, pig_species, user_pass_progress)|
|  - server/uploads/skins/ (66 HD SVG Skins)                                        |
|  - client/public/models/ (9 Root GLBs + 53 Outfit GLBs + 24 World V4 GLBs)        |
+-----------------------------------------------------------------------------------+
```

---

## PHẦN III. KIỂM KÊ CHI TIẾT TOÀN BỘ 8 PHÂN HỆ GAMEPLAY

### 3.1. Hệ thống Tài khoản
- **Đăng ký & Khởi tạo (`POST /api/auth/register` — `Đã hoàn thành và đang hoạt động`):** Nhập `username`, `password`, `displayName`. Người chơi mới được cấp **600 Vàng, 25 Kim Cương, Level 1, 8 chỗ chuồng**, nền `sunny_meadow`, **3 heo khởi đầu** (`Bé Hồng`, `Bò Sữa Ú`, `Bé Dâu`) và vật phẩm tân thủ (`food_basic`, `soap_bubble`).
- **Đăng nhập & Bảo vệ Showroom (`POST /api/auth/login` — `Đã hoàn thành và đang hoạt động`):** Trả JWT Bearer token. Chặn đăng nhập các tài khoản trưng bày hệ thống qua `NON_LOGINABLE_USERNAMES` (`GM • Gamemaster` / admin mẫu).
- **Chơi ngay / Guest (`POST /api/auth/guest` — `Đã hoàn thành và đang hoạt động`):** Tự sinh tài khoản khách chơi lập tức không cần đăng ký, dữ liệu lưu đầy đủ trên DB.
- **OAuth Google / Facebook / Apple (`Đã hoàn thành nhưng chưa tích hợp`):** Giao diện & bảng `user_oauth_accounts` sẵn sàng; khi chưa cấu hình client secret thật sẽ chạy nhánh `devMode` (`/api/auth/oauth/dev-callback`).
- **Hồ sơ, Cấp độ (`1 → 50`), Danh hiệu (`7` titles) & Thành tựu (`12` mốc):** `[Đã hoàn thành và đang hoạt động]`. Hỗ trợ tự xóa tài khoản (`DELETE /api/auth/account`) và xem nhật ký hoạt động (`GET /api/activity-logs`).

### 3.2. Hệ thống Nông trại
- **Bản đồ & Các khu vực (`worldV4Environment.ts`):** Tổng `72m × 56m`, `9 × 7 chunks` (`8m × 8m`/chunk), 6 Zone đầy đủ hạ tầng 3D và 5 góc camera nhanh (`barn`, `crop`, `aqua`, `sanctuary`, `celestial`).
- **Công trình Trạm Chuồng (`stations.ts` — `Lv.1 → Lv.5`):** Máng Ăn (`feeder`: `-5%/cấp` tốc độ đói), Bồn Tắm (`spa`: `-5%/cấp` tốc độ tụt sạch & vui), Ổ Ấp (`nest`: `-5%/cấp` hồi chiêu sinh sản & ấp trứng). *Lưu ý:* Trong `c23285d`, hình 3D gần như giữ nguyên từ Lv.1–4; trong Wave 219 Uncommitted đã nâng lên **3 hình thái tiến hóa (`Lv.1 / Lv.3 / Lv.5`)**.
- **Trang trí & Không khí (`cosmetics.ts`):** `9` Barn Themes (`7` gốc/mùa + `2` LiveOps/Event), `14` Barn Props (`8` gốc/mùa + `6` LiveOps/Event), chỉnh Thời gian (`auto/day/sunset/night`) và Thời tiết (`clear/rain/petals/snow`). **Giới hạn:** Props chỉ bật/tắt theo tọa độ preset cố định, `[Chưa triển khai]` đặt vị trí tự do.
- **Mở rộng sức chứa:** Chuồng heo tăng từ `8 → 20` chỗ (`+2` với Helper Pass = `22`), Crop tăng từ `4 → 6` ô, Aqua tăng từ `2 → 4` hồ. Zone 6 `[Chưa triển khai]`.

### 3.3. Hệ thống Chăn nuôi Heo (`server/src/routes/game.ts`, `simulation.ts`)
- **Nhận & Mua:** `3` heo tặng đầu game; Shop bán trực tiếp **6 loài** bằng Vàng (`heo_hong` 100G, `heo_xam` 120G, `heo_vang` 130G, `heo_cam` 140G, `heo_sua` 160G, `heo_dau` 180G).
- **Cho ăn (`POST /api/pigs/:id/feed`):**
  - `Cám Heo Thơm` (`20G`): `+35 No`, `+6 Vui`, `+8% Lớn`, `+10 XP`, `+5G Hũ Heo Đất`.
  - `Tiệc Trái Cây Ngũ Sắc` (`65G`): `+75 No`, `+20 Vui`, `+22% Lớn`, `+22 XP`, `+5G Hũ`.
  - `Thần Dược Tăng Trọng` (`180G`): `+25 No`, `+12 Vui`, `+50% Lớn`, `+30 XP`.
- **Tắm rửa (`POST /api/pigs/:id/clean`):**
  - `Sữa Tắm Bọt Hồng` (`15G`): `+60 Sạch`, `+12 Vui`, hồi nhẹ cân nặng hao hụt do dơ, `+10 XP`, `+5G Hũ`.
  - `Nước Tắm Thảo Dược` (`45G`): `+100 Sạch`, `+25 Vui`, hồi 100% cân nặng hao hụt do dơ, `+18 XP`, `+5G Hũ`.
- **Nựng & Petting Fever (`POST /api/pigs/:id/pet`):** Chạm 5 lần trong `2.5s` kích hoạt `Fever 10s` (cooldown `25s`), tích `+2G` thường / `+4G` Fever vào Hũ Heo Đất (tối đa `200G/ngày`, cooldown vàng `45s`).
- **Chăm toàn đàn (`POST /api/liveops/farm/care-all`):** Đặc quyền cho người có `Helper Pass`.
- **Tăng trưởng & Tụt chỉ số (`tickUserPigs`):** Tụt Đói `-8.5/giờ`, tụt Sạch `-8.0/giờ` (giảm bởi Trạm Chuồng, tối đa mô phỏng offline `12 giờ`, hoặc `24 giờ` giữ sàn `70%` nếu có Helper Pass). Khi `hygiene < 45%`, heo bị trừ cân nặng dần tối đa `30%`, làm giảm giá bán. Tốc độ lớn nhân theo `(hunger + hygiene)/200` (`0.5x–1.0x`) và nhân `1.25x` nếu có Quản Gia.
- **Thu hoạch & Bán:** Quà Cảm Ơn thụ động theo độ hiếm (`12–85G/h` Adult, tích tối đa `12h`, tối thiểu `5G` để nhặt) và Bán heo lẻ / bán hàng loạt (`POST /api/pigs/:id/sell`, `sell-bulk`).

### 3.4. Hệ thống Giống & Lai tạo (`seed.ts`, `breeding_matrix.json`, `hatchery.ts`)
- **Quy mô:** **66 loài đang hoạt động** (`common=4, uncommon=4, rare=6, epic=20, legendary=12, mythic=10, celestial=10`) + **60 công thức lai** (`uncommon=2, rare=8, epic=21, legendary=9, mythic=10, celestial=10`; trong đó `19` công thức bắt buộc dùng `Thuốc Đột Biến`). Ngoài ra có **9 concept đề xuất (`PROP-001..009`)** chưa code.
- **Điều kiện lai:** Cả 2 heo đạt giai đoạn `adult` (`>= 100%`), hết cooldown lai tạo (`45s` Common → `30 phút` Celestial), đủ chỗ Chuồng hoặc Ổ Ấp. **Không kiểm tra giới tính khác nhau** (2 heo cùng giới M×M hoặc F×F vẫn lai được). Hỗ trợ `Lai Ké` mượn heo hàng xóm (`3 lượt/ngày`).
- **Cơ chế ra kết quả (`resolveBreeding()`):**
  1. Nếu cặp bố/mẹ khớp công thức hợp lệ (và thỏa điều kiện `requiresCatalyst`): tỷ lệ trúng công thức gốc là **72%** (không thuốc) hoặc **92%** (dùng `Thuốc Đột Biến` 400G), cộng thêm bonus Tình Bạn (`+5%/+10%`) và Quản Gia (`+15%` ở Wave 219), tối đa **99%**.
  2. Nếu không khớp công thức hoặc roll trượt: **kế thừa hoàn toàn 1 trong 2 bố mẹ** theo bảng xác suất chênh lệch độ hiếm `FALLBACK_HIGHER_RARITY_CHANCE_BY_GAP = [0.5, 0.25, 0.1, 0.04, 0.015, 0.005, 0.002]`. **Cấm đột biến ngẫu nhiên** ngoài công thức để bảo vệ giá trị loài hiếm.
- **Ổ Ấp Trứng (`Hatchery`):** Mặc định `4` ô (`+2` nếu có Helper Pass). Thời gian ấp từ `8s` (Common) đến `7.200s` (2 tiếng — Celestial), giảm bởi Quản Gia (`0.7x`) và Trạm Ổ Ấp (`-5%/cấp`), có nút "Xem QC" giả lập giảm `15 phút/lần` (`15 lần/ngày`).

### 3.5. Hệ thống Vật phẩm
- **7 vật phẩm Shop Chuồng (`shared/items.ts`):** `food_basic`, `food_deluxe`, `soap_bubble`, `soap_herbal`, `potion_growth`, `catalyst_mutation`, `barn_expand`.
- **Vé & Token:** `gacha_ticket`, `gacha_tokens` (`Bánh Quy Cầu Vồng`), `event_tokens` (`Lồng Đèn May Mắn`).
- **Cosmetics Trang bị cho Heo:** `14` Phụ kiện + `6` Hào quang (mua Shop, quay Gacha, hoặc mở Pass/Starter Pack).
- **Nguyên liệu Chế biến (Nông sản/Cá thô để nấu ăn):** `[Chưa triển khai / NOT IMPLEMENTED]`.

### 3.6. Hệ thống Nhiệm vụ (6 hệ thống con)
1. **Nhiệm vụ Tân Thủ (`OnboardingWidget`):** 12 bước cố định (`ob_feed` → `ob_minigame`), tổng thưởng `1.140G + 35 Gems + 2 Vé Gacha + vật phẩm`.
2. **Nhiệm vụ Hằng Ngày (`DailyQuestModal`):** 5 nhiệm vụ cố định (`Cho ăn 3, Tắm 2, Nựng 5, Hàng xóm 3, Lai 1`) + 2 Rương mốc `3/5` & `5/5`, reset `00:00 UTC+7`.
3. **Nhiệm vụ Tuần Pass:** 4 nhiệm vụ (`Lai 5, Thu quà 10, Xã hội 15, Tiêu 1.500G`), tổng `+420 Pass XP/tuần`.
4. **Breeding Bounty Tuần:** 3 loài mục tiêu ngẫu nhiên theo tuần (Standard / Epic / Legendary), thưởng `880G + 61 Gems + 120 XP`.
5. **Thành Tựu Vĩnh Viễn (`AchievementsModal`):** 12 mốc (`ach_feed_10` → `ach_piggy_10`), tổng `4.450G + 151 Gems + Danh hiệu`.
6. **Sự Kiện Mùa (`EventModal`):** Cày `Lồng Đèn` (cap `30/ngày`) đổi 2 loài hiếm giới hạn + đồ trang trí + 3 rương Global Co-op.

### 3.7. Hệ thống Cửa hàng
- **Shop Chuồng (`ShopModal`):** Mua heo, vật phẩm tiêu hao, mở rộng chuồng, Barn Themes, Barn Props, Phụ kiện & Hào quang.
- **Cửa hàng Nạp (`StoreModal`):** Bán `Starter Pack` (29.000đ, mua tối đa 1 lần) và 4 `Gem Packs` (19k–199k). Hiện chạy Sandbox Mode.
- **Gacha Fair Pity 10/50 (`GachaModal`):** 2 Banner (Mùa 1 Hoa Anh Đào & Mùa 2 Tiệm Bánh Ngọt) dùng chung Pity `10` (ít nhất Rare) / `50` (chắc chắn Legendary). Tỷ lệ: Legendary `2%`, Epic `10%`, Rare `28%`, Common `60%`. Quay trùng đổi Token để mua thẳng trong Exchange Shop (`60/150/300` Token).
- **Trợ lý & Pass:** `Piggy Pass VIP` (`420 Gems` / `79k`), `Helper Pass` (`280 Gems` / `49k`), `Heo Quản Gia Vĩnh Viễn` (`290 Gems` / `49k`).

### 3.8. Các Hoạt động Khác
- **Hứng Táo & Mochi (`AppleCatchMiniGameModal`):** 30 giây, `3` lượt free + `2` lượt QC/ngày, thưởng tối đa `90G + 15 XP + 8 Vui vẻ`.
- **Táo Vàng 3D trên Đồng Cỏ (`Wave 219 Uncommitted`):** Nảy trên sân cỏ mỗi `20–38s`, chạm nhặt nhận `20–35G` hoặc `1` Cám/Xà Bông `+10G +8 XP` (tối đa `30/ngày`).
- **PhotoBooth 3D**, **PigPreview3DModal** (xuất ảnh PNG), **Thi Thời Trang Tuần**, **Skin Showcase Vote**, **Trồng trọt Z3 (`CropFarmModal`)**, **Thủy sản Z4 (`AquaFarmModal`)**, **Thánh Địa Z5 (`SanctuaryModal`)**. *(Ghi chú: `SkinStudioModal` vẽ skin tự do đã bị loại bỏ chính thức).*

---

## PHẦN IV. PHÂN TÍCH VÒNG LẶP GAMEPLAY (GAMEPLAY LOOP)

### 4.1. Một phiên chơi 5–15 phút
- **Diễn biến phút 0–4:** Vào chuồng 3D → Tắt/nhận Điểm danh → *(Ở `c23285d` heo mới vào quá no/sạch `85–90` nên chưa thấy nhu cầu chăm ngay; ở Wave 219 có 1 bé hơi đói `52` và 1 bé hơi dơ `40` để dẫn bấm ngay)* → Nựng 5 lần bật **Petting Fever 10s** → Chạm nhặt Táo Vàng 3D *(Wave 219)*.
- **Diễn biến phút 4–8:** Mở `CropFarmModal` trồng Cà Rốt (`45s` chín), mở `AquaFarmModal` thả Cá Koi (`60s`), chơi 1–3 ván Hứng Táo (`30s/ván`), ghé thăm chuồng `GM` tặng tim/cho ăn.
- **Diễn biến phút 8–15:** Chăm heo Common/Uncommon lớn (`120–240s`), thực hiện lần Lai Tạo đầu tiên mở khóa `Heo Gấu Trúc` / `Heo Trà Xanh` / `Heo Tiểu Thư`, nhận thưởng Onboarding & mở HeoDex.
- **Hoạt động vui nhất:** Cảm xúc "Aha!" khi lai ra loài mới + pháo hoa; nựng liên tiếp bật Fever; xoay ngắm Thanh Long Hoàng Kim biến hình rồng.
- **Hoạt động nhàm chán / khựng nhất:**
  1. **Quãng chờ "trống":** Sau khi hết 3 lượt Hứng Táo và đang chờ trứng Epic/Legendary (`20–45p`) hoặc cooldown lai (`8–30p`), đồng cỏ 3D không còn việc tương tác trực tiếp vì tụt đói/sạch rất chậm (`~12 tiếng` mới cần chăm lại).
  2. **Mệt mỏi vì mở quá nhiều Modal (`Menu-hopping fatigue`):** Trong một game 3D nhưng hầu như mọi tính năng mở rộng (Crop, Aqua, Sanctuary, Hatchery, Quests, Pass, Shop, Bounty) đều bắt người chơi mở cửa sổ 2D riêng lẻ giống web app.

### 4.2. Một ngày chơi (Daily Loop)
- Người chơi có **10–12 việc lặp lại hằng ngày** theo chu kỳ sáng/tối (`12 giờ` khớp với trần tích Quà Cảm Ơn & mô phỏng offline) và chu kỳ `4 giờ/lần` (nhặt triều cống Thánh Địa Zone 5): Điểm danh, 5 Nhiệm vụ Ngày, 3+2 ván Hứng Táo, 3 lượt Lai Ké, 10 Tim + 10 Chăm hộ hàng xóm, Daily Share (`10 Gems`), 30 Lồng Đèn Sự Kiện, săn cap `100 Gems/ngày` từ lai hiếm, trồng cây/nuôi cá.
- **Hạn chế:** 5 Nhiệm vụ Ngày cố định không đổi mẫu; thiếu sự kiện theo khung giờ (Flash Order / Thương nhân ghé thăm) nên không có nhịp kéo mở game giữa ngày ngoài timer trứng nở.

### 4.3. Tiến trình 7–30 ngày (Meta Progression)
- **Ngày 1–3:** Làm xong Onboarding, mở 14 loài đầu tiên, mở chuồng `8 → 12` ô.
- **Ngày 4–14:** Dùng Lai Ké + Thuốc Đột Biến (`400G`) leo cây công thức lên Epic (20 loài) & Legendary (12 loài); cày Breeding Bounty Tuần; nâng Trạm Chuồng & mua Theme/Prop.
- **Ngày 15–30+ (Nguy cơ cạn nội dung):** Hoàn thành dần 10 Mythic + 10 Celestial, chạm Tier 25 Piggy Pass, nâng max Chuồng `20` ô & 3 Trạm `Lv.5`. Khi chạm ngưỡng `~60–66/66` loài, Vàng tích tụ hàng chục nghìn không có chỗ tiêu, Level 50 không mở khóa cơ chế mới → **rơi vào vách đá Endgame**.

---

## PHẦN V. KIỂM TOÁN TOÀN BỘ NỀN KINH TẾ GAME

### 5.1. Tất cả Tiền tệ & Nguồn Thu/Chi
1. **Vàng (`gold`):** Tiền mềm chính. Kiếm từ Quà Cảm Ơn (`12–85G/h`), Bán heo, Hũ Heo Đất (`+15%` nếu đầy), Crop/Aqua/Sanctuary, Nhiệm vụ, Hứng Táo (`20–90G/ván`), Fashion Vote (`40G x 5/ngày`), Hàng xóm (`20–30G/lượt`).
2. **Kim Cương (`gems`):** Tiền cứng. Kiếm miễn phí từ HeoDex (`+3 → +50` lần đầu), Lai hiếm (`BREED_GEM_DAILY_CAP = 100/ngày`), Lên Level (`+3/cấp`), Onboarding (`35`), Daily Quests (`20/ngày`), Check-in (`40/7 ngày`), Bounty (`61/tuần`), Achievements (`151`), Daily Share (`10/ngày`), Sanctuary Celestial (`1/4h`), Referral (`25/lượt`, max 20).
3. **Bánh Quy Cầu Vồng (`gacha_tokens`):** Từ quay Gacha trùng đồ (`3/15/45/120` token) để đổi thẳng Rare (`60`), Epic (`150`), Legendary (`300`).
4. **Vé Gacha (`gacha_ticket`):** Từ Onboarding (`2`), Pass, Event, hoặc mua `2.500G/tuần`.
5. **Lồng Đèn May Mắn (`event_tokens`):** Giới hạn rơi `30/ngày`.
6. **Pass XP (`pass_xp`):** `100 XP/bậc` × `25 bậc` = `2.500 XP` trong 28 ngày.

### 5.2. Bảng Kinh Tế 7 Bậc Độ Hiếm Heo (`shared/retention.ts`, `shared/cosmetics.ts`, `shared/hatchery.ts`, `server/src/seed.ts`)

| Bậc Hiếm | SL Loài | Mua Shop (G) | Bán Cơ Bản (G) | Cân Nặng (kg) | Tăng Trưởng | Quà Cảm Ơn (G/h) | Phí Ổ Ấp (G) | Phí Mượn (G) | Cooldown Lai | Thời Gian Ấp | Gem Mở Dex / Bonus Lai |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Common | 4 | 100–140 | 65–92 | 40–65 | 120s | 12 | 50 | 100 | 45s | 8s | +3 / +0 |
| Uncommon | 4 | 160–180 | 80–350 | 70–105 | 240s | 16 | 100 | 125 | 90s | 20s | +4 / +0 |
| Rare | 6 | — | 320–420 | 110–160 | 165–185s *(seed)* / 420s | 20 | 150 | 150 | 3p | 2p | +6 / +3 |
| Epic | 20 | — | 680–920 | 175–250 | 220–240s *(seed)* / 900s | 32 | 350 | 220 | 8p | 20p | +12 / +6 |
| Legendary | 12 | — | 1.600–2.100 | 270–380 | 280–300s *(seed)* / 1800s | 45 | 600 | 300 | 15p | 45p | +25 / +12 |
| Mythic | 10 | — | 1.700–3.100 | 420–580 | 2.700s (45p) | 62 | 850 | 420 | 20p | 75p | +35 / +20 |
| Celestial | 10 | — | 1.900–4.600 | 650–900 | 3.600s (60p) | 85 | 1.200 | 550 | 30p | 120p | +50 / +35 |

- **Công thức giá bán thực tế (`computePigSellPriceGold`):**  
  `baseSellPriceGold * weightRatio(0.85..1.2) * stageMult(0.6 baby / 0.9 teen / 1.25 adult) * (1 + (RARITY_SELL_PRICE_MULTIPLIER - 1) * 0.25)`  
  Với hệ số độ hiếm (`1.0 / 1.25 / 1.6 / 2.2 / 3.2 / 4.5 / 6.5`), 1 bé Celestial trưởng thành (`baseSell = 4.600G`) có `rarityFactor = 2.375` → giá bán trung bình lên tới **`~13.656 Vàng`** (lãi ròng **`~12.056G`** sau khi trừ `1.200G` phí ấp + `400G` thuốc đột biến).

### 5.3. Kinh Tế Zone 3 Crop, Zone 4 Aqua & Zone 5 Sanctuary
- **Zone 3 Crop (`4` ô miễn phí, mở ô 5 = `350G`, ô 6 = `900G`; Tưới nước giảm `25%` thời gian):**
  - Cà Rốt: Vốn `15G` → Thu `28G` (**`+13G`**), `45s`, `+10 XP`, `1x Cám (20G)`.
  - Bắp Vàng: Vốn `35G` → Thu `62G` (**`+27G`**), `120s`, `+20 XP`, `2x Cám (40G)`.
  - Dâu Tây: Vốn `85G` → Thu `145G` (**`+60G`**), `300s`, `+38 XP`, `1x Tiệc Trái Cây (65G)`.
  - Táo Vàng: Vốn `180G` → Thu `310G` (**`+130G`**), `600s`, `+70 XP`, `2x Tiệc Trái Cây (130G)`.
- **Zone 4 Aqua (`2` hồ miễn phí, mở hồ 3 = `450G`, hồ 4 = `1.100G`; Cho ăn giảm `25%` thời gian):**
  - Cá Koi Vàng: Vốn `25G` → Thu `48G` (**`+23G`**), `60s`, `+14 XP`, `1x Bọt Hồng (15G)`.
  - Tôm Hồ Sen: Vốn `60G` → Thu `110G` (**`+50G`**), `180s`, `+28 XP`, `2x Bọt Hồng (30G)`.
  - Cá Chép Ngọc: Vốn `140G` → Thu `245G` (**`+105G`**), `360s`, `+52 XP`, `1x Tắm Thảo Dược (45G)`.
  - Trai Ngọc: Vốn `280G` → Thu `490G` (**`+210G`**), `720s`, `+95 XP`, `1x Thần Dược Tăng Trọng (180G)`.
- **Zone 5 Sanctuary (Thu mỗi `4 giờ`):**
  - Epic `45G + 15 XP` | Legendary `90G + 25 XP` | Mythic `160G + 40 XP` | Celestial `280G + 60 XP + 1 Gem`. Tổng 4 bục: **`575G + 140 XP + 1 Gem / 4h`**.

### 5.4. Tổng Gold Sink Cố Định vs Nguy Cơ Lạm Phát & Mất Cân Bằng
- **Tổng mọi Gold Sink cố định toàn game:**
  - Mở rộng chuồng `8 → 20` chỗ (`400+900+1.800+3.200+5.500`): `11.800G`
  - Nâng cấp 3 Trạm Chuồng Lv.1 → Lv.5 (`600+1.200+2.400+4.500 = 8.700G` × 3): `26.100G`
  - Mở ô 5–6 Crop (`1.250G`) + hồ 3–4 Aqua (`1.550G`): `2.800G`
  - Lập Guild (`500G`) + Mua toàn bộ Cosmetics bằng Vàng (`7.300G` Themes + `4.500G` Props + `1.100G` Accessories = `12.900G`): `13.400G`
  - **TỔNG SINK CỐ ĐỊNH = `54.100 Vàng`.**
- **3 Lỗ hổng Kinh tế nghiêm trọng được phát hiện:**
  1. **Siêu lạm phát Vàng Mid–Late Game:** Chỉ cần bán **4–5 con Celestial** (`~12.000G` lãi/con) hoặc thu Quà Cảm Ơn thụ động 1 tuần đã vượt quá `54.100G` tổng sink cả game! Sink tuần hoàn chỉ có Vé Gacha (`2.500G/tuần`) và Góp Guild (`max 2.000G/lần`), dẫn tới dư thừa Vàng hoàn toàn.
  2. **Dư thừa Kim Cương F2P:** Cộng từ HeoDex + cap `100 Gems/ngày` lai hiếm + `10/ngày` Share + `20/ngày` Daily + Bounty (`61/tuần`) + Check-in (`40/7 ngày`) + Sanctuary + Achievements, người chơi tích cực kiếm **60–130 Gems/ngày** → mở khóa toàn bộ gói trả phí bằng Gem (`Quản Gia 290G`, `Helper Pass 280G`, `Pass VIP 420G`) mà không cần nạp tiền.
  3. **Bất nhất 2 bảng giá Gem IAP Sandbox:** `shared/cosmetics.ts` (`GEM_PACKS`) định giá `95 / 260 / 560 / 1200 Gems` (`19k / 49k / 99k / 199k`), trong khi `shared/payments.ts` (`PAYMENT_PRODUCTS`) định giá `120 / 350 / 800 Gems` (`25k / 69k / 149k`). Ngoài ra, bản `c23285d` còn tồn tại lỗ hổng xem QC 15 phút nhận Quản Gia đi lai miễn phí (đã chặn HTTP 410 ở Wave 219 Uncommitted).

---

## PHẦN VI. HỆ THỐNG TIẾN TRÌNH & GIỮ CHÂN NGƯỜI CHƠI

- **Player Level (`1 → 50`):** Công thức `level * 100` XP mỗi cấp (`122.500 XP` tổng lên Lv.50). Thưởng lên cấp chỉ là `100 + level * 20` Vàng + `3` Kim Cương và tăng dung lượng Hũ Heo Đất (`+50G` mỗi 5 cấp). **Điểm yếu:** Không có mốc Level nào mở khóa vùng đất, công trình hay công thức lai mới.
- **Điểm danh 7 ngày (`CHECKIN_REWARDS`):** Ngày 1 (`100G + 3 Cám`), Ngày 2 (`150G + 3 Bọt Hồng`), Ngày 3 (`5 Gems + 2 Tiệc Trái Cây`), Ngày 4 (`220G + 1 Thần Dược`), Ngày 5 (`10 Gems + 1 Thuốc Đột Biến`), Ngày 6 (`350G + 2 Thần Dược`), Ngày 7 (`25 Gems + 1 Thuốc Đột Biến + 2 Tiệc Trái Cây + 1 Heo Hiếm` hoặc `+20 Gems` nếu đầy chuồng).
- **Piggy Pass Mùa 1 (`Lễ Hội Trà Sữa & Hoa Anh Đào`, 28 ngày, 25 bậc):** Free Track nhận Vàng, Gem, Vật phẩm, `3` Vé Gacha, Bảng Trà Sữa, Kẹp Anh Đào; VIP Track (`420 Gems` / `79k`) nhận thêm lượng lớn tài nguyên + `Heo Nữ Hoàng Trân Châu Vàng` ở Bậc 25.
- **Thiếu hụt cơ chế Retention hiện đại:** Chưa có **Comeback Reward** (quà cho người chơi nghỉ 3/7/14 ngày quay lại), chưa có **Streak Shield** bảo vệ chuỗi điểm danh, chưa có **Push Notification** báo trứng nở / cây chín / heo đói trên Mobile PWA/Capacitor.

---

## PHẦN VII. TƯƠNG TÁC XÃ HỘI (ĐÃ LÀM VS CHƯA LÀM)

### 7.1. Đã hoàn thành và đang hoạt động
- **Thăm nông trại 3D (Read-only Visit) & Danh sách người chơi:** Ghé chuồng bất kỳ người chơi nào hoặc chuồng mẫu `GM • Gamemaster` (`Top 20` ở Wave 219).
- **Hỗ trợ & Tình Bạn 3 cấp:** Mỗi ngày Tặng Tim (`10` lượt, `+20G/+5 XP/+3đ`), Cho Ăn hộ (`5` lượt, `+30G/+8 XP/+4đ`), Tắm hộ (`5` lượt, `+30G/+8 XP/+4đ`); tối đa `2` lần giúp/1 hàng xóm/ngày. Đạt `15đ` lên **Bạn Thân** (`+5%` đột biến, `-10%` cooldown), `50đ` lên **Tri Kỷ Nông Trại** (`+10%` đột biến, `-20%` cooldown) kèm gửi `Quà Tri Kỷ` tích Huy hiệu.
- **Lai Ké Hàng Xóm (`Friend Breed`):** Mượn heo trưởng thành của hàng xóm/GM tối đa `3` lượt/ngày, trả `100–550G`, chủ heo nhận **30% chia sẻ vào Hòm Thư**.
- **Sổ Lưu Bút (`Guestbook`), Thi Thời Trang Tuần (`5` vote/ngày × `40G`), Skin Showcase Vote, Bang Hội (`Guilds`):** Tạo Guild `500G`, tối đa `20` người, 5 cấp (`0/500/1.500/3.500/7.000 XP`), góp `50–2.000G` đổi Guild XP (`10G = 1 XP`), nhận Rương Tuần khi đạt `200 weeklyXp`.
- **Global Co-op Event (`25 / 100 / 300`), Referral (`20` lượt), Daily Share (`10 Gems/ngày`) & SSE Live Stream Ticker.**

### 7.2. Chưa triển khai (`NOT IMPLEMENTED`)
- **Kết bạn 2 chiều** (Gửi lời mời kết bạn, Chấp nhận/Từ chối, Danh sách bạn thân ưu tiên).
- **Chat** (Chat thế giới, Chat Bang hội, Nhắn tin riêng).
- **Giao dịch P2P / Chợ Đấu giá / Tặng vật phẩm**.
- **Co-op Thời gian thực** (thấy avatar người chơi khác đi lại cùng lúc trong 1 nông trại).
- **Guild War / Guild Order / Guild Boss** & **Hệ thống Report / Block / Moderation nâng cao**.


---

## PHẦN VIII. PHÂN TÍCH CHI TIẾT BẢN ĐỒ 6 ZONE (`72m × 56m`)

- **Quy hoạch chuẩn Concept A (`worldV4Environment.ts`, `BarnCanvas.tsx`):** `72m × 56m`, lưới `9 × 7 chunks` (`8m × 8m`/chunk), tải phân tầng `P0 / P1 / P2`, `15` công trình Hero GLB (`h01` → `h15`) và `24` file GLB trong `client/public/models/world_v4/`.

| Zone | Tọa độ Camera Tour (`BarnCanvas.tsx`) | Công trình & Tài sản 3D hiện có | Gameplay & Tương tác hiện tại | Khoảng cách / Điểm thiếu |
| :--- | :--- | :--- | :--- | :--- |
| **Zone 1: Main Farm** | Trung tâm cùng Barn | `h01_z1_farmhouse` (Nhà chính kem – gỗ thông – mái sage), `h02_z1_barn_silo` (Nhà kho & Silo), `h13_tree_apple_oak`, `h14_tree_cherry_blossom`, sân đá | Bật/tắt 14 Barn Props theo preset, đổi 9 Barn Themes & thời tiết/thời gian | Chưa tương tác trực tiếp với Nhà chính `h01` hoặc Silo `h02` (ví dụ làm Kho chứa / Xưởng chế biến) |
| **Zone 2: Animal Farm** | Mặc định (`barn`) | Sân cỏ bát giác rào gỗ thông, `h03_z2_feeder` (Máng Ăn), `h04_z2_nest` (Ổ Ấp), `h05_z2_spa` (Bồn Tắm), NPC Heo Quản Gia 3D (`butler3d.ts`), Táo Vàng 3D *(Wave 219)* | Chạm heo 3D (chăm sóc, nựng Fever, thu quà), nhấp Trạm mở nâng cấp, nhấp Quản Gia mở ButlerModal, nhặt Táo Vàng | Heo chưa có AI tự đi lại tới máng ăn hoặc nhảy vào bồn tắm; chưa có chuồng cho loài động vật khác |
| **Zone 3: Crop Farm** | `x=-19.5, z=-0.5, d=19.0` | `h06_z3_greenhouse` (Nhà kính), `h07_z3_harvest_shed` (Kho thu hoạch), luống đất tĩnh | `CropFarmModal` + API `/api/crops/*` (`4` ô free + `2` ô mở, `4` cây trồng) | **Đứt gãy 3D:** Cây không mọc biến đổi trên luống đất 3D thật, bấm vào Zone 3 chỉ mở Modal 2D |
| **Zone 4: Aqua Farm** | `x=19.0, z=2.5, d=19.0` | `h08_z4_fishing_gazebo` (Chòi câu cá gỗ), cầu gỗ, mặt hồ sen cảnh quan | `AquaFarmModal` + API `/api/aqua/*` (`2` hồ free + `2` hồ mở, `4` thủy sản) | **Đứt gãy 3D:** Chưa có cá/tôm/trai bơi động trong hồ thật hoặc mini-game câu cá tại chòi `h08` |
| **Zone 5: Collection Sanctuary** | `sanctuary` (`11.5, -17.5`) & `celestial` (`21.5, -22.2`) | 4 tiểu khu: `h09_z5_rose_bridge` (Epic), `h10_z5b_enchanted_gazebo` (Legendary), `h11_z5c_moonstone_arch` (Mythic), `h12_z5d_celestial_altar` (Celestial đang đặt Thanh Long V5.2) | `SanctuaryModal` + API `/api/sanctuary/*` (gán heo đủ ngưỡng độ hiếm để nhận triều cống mỗi 4h) | **Chưa đồng bộ 3D:** Heo do người chơi tự gán vào 4 slot ở Modal chưa tự động xuất hiện đúng lên 4 bục 3D của chuồng mình |
| **Zone 6: Expansion Territory** | Vùng rìa bản đồ | `h15_z6_unlock_gate` (Cổng khóa ranh giới mở rộng) & đất trống | Không có gameplay | `[Chưa triển khai / NOT IMPLEMENTED]` |

---

## PHẦN IX. MỸ THUẬT 3D, UI/UX, ÂM THANH & HIỆU NĂNG WEBGL

### 1. Mỹ thuật 3D & Bảo tồn Baseline
- **66 loài & 6 bậc độ hiếm:** Common (đổi màu), Rare (+trang phục), Epic (+phụ kiện), Legendary (+hào quang), Mythic (+lấp lánh/vật thể xoay), Celestial (+idle animation đặc biệt). Dùng `53` outfit GLBs nén Draco (`8.19 MB`, lớn nhất `216,964 B`), `25` textures KTX2/BasisU giải mã GPU, và `66` SVG sắc nét (`>= 5.9 KB`) tại `server/uploads/skins/`.
- **Khóa bảo tồn Thanh Long Hoàng Kim V5.2 – Option A Final:** `client/public/models/heo_hoang_kim_thanh_long_dragon_form.glb` (`664,532 B` / `0.63 MiB`, Draco+WebP), giải mã qua `/draco/draco_decoder.wasm` (`192,420 B`), giữ nguyên nguyên bản heo trước khi biến hình và chu kỳ biến hình Rồng 4 pha `DragonSoar`.

### 2. UI/UX Desktop, Mobile Landscape & Portrait (`390x844`)
- **Đã đạt:** Zero tràn ngang (`overflow=0px`) ở cả 3 viewport (`23/23` checks PASS), camera FOV thích ứng (`42° → 56°` theo `computeAdaptiveCameraFov`), `Quick-Ready Badges` (`FEAT-L2-004`), và trong Wave 219 Uncommitted có thêm UI nâng cấp Trạm tiến hóa 3 bậc cho Portrait + toggle `showPigNames` + `GM • Gamemaster` Top 20.
- **Vấn đề UX còn tồn tại:**
  1. Mật độ chữ, nút & badge trên HUD/Modals còn dày đặc cho người chơi mới (đặc biệt trên màn dọc điện thoại).
  2. Thiếu **Guided Spotlight Tutorial** chỉ tay thẳng vào vị trí từng tính năng trong lúc làm nhiệm vụ tân thủ (`QuickGuideModal` mới là bảng chữ đọc tĩnh).
  3. Quá nhiều Modal riêng lẻ (`35+` component) gây cảm giác đứt mạch chơi 3D.

### 3. Âm thanh (`client/src/audio.ts`)
- Hybrid Audio Engine 2.0 đã hỗ trợ đọc file từ `client/public/audio/manifest.json`, nhưng file manifest hiện **rỗng 100%** (`{ "bgm": {}, "sfx": {} }`). Game đang phát 100% âm thanh procedural synth từ Web Audio API nên nghe khô và dễ gây chán sau vài phút chơi.

### 4. Benchmark Hiệu năng WebGL (Đo trên Chrome Desktop GPU `RTX 3070 ANGLE`, ngày `17/12/2026`)
- `BENCH-1 (1 heo)`: `avgFps=60`, `1%low=59.5`, `avgDrawCalls=164.1 (max 166)`, `tex=162`, `buf=568`, `JS Heap=205.45 MB`, `0 overlap/clip`.
- `BENCH-10 (10 heo)`: `avgFps=60`, `1%low=59.2`, `avgDrawCalls=241.8 (max 245)`, `tex=183`, `buf=690`, `JS Heap=171.15 MB`, `0 overlap/clip`.
- `BENCH-20 (20 heo)`: `avgFps=58.8`, `1%low=59.5`, `avgDrawCalls=251.6 (max 256)`, `tex=199`, `buf=767`, `JS Heap=278.49 MB`, `0 overlap/clip`.
- `BENCH-40 (40 heo)`: `avgFps=60`, `1%low=59.5`, `avgDrawCalls=252.4 (max 263)`, `tex=227`, `buf=1108`, `JS Heap=434.73 MB`, `0 overlap/clip`.
- `T08 Stress (16 lần đóng/mở Modal)`: `heapDelta=-177.39 MB`, `texDelta=0`, `bufDelta=+4`, `0 errors` (không rò rỉ GPU texture).
- `multi_viewport_audit.json` (chạy lại lúc `18:28` 17/12/2026 trên Wave 219):
  - `desktop_1280x720`: `drawCalls=233`, `triangles=2,250,219`, `textures=186`, `batchedSlots=0`, `frozenStatic=135/338`.
  - `mobile_landscape_844x390`: `drawCalls=229`, `triangles=2,266,157`, `textures=159`, `pixelRatio=1.45`.
  - `mobile_portrait_390x844`: `drawCalls=164`, `textures=150`.
- **Rủi ro cảnh báo:** `batchedSlots=0` (chưa batching thân heo, chỉ mới instanced bóng chân), số tam giác lên tới `~2.25M triangles` và JS Heap tới `434.73 MB` ở 40 heo sẽ rất rủi ro trên iPhone Safari / Android RAM 3–4GB — nơi dự án **chưa chạy test thiết bị thật (`UNTESTED`)**.

---

## PHẦN X. DANH MỤC 15 LỖI, ĐIỂM YẾU, NỢ KỸ THUẬT & NGUYÊN NHÂN BỎ GAME

| ID | Mức độ | Phân loại | Vấn đề cụ thể & Bằng chứng | Trạng thái |
| :--- | :---: | :--- | :--- | :--- |
| **AUD-01** | `CRITICAL` | Ops / Deploy | Live Production `PID 22972` chạy build từ `13/12`, lệch hẳn so với Git `c23285d` và Wave 219; người chơi test link live vẫn gặp UX cũ. | `Đang có lỗi` (chờ deploy an toàn) |
| **AUD-02** | `CRITICAL` | Gameplay 3D | Z3 Crop, Z4 Aqua, Z5 Sanctuary bị "nhốt" trong Modal 2D; không trồng/thả cá/trưng bày heo động trực tiếp trên địa hình 3D. | `Chưa triển khai` |
| **AUD-03** | `CRITICAL` | Economy | Siêu lạm phát Vàng (`54.100G` tổng sink cố định so với `~12.000G` lãi/con Celestial) & thiếu vòng lặp tiêu thụ cuối game. | `Đang có lỗi` (thiết kế cân bằng) |
| **AUD-04** | `HIGH` | FTUE Pacing | 10 phút đầu ở `c23285d` bị phẳng vì heo khởi đầu no/sạch (`85–90`) & tụt chậm. *(Wave 219 đã hạ starter 52/40 + thêm Táo Vàng 3D nhưng chưa deploy).* | `Đang phát triển` (Wave 219) |
| **AUD-05** | `HIGH` | Monetization | Cổng thanh toán (`VNPay/MoMo/Stripe`), OAuth thật & Quảng cáo SDK chạy Sandbox/Mock; 2 bảng giá Gem `cosmetics.ts` (`95/260/560/1200`) lệch `payments.ts` (`120/350/800`). | `Chưa tích hợp` + `Đang có lỗi` (lệch giá) |
| **AUD-06** | `HIGH` | Fairness | Ở `c23285d`, xem QC miễn phí 15p được buff Quản Gia đi lai liên tục gây mất công bằng. *(Wave 219 đã khóa HTTP 410 & đổi thành trial 3 ngày).* | `Đang phát triển` (Wave 219) |
| **AUD-07** | `HIGH` | UI / Onboarding | HUD nhiều chữ/badge; thiếu Guided Spotlight chỉ tay thẳng vào nút Sinh Sản / Bán / Quà trên màn hình thật. | `Đang có lỗi` / `Chưa triển khai` |
| **AUD-08** | `HIGH` | Audio | `audio/manifest.json` trống, chạy 100% Web Audio synth đơn điệu. | `Chưa triển khai` |
| **AUD-09** | `HIGH` | Mobile QA | Chưa test máy thật (`UNTESTED`); `2.25M triangles` & `434MB heap` tiềm ẩn rủi ro trên mobile tầm trung. | `UNKNOWN` |
| **AUD-10** | `HIGH` | Economy | Dư thừa Gem F2P (`~60–130 Gems/ngày` nếu tích cực lai hiếm + Share + Quests), giảm động lực nạp IAP. | `Đang có lỗi` |
| **AUD-11** | `MEDIUM` | Social | Thiếu Friend list 2 chiều, Chat Bang hội/DM, và Chợ giao dịch/đấu giá P2P. | `Chưa triển khai` |
| **AUD-12** | `MEDIUM` | Progression | Player Level 1–50 không mở khóa nội dung mới; Trạm 3D Lv.1–4 ở `c23285d` không đổi hình rõ rệt *(Wave 219 đã sửa phần Trạm 3D)*. | `Đang có lỗi` (Level) / `Đang phát triển` (Trạm) |
| **AUD-13** | `MEDIUM` | Architecture | `luckyDropCooldownMap` lưu trên RAM Node (`game.ts`) và SQLite single-node hạn chế khả năng scale ngang nhiều server. | Rủi ro kỹ thuật |
| **AUD-14** | `MEDIUM` | Breeding | Giới tính `M/F` chưa tham gia logic lai; chưa xem được cây gia phả đa đời của 1 bé heo. | Hạn chế thiết kế |
| **AUD-15** | `LOW` | Tech Debt | Còn `pixi.js` thừa trong `client/package.json`; tài liệu `GAME_DESIGN_DOCUMENT.md`, `PROJECT_STATUS.md`, `QA_REPORT.md` chưa cập nhật theo `c23285d`. | Nợ kỹ thuật |

### 5 Nguyên nhân Chính Dẫn Tới Churn (Bỏ Game)
1. **Choáng ngợp 5 phút đầu** vì nhiều nút/chữ và thiếu tutorial chỉ tay từng bước.
2. **Đứt gãy giữa 3D và Modal:** Kỳ vọng game nông trại 3D nhưng trồng cây/nuôi cá/nhiệm vụ lại thao tác qua popup 2D.
3. **Thiếu chuỗi liên kết sản xuất:** Crop & Aqua không tạo nguyên liệu nấu ăn/chế biến/giao đơn hàng cho heo.
4. **Cạn mục tiêu sau 66/66 loài (Endgame Cliff):** Vàng/Gem thừa, Level 50 vô thưởng vô phạt, Guild thiếu chat & hoạt động cạnh tranh.
5. **Âm thanh synth đơn điệu** làm giảm cảm xúc "cozy" thư giãn.

---

## PHẦN XI. ĐỊNH HƯỚNG MỞ RỘNG THÀNH THẾ GIỚI FARMING ĐA LĨNH VỰC

| Lĩnh vực | Đã duyệt định hướng | Đang nghiên cứu / Có sẵn nền tảng | Ý tưởng mới đề xuất cho GDD 2.0 |
| :--- | :--- | :--- | :--- |
| **Chăn nuôi heo** | Giữ 66 loài + 6 bậc hiếm + Dragon V5.2 | `STAGE4_EXPANSION_PROPOSAL.md`: **9 loài (`PROP-001..009`)** | Hệ thống **Nâng Sao / Phẩm chất cá thể**, **Cây gia phả**, cá tính & cốt truyện từng loài |
| **Đa loài vật nuôi** | Quy hoạch mở rộng Zone 2 / Zone 6 | Chưa có model/code ngoài heo (`NOT IMPLEMENTED`) | Mở khóa **Gà/Vịt (trứng), Bò/Cừu (sữa, len)** theo Player Level (`10, 15, 20`) |
| **Trồng trọt Z3** | Concept A Zone 3 Crop Farm | `crops.ts`, `CropFarmModal`, `h06` Nhà kính, `h07` Kho | Bấm **gieo/tưới/thu trực tiếp trên luống 3D**, biến Nhà kính thành nơi trồng cây đột biến, trả về **nguyên liệu thô** |
| **Thủy sản & Câu cá Z4** | Hồ tương tác Concept A Zone 4 | `aqua.ts`, `AquaFarmModal`, `h08` Chòi câu, 4 hồ | Cá/tôm/trai **bơi động 3D**, thêm **Mini-game Câu cá 3D** tại chòi `h08` |
| **Chế biến & Kho** | Tầm nhìn dài hạn Stage 3 | `Chưa triển khai` (`NOT IMPLEMENTED`) | **Xưởng Chế Biến / Bếp Nông Trại** (Bột, Bánh, Sữa, Thức ăn VIP) & **Kho Silo (`h02`, `h07`)** có giới hạn nâng cấp bằng Vàng |
| **Thương mại & P2P** | Tầm nhìn dài hạn Stage 3 | Mới có nút bán heo trực tiếp | **Bảng Đơn Hàng NPC / Xe tải giao hàng** + **Chợ Đấu Giá P2P** (thu thuế 5–10% làm Gold Sink chống lạm phát) |
| **Thánh địa Z5** | 4 phân khu Epic → Celestial | `sanctuary.ts`, `SanctuaryModal`, 4 cảnh quan `h09–h12` | Hiển thị **động đúng heo người chơi gán** lên 4 bục 3D, khách thăm xem và Like trực tiếp |
| **Tùy biến bản đồ** | Giữ 6 Zone `72m × 56m` | 9 Themes + 14 Props vị trí cố định | Mở **Anchor Slots trang trí tự chọn vị trí** trong Zone 1/2/6 mà vẫn nhẹ VRAM |

---

## PHẦN XII. PHÂN TÍCH TRẢI NGHIỆM GIẢ LẬP 3 NHÓM NGƯỜI CHƠI

> ⚠️ **Lưu ý bắt buộc:** Phân tích dưới đây là **đánh giá giả lập (Simulated Evaluation)** từ mã nguồn, bảng thông số cân bằng và ghi chú playtest nội bộ — **KHÔNG phải số liệu khảo sát người chơi thực tế trên production** (`UNKNOWN`).

### 1. Người chơi Mới (0–30 Phút Đầu)
- **Ấn tượng ban đầu:** Hài lòng về hình ảnh 3D Concept A, heo chibi dễ thương, mượt 60 FPS; nhưng hơi rối mắt vì nhiều icon trên màn dọc và nhạc synth đơn điệu.
- **Dễ hiểu / Khó hiểu:** Chạm nựng 5 lần rất dễ hiểu; nhưng icon Sinh Sản & Bán Heo (nếu không mở QuickGuide) dễ gây phân vân vì thiếu mũi tên spotlight dẫn tay.
- **Hấp dẫn nhất:** Petting Fever 5 chạm, nhặt Táo Vàng 3D *(Wave 219)*, và lần lai tạo đầu tiên ra `Heo Gấu Trúc` / `Heo Tiểu Thư` kèm hiệu ứng pháo hoa.
- **Lúc bắt đầu chán:** Phút thứ 8–12 (ở `c23285d`) khi hết lượt Hứng Táo, heo đã no sạch và trứng đầu tiên đang đếm ngược, bị đẩy sang mở nhiều Modal 2D.
- **Lý do ở lại / bỏ:** Ở lại để mở trứng đầu và ngắm chuồng `GM`; bỏ nếu bị ngợp nút chữ và mệt tai với âm thanh synth.

### 2. Người chơi Thường xuyên (Ngày 3–14)
- **Ấn tượng:** Hiểu cơ chế công thức 60 loài, biết tận dụng **3 lượt Lai Ké/ngày** tại chuồng `GM`/hàng xóm kết hợp Thuốc Đột Biến để nhảy bậc độ hiếm.
- **Dễ / Khó hiểu:** Thuần thục quy trình, nhưng đôi khi thấy lấn cấn vì `ShopModal`, `StoreModal`, `GachaModal` tách rời và `Heo Quản Gia` với `Helper Pass` chồng chéo công dụng.
- **Hấp dẫn nhất:** Săn `Breeding Bounty Tuần`, lên dần Epic/Legendary có hào quang đẹp, đổi Theme chuồng và thi `Fashion Show`.
- **Lúc bắt đầu chán:** Ngày 7–10 trở đi khi 5 Daily Quests lặp lại y hệt mỗi ngày, còn Crop/Aqua dù lời nhưng giống "bấm bảng tính Excel" trong Modal chứ không phải làm vườn 3D; Guild không có chat.
- **Lý do ở lại / bỏ:** Ở lại vì mục tiêu đủ 66 loài và nhận heo Ngày 7; bỏ vì vòng lặp thao tác Modal trở nên máy móc.

### 3. Người chơi Lâu năm / Collector (Ngày 30+)
- **Ấn tượng:** Nắm toàn bộ hệ thống, sở hữu nhiều Mythic & Celestial (Thanh Long V5.2), max `20–22` ô chuồng và `Lv.5` cả 3 Trạm.
- **Hấp dẫn nhất:** Trưng bày dàn heo hiếm diễu hành, phối đồ chụp PhotoBooth, cày nốt loài Event/Gacha.
- **Lúc bắt đầu chán (Rất mạnh):** Ngay sau khi đạt `60–66/66` loài — Vàng thừa hàng chục nghìn không còn sink tiêu (`54.100G` tổng sink đã xong hết), Gem F2P tích dư, Level 50 vô thưởng vô phạt, Zone 6 vẫn khóa, không có Chợ P2P hay Guild War.
- **Lý do ở lại / bỏ:** Ở lại nếu thích Fashion Show / giữ top Guild; bỏ nếu không có cập nhật Endgame (Chế biến, Đa loài, Thương mại P2P).

---

## PHẦN XIII. ĐÁNH GIÁ TỔNG THỂ & MA TRẬN HÀNH ĐỘNG GDD 2.0

### Top 10 Điểm Mạnh Lớn Nhất
1. Tài sản 3D 66 loài + 53 outfit Draco GLB + Thanh Long V5.2 Option A (`0.63 MiB`) rất đẹp và rõ 6 bậc độ hiếm.
2. Hiệu năng WebGL tối ưu tốt trên benchmark (`60 FPS` tới 40 heo, `252.4` draw calls), hỗ trợ mượt Portrait `390x844`.
3. Backend Express + SQLite WAL (`57` bảng) nguyên tử, chống race condition 15x trên mọi giao dịch cốt lõi.
4. Hệ thống 60 công thức lai tạo an toàn kinh tế (chặn đột biến rác, cân bằng tỷ lệ kế thừa theo chênh lệch độ hiếm).
5. Khung LiveOps đầy đủ: Check-in 7 ngày, Daily/Weekly Quests, Bounty, Achievements, Piggy Pass 25 bậc, Fair Pity Gacha 10/50, Event, Hứng Táo, PhotoBooth.
6. Cơ chế Lai Ké hàng xóm thông minh (3 lượt/ngày + chia 30% phí qua Hòm Thư).
7. Quy hoạch sẵn bản đồ 6 Zone `72m × 56m` (`9×7 chunks`) dễ mở rộng đa lĩnh vực.
8. Bộ kiểm thử tự động mạnh (`verify:all` 7 cổng, `test:e2e` 19/19, `verify-multi-viewport-ui` 23/23).
9. Đa nền tảng trên một codebase (Web, Mobile Browser, PWA, CI Android AAB / iOS IPA).
10. Wave 219 đã kịp sửa đúng các vấn đề playtest thực tế (Trạm 3D 3 bậc, bỏ lỗ hổng QC Quản Gia, Táo Vàng 3D, GM Top 20).

### Top 10 Điểm Yếu Lớn Nhất
1. Z3 Crop, Z4 Aqua, Z5 Sanctuary bị nhốt trong Modal 2D, chưa tương tác 3D trực tiếp.
2. Lạm phát Vàng & dư thừa Gem F2P nghiêm trọng ở mid–late game (`54.100G` tổng sink quá bé).
3. Thiếu chuỗi chế biến, kho giới hạn & đơn hàng để liên kết Nông nghiệp ↔ Thủy sản ↔ Chăn nuôi.
4. Thanh toán thật, OAuth thật & Quảng cáo SDK mới ở mức Sandbox/Mock + lệch 2 bảng giá Gem.
5. Thiếu Guided Interactive Spotlight Tutorial dẫn tay người mới.
6. Kho âm thanh `manifest.json` trống, dùng 100% synth lập trình đơn điệu.
7. Live Production `PID 22972` chưa đồng bộ với repo `c23285d` và Wave 219.
8. Chưa kiểm thử trên iPhone/Android thật (`2.25M triangles` & `434MB heap` là ẩn số lớn).
9. Player Level 1–50 & Giới tính heo chưa mang lại tác động gameplay thực sự.
10. Social thiếu Friend list 2 chiều, Chat Bang hội và Chợ giao dịch P2P.

### Top 10 Vấn Đề Cần Sửa Trước (Thứ tự Ưu tiên GDD 2.0)
1. Đưa Z3 Crop, Z4 Aqua, Z5 Sanctuary từ Modal ra tương tác 3D trực tiếp (cây mọc, cá bơi, bục trưng bày động).
2. Tái cân bằng Kinh tế (giảm nguồn Vàng/Gem miễn phí thái quá + bổ sung Sink tuần hoàn).
3. Nối vòng lặp khép kín: Trồng trọt + Thủy sản → Nguyên liệu → Xưởng Chế Biến → Nuôi heo & Đơn hàng.
4. Xây FTUE Guided Spotlight chỉ tay 3 phút đầu.
5. Nạp bộ BGM/SFX thật (royalty-free/thu âm) vào `manifest.json`.
6. Gắn phần thưởng mở khóa tính năng/đất/công thức theo Player Level 1–50.
7. Hợp nhất hoặc tách bạch rạch ròi `Heo Quản Gia` vs `Helper Pass` + thống nhất 1 bảng giá Gem IAP.
8. Deploy bản đã kiểm định (`c23285d` + Wave 219 sau commit) lên Production/VPS an toàn.
9. Tinh giản HUD & gộp bớt Modal rời rạc cho màn hình dọc `390x844`.
10. Thêm vòng lặp Endgame (Nâng sao cá thể, Chợ P2P có thuế, Guild Co-op Order).

### Ma trận Quyết định GDD 2.0
- **NÊN GIỮ NGUYÊN:** 66 loài + 6 bậc độ hiếm + Dragon V5.2 Option A; Bản đồ Concept A 6 Zone `72m × 56m`; Lai Ké 30%; Petting Fever; Hũ Heo Đất; Breeding Bounty; Fair Pity Gacha 10/50; Server-authoritative SQLite & bộ test tự động.
- **NÊN CẢI THIỆN:** Z3/Z4/Z5 lên 3D trực tiếp; Cân bằng Vàng/Gem; FTUE chỉ tay; Âm thanh thật; Level 1–50; Social (Chat/Friend); Tối ưu `BatchedMesh` & tam giác cho mobile thật.
- **NÊN CÂN NHẮC LOẠI BỎ / GỘP:** Gộp `Heo Quản Gia` & `Helper Pass` (hoặc phân tách rõ vai trò); Xóa `pixi.js` thừa & chuẩn hóa 1 bảng giá IAP duy nhất; Gộp các Modal nhiệm vụ rời rạc thành 1 Sổ Nhiệm Vụ theo tab; Bỏ việc Z3/Z4 in thẳng tiền mặt mà chuyển sang trả nguyên liệu.
- **CÒN THIẾU QUAN TRỌNG NHẤT:** Xưởng Chế Biến + Kho Silo giới hạn; Bảng Đơn Hàng NPC & Chợ P2P; FTUE Spotlight; Cổng thanh toán/Ad SDK/VPS chính thức; Nội dung Endgame & cốt truyện 66 loài.


---

## PHẦN XIV. PHỤ LỤC DỮ LIỆU GỐC TRÍCH XUẤT TỪ MÃ NGUỒN (COMPLETE APPENDICES)

### PHỤ LỤC A. DANH SÁCH ĐẦY ĐỦ 66 LOÀI HEO HIỆN CÓ (`server/src/seed.ts`)

Phân bổ: `common=4`, `uncommon=4`, `rare=6`, `epic=20`, `legendary=12`, `mythic=10`, `celestial=10` (**Tổng = 66 loài**; `6` loài mua trực tiếp tại Shop).

| # | `speciesId` | Tên Tiếng Việt | Độ Hiếm | Mua Shop (G) | Bán Cơ Bản (G) | Shop |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | `heo_hong` | Heo Hồng Mũm Mĩm | `common` | 100 | 65 | Có |
| 2 | `heo_sua` | Heo Bò Sữa | `uncommon` | 160 | 80 | Có |
| 3 | `heo_dau` | Heo Dâu Tây | `uncommon` | 180 | 92 | Có |
| 4 | `heo_vang` | Heo Mơ Vàng | `common` | 130 | 86 | Có |
| 5 | `heo_xam` | Heo Đám Mây Xám | `common` | 120 | 78 | Có |
| 6 | `heo_cam` | Heo Quýt Ngọt | `common` | 140 | 92 | Có |
| 7 | `heo_panda` | Heo Gấu Trúc | `rare` | — | 320 | Không |
| 8 | `heo_matcha` | Heo Trà Xanh | `uncommon` | — | 340 | Không |
| 9 | `heo_socola` | Heo Sô-cô-la | `uncommon` | — | 350 | Không |
| 10 | `heo_nong_dan` | Heo Bác Nông Dân | `rare` | — | 330 | Không |
| 11 | `heo_tieu_thu` | Heo Tiểu Thư Nơ Hồng | `rare` | — | 360 | Không |
| 12 | `heo_bang_gia` | Heo Băng Giá | `rare` | — | 370 | Không |
| 13 | `heo_thien_than` | Heo Thiên Thần | `epic` | — | 680 | Không |
| 14 | `heo_ac_quy` | Heo Tiểu Ác Quỷ | `epic` | — | 700 | Không |
| 15 | `heo_phi_hanh_gia` | Heo Phi Hành Gia | `epic` | — | 750 | Không |
| 16 | `heo_hoang_tu` | Heo Hoàng Tử | `epic` | — | 780 | Không |
| 17 | `heo_trung_thu` | Heo Đèn Lồng Trung Thu | `epic` | — | 760 | Không |
| 18 | `heo_rong_lua` | Heo Hỏa Long Vương | `legendary` | — | 1600 | Không |
| 19 | `heo_than_tai` | Heo Thần Tài Vàng Ròng | `legendary` | — | 1850 | Không |
| 20 | `heo_cau_vong` | Heo Kỳ Lân Cầu Vồng | `legendary` | — | 2000 | Không |
| 21 | `heo_shiba` | Heo Hóa Trang Cún Shiba | `rare` | — | 420 | Không |
| 22 | `heo_tra_sua` | Heo Trà Sữa Trân Châu | `epic` | — | 850 | Không |
| 23 | `heo_mochi_dau` | Heo Bánh Mochi Dâu Tây | `epic` | — | 880 | Không |
| 24 | `heo_meo_may_man` | Heo Mèo Thần Tài | `legendary` | — | 2100 | Không |
| 25 | `heo_nu_hoang_tra_sua` | Heo Nữ Hoàng Trân Châu Vàng | `legendary` | — | 1900 | Không |
| 26 | `heo_tien_hoa_anh_dao` | Heo Tiên Hoa Anh Đào | `legendary` | — | 1900 | Không |
| 27 | `heo_phi_hanh_gia_meo` | Heo Phi Hành Gia Mèo | `legendary` | — | 1900 | Không |
| 28 | `heo_lan_su_rong` | Heo Lân Sư Rồng | `epic` | — | 850 | Không |
| 29 | `heo_tho_ngoc` | Heo Thỏ Ngọc Cung Trăng | `legendary` | — | 1950 | Không |
| 30 | `heo_banh_macaron` | Heo Bếp Trưởng Macaron | `rare` | — | 380 | Không |
| 31 | `heo_ca_phe_sua` | Heo Cà Phê Sữa Đá | `epic` | — | 820 | Không |
| 32 | `heo_hoang_de_banh_quy` | Heo Hoàng Đế Bánh Quy | `legendary` | — | 1950 | Không |
| 33 | `heo_may_keo_bong` | Heo Mây Kẹo Bông | `epic` | — | 860 | Không |
| 34 | `heo_rong_vang_hoang_hon` | Heo Rồng Vàng Hoàng Hôn | `legendary` | — | 2050 | Không |
| 35 | `heo_thien_nga_trang` | Heo Thiên Nga Trắng | `epic` | — | 880 | Không |
| 36 | `heo_su_tu_nho` | Heo Sư Tử Nhí | `legendary` | — | 2050 | Không |
| 37 | `heo_chim_canh_cut` | Heo Chim Cánh Cụt | `epic` | — | 890 | Không |
| 38 | `heo_ky_lan_bien` | Heo Kỳ Lân Biển Cả | `mythic` | — | 2100 | Không |
| 39 | `heo_hoa_huong_duong` | Heo Hoa Hướng Dương | `epic` | — | 900 | Không |
| 40 | `heo_hoang_dao_rong` | Heo Hoàng Đạo Kim Long | `mythic` | — | 2150 | Không |
| 41 | `heo_tuong_quan` | Heo Tiểu Tướng Quân | `epic` | — | 920 | Không |
| 42 | `heo_vu_tru_tinh_van` | Heo Tinh Vân Vũ Trụ | `celestial` | — | 2200 | Không |
| 43 | `heo_hiep_si` | Heo Hiệp Sĩ Hoàng Kim | `epic` | — | 750 | Không |
| 44 | `heo_noel_tuyet` | Heo Ông Già Noel Tuyết | `legendary` | — | 1600 | Không |
| 45 | `heo_phu_thuy` | Heo Phù Thủy Bóng Đêm | `epic` | — | 780 | Không |
| 46 | `heo_phuong_hoang` | Heo Phượng Hoàng Lửa | `mythic` | — | 1700 | Không |
| 47 | `heo_ky_si_bang` | Heo Kỵ Sĩ Băng Giá | `epic` | — | 810 | Không |
| 48 | `heo_than_rung` | Heo Thần Rừng Cổ Thụ | `mythic` | — | 1850 | Không |
| 49 | `heo_rong_ngoc` | Heo Rồng Ngọc Lục Bảo | `epic` | — | 850 | Không |
| 50 | `heo_thien_su` | Heo Thiên Sứ Ánh Sáng | `celestial` | — | 1900 | Không |
| 51 | `heo_ho_phach` | Heo Hổ Phách Cổ Đại | `epic` | — | 860 | Không |
| 52 | `heo_ngan_ha` | Heo Ngân Hà Vũ Trụ | `celestial` | — | 1950 | Không |
| 53 | `heo_thai_duong` | Heo Thái Dương Thần Thú | `mythic` | — | 2600 | Không |
| 54 | `heo_chi_ton_vu_tru` | Heo Chí Tôn Khởi Nguyên | `celestial` | — | 3800 | Không |
| 55 | `heo_ngoc_bich` | Heo Ngọc Bích Hoàng Gia | `epic` | — | 900 | Không |
| 56 | `heo_huyen_thoai_rong_bang` | Heo Băng Long Chí Tôn | `celestial` | — | 3900 | Không |
| 57 | `heo_ho_ly_tinh` | Heo Hồ Ly Chín Đuôi | `mythic` | — | 2700 | Không |
| 58 | `heo_thien_ha_ky_lan` | Heo Thiên Hà Kỳ Lân | `celestial` | — | 4000 | Không |
| 59 | `heo_tien_ca_ngoc` | Heo Tiên Cá Ngọc Trai | `mythic` | — | 2800 | Không |
| 60 | `heo_chien_than_khong_gian` | Heo Chiến Thần Không Gian | `celestial` | — | 4200 | Không |
| 61 | `heo_huyen_vu` | Heo Huyền Vũ Băng Thạch | `mythic` | — | 2900 | Không |
| 62 | `heo_hoang_kim_thanh_long` | Heo Hoàng Kim Thánh Long | `celestial` | — | 4400 | Không |
| 63 | `heo_bach_ho` | Heo Bạch Hổ Lôi Thần | `mythic` | — | 3000 | Không |
| 64 | `heo_nu_than_anh_sang` | Heo Nữ Thần Ánh Sáng | `celestial` | — | 4500 | Không |
| 65 | `heo_chu_tuoc` | Heo Chu Tước Lửa Thiêng | `mythic` | — | 3100 | Không |
| 66 | `heo_thai_cuc_than_thu` | Heo Thái Cực Thần Thú | `celestial` | — | 4600 | Không |

---

### PHỤ LỤC B. DANH SÁCH ĐẦY ĐỦ 60 CÔNG THỨC LAI TẠO & 9 ĐỀ XUẤT (`breeding/genetics/breeding_matrix.json`)

| Mã | Bố / Mẹ A | Bố / Mẹ B | Đời Con (Độ Hiếm) | Cần Thuốc Đột Biến | Weight | Ấp Trứng |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| `BF-001` | `heo_sua` (Bò Sữa) | `heo_xam` (Đám Mây Xám) | `heo_panda` (Gấu Trúc — `rare`) | Không | 65 | 300s |
| `BF-002` | `heo_dau` (Dâu Tây) | `heo_vang` (Mơ Vàng) | `heo_matcha` (Trà Xanh — `uncommon`) | Không | 65 | 20s |
| `BF-003` | `heo_sua` (Bò Sữa) | `heo_cam` (Quýt Ngọt) | `heo_socola` (Sô-cô-la — `uncommon`) | Không | 65 | 20s |
| `BF-004` | `heo_hong` (Hồng Mũm Mĩm) | `heo_vang` (Mơ Vàng) | `heo_nong_dan` (Bác Nông Dân — `rare`) | Không | 65 | 300s |
| `BF-005` | `heo_hong` (Hồng Mũm Mĩm) | `heo_dau` (Dâu Tây) | `heo_tieu_thu` (Tiểu Thư Nơ Hồng — `rare`) | Không | 65 | 300s |
| `BF-006` | `heo_xam` (Đám Mây Xám) | `heo_sua` (Bò Sữa) | `heo_bang_gia` (Băng Giá — `rare`) | Không | 50 | 300s |
| `BF-007` | `heo_xam` (Đám Mây Xám) | `heo_dau` (Dâu Tây) | `heo_bang_gia` (Băng Giá — `rare`) | Không | 60 | 300s |
| `BF-008` | `heo_hong` (Hồng Mũm Mĩm) | `heo_sua` (Bò Sữa) | `heo_tieu_thu` (Tiểu Thư Nơ Hồng — `rare`) | Không | 55 | 300s |
| `BF-009` | `heo_tieu_thu` | `heo_panda` | `heo_thien_than` (Thiên Thần — `epic`) | Không | 60 | 1200s |
| `BF-010` | `heo_tieu_thu` | `heo_matcha` | `heo_thien_than` (Thiên Thần — `epic`) | Không | 60 | 1200s |
| `BF-011` | `heo_socola` | `heo_bang_gia` | `heo_ac_quy` (Tiểu Ác Quỷ — `epic`) | Không | 60 | 1200s |
| `BF-012` | `heo_bang_gia` | `heo_panda` | `heo_phi_hanh_gia` (Phi Hành Gia — `epic`) | Không | 60 | 1200s |
| `BF-013` | `heo_nong_dan` | `heo_tieu_thu` | `heo_hoang_tu` (Hoàng Tử — `epic`) | Không | 60 | 1200s |
| `BF-014` | `heo_cam` | `heo_matcha` | `heo_trung_thu` (Đèn Lồng Trung Thu — `epic`) | Không | 55 | 1200s |
| `BF-015` | `heo_nong_dan` | `heo_socola` | `heo_trung_thu` (Đèn Lồng Trung Thu — `epic`) | Không | 60 | 1200s |
| `BF-016` | `heo_ac_quy` | `heo_trung_thu` | `heo_rong_lua` (Hỏa Long Vương — `legendary`) | Không | 55 | 2700s |
| `BF-017` | `heo_hoang_tu` | `heo_trung_thu` | `heo_than_tai` (Thần Tài Vàng Ròng — `legendary`) | Không | 55 | 2700s |
| `BF-018` | `heo_thien_than` | `heo_phi_hanh_gia` | `heo_cau_vong` (Kỳ Lân Cầu Vồng — `legendary`) | Không | 55 | 2700s |
| `BF-019` | `heo_thien_than` | `heo_ac_quy` | `heo_cau_vong` (Kỳ Lân Cầu Vồng — `legendary`) | **Có** | 65 | 2700s |
| `BF-020` | `heo_vang` | `heo_sua` | `heo_shiba` (Cún Shiba — `rare`) | Không | 60 | 300s |
| `BF-021` | `heo_socola` | `heo_matcha` | `heo_tra_sua` (Trà Sữa Trân Châu — `epic`) | Không | 60 | 1200s |
| `BF-022` | `heo_tieu_thu` | `heo_dau` | `heo_mochi_dau` (Bánh Mochi Dâu Tây — `epic`) | Không | 60 | 1200s |
| `BF-023` | `heo_hoang_tu` | `heo_shiba` | `heo_meo_may_man` (Mèo Thần Tài — `legendary`) | **Có** | 55 | 2700s |
| `BF-024` | `heo_matcha` | `heo_vang` | `heo_banh_macaron` (Bếp Trưởng Macaron — `rare`) | Không | 60 | 300s |
| `BF-025` | `heo_socola` | `heo_nong_dan` | `heo_ca_phe_sua` (Cà Phê Sữa Đá — `epic`) | Không | 60 | 1200s |
| `BF-026` | `heo_socola` | `heo_tra_sua` | `heo_ca_phe_sua` (Cà Phê Sữa Đá — `epic`) | Không | 60 | 1200s |
| `BF-027` | `heo_hoang_tu` | `heo_mochi_dau` | `heo_hoang_de_banh_quy` (Hoàng Đế Bánh Quy — `legendary`) | Không | 55 | 2700s |
| `BF-028` | `heo_ca_phe_sua` | `heo_banh_macaron` | `heo_hoang_de_banh_quy` (Hoàng Đế Bánh Quy — `legendary`) | **Có** | 65 | 2700s |
| `BF-029` | `heo_thien_than` | `heo_banh_macaron` | `heo_thien_nga_trang` (Thiên Nga Trắng — `epic`) | Không | 60 | 1200s |
| `BF-030` | `heo_hoang_tu` | `heo_shiba` | `heo_su_tu_nho` (Sư Tử Nhí — `legendary`) | **Có** | 60 | 2700s |
| `BF-031` | `heo_bang_gia` | `heo_sua` | `heo_chim_canh_cut` (Chim Cánh Cụt — `epic`) | Không | 60 | 1200s |
| `BF-032` | `heo_cau_vong` | `heo_bang_gia` | `heo_ky_lan_bien` (Kỳ Lân Biển Cả — `mythic`) | **Có** | 60 | 4500s |
| `BF-033` | `heo_vang` | `heo_matcha` | `heo_hoa_huong_duong` (Hoa Hướng Dương — `epic`) | Không | 60 | 1200s |
| `BF-034` | `heo_rong_lua` | `heo_than_tai` | `heo_hoang_dao_rong` (Hoàng Đạo Kim Long — `mythic`) | **Có** | 60 | 4500s |
| `BF-035` | `heo_nong_dan` | `heo_hoang_tu` | `heo_tuong_quan` (Tiểu Tướng Quân — `epic`) | Không | 60 | 1200s |
| `BF-036` | `heo_phi_hanh_gia` | `heo_cau_vong` | `heo_vu_tru_tinh_van` (Tinh Vân Vũ Trụ — `celestial`) | **Có** | 60 | 7200s |
| `BF-037` | `heo_tuong_quan` | `heo_hoang_tu` | `heo_hiep_si` (Hiệp Sĩ Hoàng Kim — `epic`) | Không | 65 | 1200s |
| `BF-038` | `heo_bang_gia` | `heo_trung_thu` | `heo_noel_tuyet` (Ông Già Noel Tuyết — `legendary`) | **Có** | 60 | 2700s |
| `BF-039` | `heo_ac_quy` | `heo_vu_tru_tinh_van` | `heo_phu_thuy` (Phù Thủy Bóng Đêm — `epic`) | Không | 65 | 1200s |
| `BF-040` | `heo_rong_lua` | `heo_thien_than` | `heo_phuong_hoang` (Phượng Hoàng Lửa — `mythic`) | **Có** | 60 | 4500s |
| `BF-041` | `heo_bang_gia` | `heo_hiep_si` | `heo_ky_si_bang` (Kỵ Sĩ Băng Giá — `epic`) | Không | 65 | 1200s |
| `BF-042` | `heo_hoa_huong_duong` | `heo_matcha` | `heo_than_rung` (Thần Rừng Cổ Thụ — `mythic`) | **Có** | 60 | 4500s |
| `BF-043` | `heo_rong_lua` | `heo_matcha` | `heo_rong_ngoc` (Rồng Ngọc Lục Bảo — `epic`) | Không | 65 | 1200s |
| `BF-044` | `heo_thien_than` | `heo_than_tai` | `heo_thien_su` (Thiên Sứ Ánh Sáng — `celestial`) | **Có** | 60 | 7200s |
| `BF-045` | `heo_vang` | `heo_trung_thu` | `heo_ho_phach` (Hổ Phách Cổ Đại — `epic`) | Không | 65 | 1200s |
| `BF-046` | `heo_phi_hanh_gia` | `heo_vu_tru_tinh_van` | `heo_ngan_ha` (Ngân Hà Vũ Trụ — `celestial`) | **Có** | 60 | 7200s |
| `BF-047` | `heo_hoa_huong_duong` | `heo_phuong_hoang` | `heo_thai_duong` (Thái Dương Thần Thú — `mythic`) | Không | 55 | 4500s |
| `BF-048` | `heo_ngan_ha` | `heo_thien_su` | `heo_chi_ton_vu_tru` (Chí Tôn Khởi Nguyên — `celestial`) | **Có** | 50 | 7200s |
| `BF-049` | `heo_rong_ngoc` | `heo_tieu_thu` | `heo_ngoc_bich` (Ngọc Bích Hoàng Gia — `epic`) | Không | 60 | 1200s |
| `BF-050` | `heo_ky_si_bang` | `heo_ky_lan_bien` | `heo_huyen_thoai_rong_bang` (Băng Long Chí Tôn — `celestial`) | **Có** | 50 | 7200s |
| `BF-051` | `heo_phu_thuy` | `heo_shiba` | `heo_ho_ly_tinh` (Hồ Ly Chín Đuôi — `mythic`) | Không | 55 | 4500s |
| `BF-052` | `heo_cau_vong` | `heo_ngan_ha` | `heo_thien_ha_ky_lan` (Thiên Hà Kỳ Lân — `celestial`) | **Có** | 50 | 7200s |
| `BF-053` | `heo_ky_lan_bien` | `heo_ngoc_bich` | `heo_tien_ca_ngoc` (Tiên Cá Ngọc Trai — `mythic`) | Không | 55 | 4500s |
| `BF-054` | `heo_hiep_si` | `heo_vu_tru_tinh_van` | `heo_chien_than_khong_gian` (Chiến Thần Không Gian — `celestial`) | **Có** | 50 | 7200s |
| `BF-055` | `heo_ky_si_bang` | `heo_ho_phach` | `heo_huyen_vu` (Huyền Vũ Băng Thạch — `mythic`) | Không | 55 | 4500s |
| `BF-056` | `heo_hoang_dao_rong` | `heo_thien_su` | `heo_hoang_kim_thanh_long` (Hoàng Kim Thánh Long — `celestial`) | **Có** | 50 | 7200s |
| `BF-057` | `heo_su_tu_nho` | `heo_bang_gia` | `heo_bach_ho` (Bạch Hổ Lôi Thần — `mythic`) | Không | 55 | 4500s |
| `BF-058` | `heo_thien_su` | `heo_thai_duong` | `heo_nu_than_anh_sang` (Nữ Thần Ánh Sáng — `celestial`) | **Có** | 50 | 7200s |
| `BF-059` | `heo_phuong_hoang` | `heo_thai_duong` | `heo_chu_tuoc` (Chu Tước Lửa Thiêng — `mythic`) | Không | 55 | 4500s |
| `BF-060` | `heo_huyen_vu` | `heo_bach_ho` | `heo_thai_cuc_than_thu` (Thái Cực Thần Thú — `celestial`) | **Có** | 50 | 7200s |

**9 Concept Đề Xuất Mới (`Mới có thiết kế hoặc ý tưởng` — `docs/STAGE4_EXPANSION_PROPOSAL.md`):**
1. `PROP-001`: Heo Hồng + Bò Sữa → *Heo Đốm Sữa*
2. `PROP-002`: Heo Hổ Vằn + Heo Hồng → *Heo Hổ Con*
3. `PROP-003`: Heo Ong Vàng + Thỏ Trắng → *Heo Thỏ Ong*
4. `PROP-004`: Cướp Biển + Hiệp Sĩ → *Heo Hiệp Sĩ Hải Tặc*
5. `PROP-005`: Pháp Sư + Rồng → *Heo Rồng Pháp Sư*
6. `PROP-006`: Thiên Thần + Ác Quỷ → *Heo Song Sinh Ánh Sáng & Bóng Đêm*
7. `PROP-007`: Tuyết + Rừng Xanh → *Heo Tuyết Rừng*
8. `PROP-008`: Vàng + May Mắn → *Heo Vàng Cỏ Bốn Lá*
9. `PROP-009`: Vũ Trụ + Cầu Vồng → *Heo Thiên Hà Cầu Vồng*

---

### PHỤ LỤC C. DANH SÁCH 26 ROUTER / 129 API ENDPOINTS & 57 BẢNG SQLITE

#### 1. API Endpoints (`server/src/index.ts` & `server/src/routes/*.ts`)
- **Health (`index.ts`):** `GET /api/health`
- **Auth (`/api/auth` — 13):** `POST /register`, `POST /login`, `POST /guest`, `GET /me`, `GET /oauth/providers`, `GET /linked-accounts`, `GET /oauth/:provider/start`, `GET /oauth/google/callback`, `GET /oauth/facebook/callback`, `POST/GET /oauth/apple/callback`, `POST /oauth/dev-callback`, `DELETE /account`
- **Core Game (`/api` — 14):** `GET /catalog`, `GET /farm`, `POST /farm/ambiance`, `POST /pigs/buy`, `POST /pigs/:id/feed`, `POST /pigs/:id/clean`, `POST /pigs/:id/pet`, `POST /pigs/:id/collect-gift`, `POST /pigs/:id/rename`, `POST /pigs/sell-bulk`, `POST /pigs/:id/sell`, `POST /pigs/breed`, `POST /shop/buy-item`, `POST /farm/lucky-drop` *(Wave 219)*
- **Zone 3 Crops (`/api/crops` — 5):** `GET /`, `POST /plant`, `POST /water`, `POST /harvest`, `POST /unlock`
- **Zone 4 Aqua (`/api/aqua` — 5):** `GET /`, `POST /stock`, `POST /feed`, `POST /harvest`, `POST /unlock`
- **Zone 5 Sanctuary (`/api/sanctuary` — 3):** `GET /`, `POST /assign`, `POST /claim`
- **Stations (`/api/stations` — 2):** `GET /`, `POST /upgrade`
- **Butler (`/api/butler` — 5):** `GET /`, `POST /trial`, `POST /watch-ad` *(HTTP 410 ở Wave 219)*, `POST /buy-permanent`, `POST /auto-collect`
- **Hatchery (`/api/hatchery` — 3):** `GET /`, `POST /:eggId/watch-ad`, `POST /:eggId/hatch`
- **Retention (`/api/retention` — 6):** `GET /checkin`, `POST /checkin/claim`, `GET /quests`, `POST /quests/:questKey/claim`, `GET /piggy-bank`, `POST /piggy-bank/claim`
- **LiveOps (`/api` — 10):** `GET /pass/current`, `POST /pass/unlock`, `POST /pass/claim-all`, `GET /gacha/current`, `POST /gacha/buy-ticket`, `POST /gacha/pull`, `POST /gacha/exchange`, `GET /helper/current`, `POST /helper/activate`, `POST /farm/care-all`
- **Events (`/api` — 3):** `GET /events/current`, `POST /events/exchange`, `POST /events/global-claim`
- **Cosmetics & Store (`/api` — 7):** `GET /cosmetics/catalog`, `POST /cosmetics/buy`, `POST /cosmetics/equip-theme`, `POST /cosmetics/toggle-prop`, `POST /cosmetics/equip-pig`, `GET /store/catalog`, `POST /store/sandbox-purchase`
- **Payments (`/api/payments` — 2):** `POST /checkout`, `POST /webhook/:provider`
- **Social (`/api/social` — 10):** `GET /live-stream` *(SSE)*, `GET /players`, `GET /visitors`, `GET /farm/:userId`, `POST /farm/:userId/interact`, `POST /farm/:userId/send-gift`, `GET /showcase`, `POST /showcase/:speciesId/vote`, `GET/POST /guestbook/:userId`
- **Guilds (`/api/guilds` — 6):** `GET /`, `POST /create`, `POST /:guildId/join`, `POST /leave`, `POST /contribute`, `POST /claim-weekly`
- **Fashion & Titles (`/api` — 5):** `GET/POST /titles*`, `GET /fashion/current`, `POST /fashion/enter`, `POST /fashion/vote`
- **Bounty (`/api/bounty` — 2):** `GET /`, `POST /claim`
- **Minigames (`/api/minigames` — 4):** `GET /catch`, `POST /catch/start`, `POST /catch/claim`, `POST /catch/ad-play`
- **Achievements (`/api` — 2):** `GET /achievements`, `POST /achievements/:id/claim`
- **Onboarding (`/api` — 2):** `GET /onboarding`, `POST /onboarding/:stepKey/claim`
- **Mail (`/api` — 3):** `GET /mail`, `POST /mail/claim-all`, `POST /mail/:id/claim`
- **Gem Perks (`/api/perks` — 3):** `GET /`, `POST /referral/redeem`, `POST /daily-share`
- **Activity Log (`/api` — 1):** `GET /activity-logs`
- **Telemetry (`/api/telemetry` — 2):** `POST /event`, `GET /summary`
- **Admin (`/api/admin` — 8):** `POST /upload-skin`, `POST/PUT /species*`, `POST/DELETE /recipes*`, `GET /analytics`, `POST /analytics/snapshot`, `POST /mail/broadcast`
- **Legal (`/` — 3):** `GET /privacy`, `GET /terms`, `GET /delete-account`

#### 2. 57 Bảng SQLite (`server/data/un-in.db`)
- **Tài khoản & Cốt lõi (9):** `users`, `user_oauth_accounts`, `pig_species`, `breeding_recipes`, `user_pigs`, `user_eggs`, `user_inventory`, `user_collection`, `user_stats`
- **Chuồng & Đa lĩnh vực (6):** `barn_stations`, `crop_plots`, `aqua_pools`, `sanctuary_slots`, `sanctuary_meta`, `user_butler`
- **Giữ chân, Nhiệm vụ & Thư (11):** `daily_checkins`, `daily_quests`, `user_piggy_bank`, `user_onboarding`, `user_achievements`, `weekly_bounty_progress`, `user_mail`, `user_activity_logs`, `hatchery_ad_usage`, `user_minigame_daily`, `minigame_sessions`
- **LiveOps, Shop, Thanh toán & Gems (16):** `user_cosmetics`, `user_barn_props`, `store_orders`, `payment_orders`, `payment_webhook_events`, `user_pass_progress`, `user_weekly_quests`, `user_gacha_state`, `gacha_history`, `user_events`, `user_event_claims`, `global_event_progress`, `user_global_claims`, `user_referrals`, `referral_claims`, `daily_share_claims`, `daily_breed_gem_claims` *(17 bảng)*
- **Xã hội, Thi đấu & Bang hội (10):** `neighbor_interactions`, `best_friend_gifts`, `farm_guestbook`, `skin_votes`, `fashion_entries`, `fashion_votes`, `fashion_week_settlements`, `guilds`, `guild_members`, `guild_weekly_claims`
- **Vận hành & Telemetry (4):** `schema_migrations`, `data_maintenance_log`, `client_telemetry_events`, `daily_analytics_snapshots`

---

### PHỤ LỤC D. CHỈ MỤC ĐƯỜNG DẪN TÀI LIỆU & BẰNG CHỨNG KIỂM THỬ

- Bộ hồ sơ tách 14 file Markdown tại: `c:\Users\Admin\Downloads\SOURCE\SoucePigFarmGame\docs\game_audit\master_gameplay_audit\` (`01_PROJECT_OVERVIEW.md` → `13_MASTER_ASSESSMENT.md`, `MASTER_GAMEPLAY_AUDIT_REPORT.md`, và bản hợp nhất này `FULL_TEXT_REVIEW_REPORT.md`).
- Kết quả QA/Benchmark mới nhất: `reports/phase2/2026-12-13_e2e_metrics.json`, `reports/qa_l2_007_multi_viewport/multi_viewport_audit.json`, `reports/phase_d1_2_celestial_v5_2_optA_final/PRODUCTION_INTEGRATION_REPORT.md`, `scripts/verify-all.mjs`.
- Tài liệu quy hoạch & đề xuất trước đó: `docs/STAGE4_EXPANSION_PROPOSAL.md`, `docs/ROADMAP.md`, `docs/PROJECT_STATUS.md`, `docs/GAME_DESIGN_DOCUMENT.md`, `docs/TECHNICAL_ARCHITECTURE.md`, `docs/BREEDING_SYSTEM.md`, `docs/ART_BIBLE.md`, `docs/QA_REPORT.md`.
