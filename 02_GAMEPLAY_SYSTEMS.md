# 02. TOÀN BỘ HỆ THỐNG GAMEPLAY HIỆN TẠI (GAMEPLAY SYSTEMS)

> **Quy ước phân loại trạng thái trong báo cáo:**  
> `Đã hoàn thành và đang hoạt động` | `Đã hoàn thành nhưng chưa tích hợp` | `Đang phát triển` | `Mới có thiết kế hoặc ý tưởng` | `Chưa triển khai` (`NOT IMPLEMENTED`) | `Đang có lỗi`.  
> **Lưu ý về Wave 219:** Những thay đổi chưa commit trong working tree được gắn nhãn rõ `(Wave 219 — Uncommitted)` để phân biệt với baseline `c23285d`.

---

## 3.1. Hệ thống Tài khoản (`server/src/routes/auth.ts`, `server/src/oauth.ts`, `client/src/components/AccountModal.tsx`)

| Phân hệ | Cơ chế & Hành động người chơi | Bằng chứng File / API | Trạng thái |
| :--- | :--- | :--- | :--- |
| **Đăng ký** | Tạo tài khoản `username` + `password` + `displayName`. Người chơi mới nhận ngay: **600 Vàng, 25 Kim Cương, Level 1, 8 chỗ chuồng**, nền `sunny_meadow`, 3 heo khởi đầu (`Bé Hồng` common, `Bò Sữa Ú` uncommon, `Bé Dâu` uncommon), và túi đồ tân thủ (`food_basic`, `soap_bubble`...). | `POST /api/auth/register` (`server/src/routes/auth.ts`), `initializeNewUserFarm()` | `Đã hoàn thành và đang hoạt động` |
| **Đăng nhập** | Đăng nhập username/password nhận JWT Bearer Token. Tài khoản trưng bày hệ thống (Admin / `GM • Gamemaster`) bị chặn đăng nhập qua `NON_LOGINABLE_USERNAMES`. | `POST /api/auth/login`, `NON_LOGINABLE_USERNAMES` (`server/src/auth.ts`) | `Đã hoàn thành và đang hoạt động` |
| **Chơi ngay (Guest)** | Tạo nhanh tài khoản khách tự động với tên `Khách #...`, lưu token trên trình duyệt để chơi ngay không cần đăng ký, có thể liên kết/nâng cấp sau. | `POST /api/auth/guest`, bảng `users` | `Đã hoàn thành và đang hoạt động` |
| **OAuth (Google / Facebook / Apple)** | UI đăng nhập có icon Google/Facebook/Apple; Backend có callback & bảng `user_oauth_accounts`. Tuy nhiên khi thiếu OAuth Client Secret production sẽ chạy chế độ `devMode` mô phỏng. | `GET /api/auth/oauth/providers`, `/oauth/:provider/start`, `POST /api/auth/oauth/dev-callback` | `Đã hoàn thành nhưng chưa tích hợp` *(mới chạy dev/mock; chưa gắn OAuth keys production)* |
| **Hồ sơ, Cấp độ & Kinh nghiệm** | Theo dõi Level (`MAX_PLAYER_LEVEL = 50` trong `shared/types.ts`), XP, Danh hiệu (`7` danh hiệu trong `shared/fashion.ts`), Huy hiệu tình bạn, Tim nhận được, Số loài đã mở khóa (`HeoDex`). Lên cấp cần `level * 100` XP, mỗi cấp thưởng `100 + newLevel * 20` Vàng & `3` Kim Cương (`awardXp()` trong `server/src/simulation.ts`). | `GET /api/auth/me`, `GET /api/titles`, `POST /api/titles/equip` | `Đã hoàn thành và đang hoạt động` |
| **Thành tựu & Nhật ký** | 12 thành tựu thuộc 6 nhóm (`care`, `breed`, `collection`, `checkin`, `social`, `piggy`) trong `shared/achievements.ts`; 25+ log hoạt động gần nhất trong `user_activity_logs`. | `GET/POST /api/achievements*`, `GET /api/activity-logs` | `Đã hoàn thành và đang hoạt động` |
| **Xóa tài khoản** | Hỗ trợ tự xóa tài khoản tuân thủ App Store / CH Play. | `DELETE /api/auth/account`, `GET /delete-account` | `Đã hoàn thành và đang hoạt động` |

---

## 3.2. Hệ thống Nông trại (`client/src/game/worldV4Environment.ts`, `server/src/cosmetics.ts`, `server/src/stations.ts`)

| Thành phần | Mô tả chi tiết | Bằng chứng File / API | Trạng thái |
| :--- | :--- | :--- | :--- |
| **Bản đồ & Diện tích** | Thế giới 3D kích thước `72m × 56m`, chia lưới `9 × 7 chunks` (`8m × 8m`/chunk), phân tầng tải `P0 / P1 / P2`, gồm 6 Zone (xem chi tiết tại `07_WORLD_MAP.md`). | `client/src/game/worldV4Environment.ts` | `Đã hoàn thành và đang hoạt động` (cảnh quan 3D); một số khu chỉ xem |
| **Các khu vực 6 Zone** | Zone 1: Main Farm; Zone 2: Animal Farm (sân bát giác chăn heo); Zone 3: Crop Farm; Zone 4: Aqua Farm; Zone 5: Collection Sanctuary (4 tiểu khu); Zone 6: Expansion Territory (cổng khóa tương lai). | `BarnCanvas.tsx` (`ZONE_CAMERA_PRESETS`: `barn`, `crop`, `aqua`, `sanctuary`, `celestial`) | `Đã hoàn thành và đang hoạt động` (Camera Tour + Modal); `Chưa triển khai` (tương tác 3D trực tiếp tại Z3/Z4/Z5/Z6) |
| **Công trình Trạm Chuồng** | 3 trạm nâng cấp Lv.1 → Lv.5: Máng Ăn (`feeder`), Bồn Tắm (`spa`), Ổ Ấp (`nest`). Giảm `-5%/cấp` tốc độ tụt Đói, tụt Sạch/Vui, và Hồi chiêu Sinh sản (`shared/stations.ts`). **Khác biệt phiên bản:** ở `c23285d` hình 3D gần như không đổi từ Lv.1–4; ở **Wave 219 (Uncommitted)** nâng lên 3 hình thái tiến hóa (`Lv.1 / Lv.3 / Lv.5`) và UI hiển thị mốc tiến hóa. | `GET /api/stations`, `POST /api/stations/upgrade`, `shared/stations.ts` | `Đã hoàn thành và đang hoạt động` (logic); `Đang phát triển` (hình thái 3D 3 bậc ở Wave 219) |
| **Trang trí & Không khí** | 7 Khung cảnh chuồng cơ bản + mùa (`BARN_THEMES`) + 2 nền LiveOps/Event (`boba_sunset_cafe`, `moonlight_festival`); 8 Đồ trang trí (`BARN_PROPS`) + 4 đồ LiveOps/Event (`prop_boba_sign`, `prop_boba_bar`, `prop_sakura_fountain`, `prop_astro_telescope`, `prop_moon_feast`, `prop_tet_blossom`). Tùy chỉnh Thời gian (`auto/day/sunset/night`) và Thời tiết (`clear/rain/petals/snow`). | `POST /api/cosmetics/buy`, `POST /api/cosmetics/equip-theme`, `POST /api/cosmetics/toggle-prop`, `POST /api/farm/ambiance` | `Đã hoàn thành và đang hoạt động` |
| **Mở rộng đất & Sức chứa** | Sức chứa chuồng heo khởi đầu `8`, mở rộng tối đa `20` chỗ (`BARN_MAX_CAPACITY = 20`) qua 6 bước (`+2` mỗi lần); `Helper Pass` cộng thêm `+2` chỗ (tối đa `22`). Khu đất Crop mở rộng từ 4 → 6 ô; Aqua từ 2 → 4 hồ. Zone 6 (`h15_z6_unlock_gate`) chưa mở khóa gameplay. | `getBarnExpandStep()` (`shared/retention.ts`), `POST /api/shop/buy-item` (`barn_expand`) | `Đã hoàn thành và đang hoạt động` (Chuồng/Crop/Aqua); `Chưa triển khai` (Zone 6) |
| **Quyền sở hữu & Tùy biến tự do** | Mỗi người chơi sở hữu 1 nông trại riêng trên server; vị trí đồ trang trí (`Props`) được đặt **cố định theo tọa độ preset** trong `worldV4Environment.ts` (bật/tắt hiển thị, **không cho kéo thả tự do vị trí công trình**). | `server/src/cosmetics.ts`, `worldV4Environment.ts` | `Đã hoàn thành và đang hoạt động` (bật/tắt preset); `Chưa triển khai` (free-placement builder) |

---

## 3.3. Hệ thống Chăn nuôi Heo (`server/src/routes/game.ts`, `server/src/simulation.ts`)

1. **Nhận & Mua heo:**
   - Khi tạo tài khoản được tặng **3 bé heo khởi đầu** (`Bé Hồng`, `Bò Sữa Ú`, `Bé Dâu`). Trong **Wave 219 (Uncommitted)**, `Bé Hồng` khởi đầu ở trạng thái hơi đói (`hunger=52`) và `Bò Sữa Ú` hơi bẩn (`hygiene=40`) để dẫn người chơi vào thao tác ngay; ở `c23285d` heo khởi đầu khá no sạch (`~85–90`).
   - Có **6 loài mua trực tiếp bằng Vàng** trong Shop: `heo_hong` (100G), `heo_xam` (120G), `heo_vang` (130G), `heo_cam` (140G), `heo_sua` (160G), `heo_dau` (180G). 60 loài còn lại chỉ có qua Lai tạo, Sự kiện, Gacha, Piggy Pass hoặc Điểm danh Ngày 7.
2. **Cho ăn & Chăm sóc (`POST /api/pigs/:id/feed`, `/clean`, `/pet`, `POST /api/farm/care-all`):**
   - **Cho ăn:** Dùng `Cám Heo Thơm` (+35 No, +6 Vui, +8% Lớn, +10 XP), `Tiệc Trái Cây` (+75 No, +20 Vui, +22% Lớn, +22 XP), `Thần Dược Tăng Trọng` (+25 No, +12 Vui, +50% Lớn, +30 XP).
   - **Tắm rửa:** `Sữa Tắm Bọt Hồng` (+60 Sạch, +12 Vui, hồi một phần cân nặng hao do dơ, +10 XP) hoặc `Nước Tắm Thảo Dược` (+100 Sạch, +25 Vui, hồi 100% cân nặng hao hụt do dơ, +18 XP).
   - **Nựng & Petting Fever:** Chạm 5 lần liên tiếp trong cửa sổ `2.5s` kích hoạt `Petting Fever` `10s` (cooldown `25s`). Tích vàng vào Hũ Heo Đất (`+2G` thường / `+4G` khi Fever, tối đa `200G/ngày` từ việc nựng, cooldown vàng `45s` trong `shared/retention.ts`).
   - **Chăm tất cả (`Care All`):** Cho phép chủ có `Helper Pass` chăm toàn đàn trong 1 nút bấm (`POST /api/liveops/farm/care-all`).
3. **Tăng trưởng & Hao hụt thời gian thực (`tickUserPigs()` trong `server/src/simulation.ts`):**
   - 3 giai đoạn (`computeStage()`): `baby` (0–49%), `teen` (50–99%), `adult` (`>= 100%`).
   - Tụt chỉ số theo giờ: Đói `-8.5/giờ`, Sạch `-8.0/giờ` (giảm bởi cấp Máng Ăn & Bồn Tắm; giới hạn mô phỏng offline tối đa `12 giờ` — hoặc `24 giờ` giữ sàn `70%` nếu có Helper Pass). Nếu Sạch `< 45%`, heo bị phạt cân nặng dần (`WEIGHT_PENALTY_MAX_PCT = 30%`), giảm giá bán và kích thước hiển thị.
   - Tốc độ lớn (`growthSeconds` theo loài/độ hiếm: `120s` Common → `3600s` Celestial theo bảng `RARITY_GROWTH_SECONDS`, một số loài seed có giá trị riêng như `165–300s`) phụ thuộc vào `(hunger + hygiene)/200` (từ `0.5x` đến `1.0x`) và nhân `1.25x` nếu có Heo Quản Gia.
4. **Thu hoạch & Bán heo:**
   - **Quà Cảm Ơn thụ động:** Heo sinh vàng mỗi giờ tùy độ hiếm (`12G/h` Common → `85G/h` Celestial) × hệ số giai đoạn (`0.4` baby / `0.7` teen / `1.0` adult) × tâm trạng (`0.5x` nếu Vui < 50) × `1.25x` nếu có Quản Gia, tích tối đa `12 giờ`, nhận tối thiểu từ `5G` (`POST /api/pigs/:id/collect-gift`).
   - **Bán heo:** `POST /api/pigs/:id/sell` hoặc `POST /api/pigs/sell-bulk`. Công thức `computePigSellPriceGold()` nhân theo tỷ lệ cân nặng (`0.85–1.2x`), giai đoạn (`0.6` baby / `0.9` teen / `1.25` adult) và hệ số độ hiếm (`shared/retention.ts`).
5. **Sưu tầm & Đặc tính:**
   - Bảng `user_collection` ghi nhận lần đầu sở hữu từng loài trong **Sổ Tay HeoDex** (66 loài). Mỗi heo có `gender` (`M`/`F`), `adultWeightKg` theo dải độ hiếm (`40–65 kg` Common đến `650–900 kg` Celestial), `equippedAccessory`, `equippedAura`, `parentASpeciesId`, `parentBSpeciesId`, `originSource`.
   - **Trạng thái:** `Đã hoàn thành và đang hoạt động`.

---

## 3.4. Hệ thống Giống và Lai tạo (`server/src/seed.ts`, `breeding/genetics/breeding_matrix.json`, `server/src/hatchery.ts`)

| Tiêu chí | Dữ liệu thực tế từ mã nguồn | Ghi chú & Giới hạn |
| :--- | :--- | :--- |
| **Tổng số giống heo** | **66 loài đang hoạt động (`is_active = 1`):** `common` (4), `uncommon` (4), `rare` (6), `epic` (20), `legendary` (12), `mythic` (10), `celestial` (10). **9 loài đề xuất mới (`PROP-001..009`)** nằm trong `docs/STAGE4_EXPANSION_PROPOSAL.md`. | 66 loài: `Đã hoàn thành và đang hoạt động`; 9 loài đề xuất: `Mới có thiết kế hoặc ý tưởng` |
| **Số công thức lai tạo** | **60 công thức (`breeding_recipes`)**: kết quả `uncommon` (2), `rare` (8), `epic` (21), `legendary` (9), `mythic` (10), `celestial` (10). Có **19 công thức** bắt buộc `requiresCatalyst = true`. | Không phụ thuộc thứ tự bố/mẹ (A×B = B×A) |
| **Điều kiện lai tạo** | Cả 2 heo phải đạt giai đoạn `adult`, hết thời gian hồi chiêu (`45s` Common → `30 phút` Celestial), đủ sức chứa Chuồng hoặc Ổ Ấp. **Không ràng buộc giới tính khác nhau** (2 heo cùng giới vẫn lai được). | Hỗ trợ Lai Ké với heo hàng xóm (`3` lượt/ngày) |
| **Tỷ lệ thành công công thức** | `resolveBreeding()` (`server/src/simulation.ts`): nếu khớp công thức hợp lệ, tỷ lệ trúng công thức là **72%** (không dùng Thuốc Đột Biến) hoặc **92%** (dùng `catalyst_mutation` giá `400G`). Cộng thêm bonus từ Tình Bạn (`+5%` Bạn Thân / `+10%` Tri Kỷ) và Heo Quản Gia (`+15%` ở Wave 219; ở `c23285d` chưa có bonus Quản Gia này), trần tối đa **99%**. Các loài hiếm hơn trong cùng nhóm công thức được tăng trọng số khi có `extraMutationBonusPct`. | `Đã hoàn thành và đang hoạt động` |
| **Cơ chế dự phòng (Fallback)** | Nếu không có công thức hoặc roll trượt công thức: **BẮT BUỘC kế thừa 1 trong 2 bố/mẹ** theo chênh lệch độ hiếm `FALLBACK_HIGHER_RARITY_CHANCE_BY_GAP = [0.5, 0.25, 0.1, 0.04, 0.015, 0.005, 0.002]`. **Cố tình chặn đột biến ngẫu nhiên** ngoài công thức để chống farm loài hiếm bằng heo rẻ (`server/src/simulation.ts:367`). | Rất an toàn về kinh tế nhưng làm giảm bất ngờ ngoài bảng công thức |
| **Ấp trứng (Hatchery)** | Nếu bật `incubate = true`: tạo trứng trong `user_eggs` (`4` ô mặc định, `+2` với Helper Pass). Thời gian ấp: `8s` Common, `20s` Uncommon, `120s` Rare, `1200s` (20p) Epic, `2700s` (45p) Legendary, `4500s` (75p) Mythic, `7200s` (2h) Celestial — giảm bởi Quản Gia (`0.7x`) & Ổ Ấp (`-5%/cấp`), hoặc xem QC mock giảm `15 phút/lần` (tối đa `15 lần/ngày`). | `Đã hoàn thành và đang hoạt động` (QC dùng cơ chế mock/cooldown 15s) |
| **Giới hạn hiện tại** | Một số loài đặc biệt từ Event/Pass/Gacha không nằm trong cây lai 60 công thức; giới tính chỉ là nhãn (`M`/`F`) không tham gia logic lai; giao diện chưa cho xem cây gia phả đa đời của 1 cá thể. | — |

---

## 3.5. Hệ thống Vật phẩm (`shared/items.ts`, `shared/cosmetics.ts`, `shared/crops.ts`, `shared/aqua.ts`)

| Nhóm vật phẩm | Danh sách cụ thể | Cách kiếm & Sử dụng | Trạng thái |
| :--- | :--- | :--- | :--- |
| **Thức ăn (2)** | `food_basic` (Cám Heo Thơm - 20G), `food_deluxe` (Tiệc Trái Cây Ngũ Sắc - 65G) | Mua Shop, thu hoạch Crop Farm (Z3), thưởng Daily Quest/Checkin/Onboarding/Pass/Lucky Drop | `Đã hoàn thành và đang hoạt động` |
| **Vật phẩm chăm sóc (2)** | `soap_bubble` (Sữa Tắm Bọt Hồng - 15G), `soap_herbal` (Nước Tắm Thảo Dược - 45G) | Mua Shop, thu hoạch Aqua Farm (Z4), thưởng nhiệm vụ/Lucky Drop | `Đã hoàn thành và đang hoạt động` |
| **Vật phẩm tăng tốc & đột biến (2)** | `potion_growth` (Thần Dược Tăng Trọng - 180G), `catalyst_mutation` (Thuốc Đột Biến Huyền Bí - 400G) | Mua Shop, Trai Ngọc (Z4), thưởng nhiệm vụ/Checkin/Gacha; dùng khi cho ăn hoặc sinh sản | `Đã hoàn thành và đang hoạt động` |
| **Nâng cấp (1)** | `barn_expand` (+2 chỗ chuồng, `400→900→1.800→3.200→5.500G`) | Mua trực tiếp từ Shop (`POST /api/shop/buy-item`) | `Đã hoàn thành và đang hoạt động` |
| **Vé & Token (3)** | `gacha_ticket` (Vé Hộp Quà Skin), `gacha_tokens` (Bánh Quy Cầu Vồng), `event_tokens` (Lồng Đèn May Mắn) | Vé từ Pass/Onboarding/Shop 2.500G/tuần; Token từ quay trùng Gacha hoặc hoạt động chăm sóc | `Đã hoàn thành và đang hoạt động` |
| **Trang phục, Phụ kiện & Hào quang** | `14` Phụ kiện (`7` thường + `6` Gacha + `2` Pass/Event gộp danh sách `ALL_PIG_ACCESSORIES` + `acc_strawberry_cream` Starter Pack); `6` Hào quang (`3` thường + `3` Pass/Gacha). *(Ghi chú: Trang phục thân gắn cố định theo loài trong `outfits/*.glb`, còn `PigWardrobeModal` cho đội thêm Phụ kiện & Hào quang lên bất kỳ bé heo nào).* | Mua tại Shop Trang Trí / Gacha / Pass / Starter Pack; trang bị qua `POST /api/cosmetics/equip-pig` | `Đã hoàn thành và đang hoạt động` |
| **Trang trí Chuồng & Nguyên liệu chế biến** | `14` Barn Props & `9` Barn Themes; **Nguyên liệu nông sản/cá để chế biến (`Wheat`, `Flour`, `Milk`, `Fish Fillet`...)** | Props/Themes hoạt động; **Nguyên liệu chế biến / Kho lưu trữ = `Chưa triển khai` (`NOT IMPLEMENTED`)** (Crops/Aqua hiện trả thẳng Vàng + XP + Thức ăn/Xà phòng) | Trang trí: `Đã hoàn thành...`; Nguyên liệu chế biến: `Chưa triển khai` |

---

## 3.6. Hệ thống Nhiệm vụ (`shared/onboarding.ts`, `shared/retention.ts`, `shared/liveops.ts`, `shared/bounty.ts`, `shared/achievements.ts`, `shared/events.ts`)

1. **Nhiệm vụ Tân Thủ (`OnboardingWidget`, 12 bước):** Cho ăn, Tắm, Petting Fever, Sinh sản, Thăm hàng xóm, Tùy chỉnh/Đổi tên, Mua Shop, Ấp trứng, Thu Vàng, Thuê Quản Gia, Nâng Trạm 3D, Chơi Hứng Táo. Tổng thưởng: `1.140 Vàng`, `35 Kim Cương`, vật phẩm chăm sóc và `2 Vé Gacha`. → `Đã hoàn thành và đang hoạt động` *(hạn chế UX: thiếu spotlight chỉ tay trực tiếp lên HUD)*.
2. **Nhiệm vụ Hằng Ngày (`DailyQuestModal`, 5 nhiệm vụ + 2 Rương):** Cho ăn (3), Tắm (2), Nựng (5), Hàng xóm (3), Sinh sản (1) + Rương mốc 3 & 5. Reset `00:00 UTC+7`. → `Đã hoàn thành và đang hoạt động`.
3. **Nhiệm vụ Tuần (`PiggyPassModal` & `BreedingBountyModal`):**
   - Pass Weekly (4 nhiệm vụ): Sinh sản 5 lần, Thu quà 10 lần, Xã hội 15 lần, Tiêu 1.500 Vàng → cộng Pass XP (`420 XP/tuần`).
   - Breeding Bounty (3 mục tiêu loài theo độ hiếm Standard / Epic / Legendary): đổi mới thứ Hai `00:00 UTC+7`, thưởng lên tới `880 Vàng + 61 Kim Cương + 120 XP`. → `Đã hoàn thành và đang hoạt động`.
4. **Thành Tựu (`AchievementsModal`):** 12 mốc vĩnh viễn (`ach_feed_10` → `ach_piggy_10`), tổng tối đa `4.450 Vàng + 151 Kim Cương` + Danh hiệu `Bậc Thầy Pigora`. → `Đã hoàn thành và đang hoạt động`.
5. **Nhiệm vụ / Sự kiện (`EventModal`):** Sự kiện `Lễ Hội Trăng Rằm & Tết Sum Vầy`, cày Lồng Đèn từ chăm heo/thu quà/hàng xóm (cap `30/ngày`) để đổi 2 loài heo giới hạn (`heo_lan_su_rong`, `heo_tho_ngoc`), 1 nền, 2 prop, vé gacha & nhận quà Global Co-op 3 mốc. → `Đã hoàn thành và đang hoạt động` *(cấu hình tĩnh trong `shared/events.ts`, chưa có CMS động lên lịch nhiều mùa tự động)*.

---

## 3.7. Hệ thống Cửa hàng (`ShopModal.tsx`, `StoreModal.tsx`, `GachaModal.tsx`, `ButlerModal.tsx`, `HelperPassModal.tsx`)

| Cửa hàng | Hàng hóa & Giá | Điều kiện mở khóa | Miễn phí vs Trả phí | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **Cửa hàng Chuồng Trại (`ShopModal`)** | 6 loài heo khởi đầu (`100–180G`); 7 vật phẩm tiêu hao/mở rộng (`15–400G`, `barn_expand` lũy tiến `400→5.500G`); Cosmetics (`Themes` 2.800–4.500G hoặc 120–280 Gems; `Props` 900–2.200G hoặc 90–160 Gems; `Accessories` 450–650G hoặc 50–130 Gems; `Auras` 80–160 Gems). | Mở ngay từ Level 1 (trừ bước mở rộng chuồng tăng dần) | 100% dùng tiền tệ trong game (Vàng & Kim Cương) | `Đã hoàn thành và đang hoạt động` |
| **Cửa hàng Nạp (`StoreModal`)** | `STARTER_PACK` (`29.000đ`: 150 Gems, 500G, Nơ Kem Dâu, Hào Quang Tim, 5 Tiệc Trái Cây, 3 Thuốc Đột Biến); 4 `GEM_PACKS` (`19.000đ` = 95G → `199.000đ` = 1.200G). `payments.ts` cũng có 5 gói checkout (`butler_permanent` 49k, `starter_pack` 29k, `gems_120` 25k, `gems_350` 69k, `gems_800` 149k). | Starter Pack giới hạn `1 lần/tài khoản` | Trả phí VND/USD — hiện chạy **Sandbox Mode** (`POST /api/store/sandbox-purchase`, `POST /api/payments/checkout`) | `Đã hoàn thành nhưng chưa tích hợp` *(chưa có merchant keys VNPay/MoMo/Stripe thật)* |
| **Gacha & Đổi Token (`GachaModal`)** | 2 Banner (`Hoa Anh Đào & Vũ Trụ`, `Tiệm Bánh Ngọt & Hoàng Hôn`) chung Pity `10` (ít nhất Rare) / `50` (chắc chắn Legendary). Giá: `40 Gems`/lượt, `360 Gems`/10 lượt, hoặc `1 Vé/lượt`; `1` Vé bán bằng `2.500G/tuần`. Trùng đồ đổi ra Token (`Bánh Quy Cầu Vồng`) để đổi thẳng vật phẩm (60/150/300 Token). | Mở tự do | Cả Miễn phí (vé tuần/Pass/Vàng) và Trả phí (Gems) | `Đã hoàn thành và đang hoạt động` |
| **VIP / Trợ lý (`ButlerModal`, `HelperPassModal`, `PiggyPassModal`)** | - **Piggy Pass Mùa 1:** VIP `420 Gems` hoặc `79.000đ`<br>- **Helper Pass (30 ngày):** `280 Gems` hoặc `49.000đ`<br>- **Heo Quản Gia:** Vĩnh viễn `290 Gems` hoặc `49.000đ` (`1.99 USD`); **Wave 219 (Uncommitted)** mở **Dùng thử 3 ngày miễn phí** & xóa nút QC 15 phút (`HTTP 410`). | Level 1 | Cả Free Tier / Trial và Trả phí Gems / Sandbox VND | `Đã hoàn thành và đang hoạt động` *(Wave 219 trial 3 ngày đang ở Working Tree)* |

---

## 3.8. Các Hoạt động Khác

- **Mini-game Hứng Táo & Mochi (`AppleCatchMiniGameModal.tsx`, `shared/minigames.ts`):** Chơi 30 giây, hứng vật phẩm rơi để đạt tới `90 Vàng + 15 XP + 8 Vui vẻ` cho cả đàn; `3` lượt miễn phí + `2` lượt QC/ngày. → `Đã hoàn thành và đang hoạt động`.
- **Táo Vàng May Mắn 3D trên Đồng Cỏ (`POST /api/farm/lucky-drop` — `Wave 219 Uncommitted`):** Cứ mỗi `20–38s` mọc 1 quả Táo Vàng 3D ở sân cỏ Zone 2 cho người chơi chạm nhặt (`20–35G` hoặc `1 Cám`/`1 Xà Bông + 10G + 8 XP`, tối đa `30 lần/ngày`). → `Đang phát triển (Working Tree — Chưa commit & Chưa deploy)`.
- **PhotoBooth 3D (`PhotoBoothModal.tsx`):** Chụp ảnh đàn heo với khung nền, sticker vector và xuất file PNG. → `Đã hoàn thành và đang hoạt động`.
- **Xem trước 3D & Soi chi tiết (`PigPreview3DModal.tsx`):** Xoay 360°, kích hoạt animation (kể cả biến hình Thanh Long V5.2) và xuất ảnh PNG. → `Đã hoàn thành và đang hoạt động`.
- **Thi Thời Trang Tuần (`FashionShowModal.tsx`) & Skin Showcase (`SkinShowcaseModal.tsx`):** Gửi bé heo dự thi theo chủ đề tuần và bình chọn nhận `40G/lượt` (tối đa `5/ngày`). → `Đã hoàn thành và đang hoạt động`.
- **Trồng trọt Zone 3 (`CropFarmModal.tsx`), Thủy sản Zone 4 (`AquaFarmModal.tsx`), Thánh Địa Trưng Bày Zone 5 (`SanctuaryModal.tsx`):** Playable đầy đủ qua Modal + API (xem chi tiết tại `07_WORLD_MAP.md`). → `Đã hoàn thành và đang hoạt động` *(dạng Modal; thiếu tương tác 3D trực tiếp)*.
- **Xưởng Vẽ Skin Tự Do (`SkinStudioModal`):** Đã bị **loại bỏ/nghỉ hưu hoàn toàn** (`T09`, giữ API admin upload nội bộ). → `Không còn hoạt động (Retired)`.
