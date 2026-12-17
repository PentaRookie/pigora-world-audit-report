# HDEX-001: THIẾT KẾ HỆ THỐNG HEODEX 2.0 (`HEODEX_2.0_DESIGN_PROPOSAL.md`)

> **Dự án:** PIGORA WORLD  
> **Chế độ thực hiện:** `READ-ONLY RESEARCH & DESIGN` (Tuyệt đối không sửa Source Code, Database, công thức, chỉ số, GLB/SVG hay Production `PID 22972` / `PID 9220`).  
> **Trạng thái:** **Chờ Chủ dự án xem xét & phê duyệt** (DỪNG ở thiết kế — không tự động chuyển sang implementation).  
> **Nguồn đối chiếu trực tiếp:** `server/src/seed.ts` (66 loài & 60 công thức), `breeding/genetics/breeding_matrix.json`, `shared/hatchery.ts`, `shared/retention.ts`, `client/src/components/HeoDexModal.tsx`, `client/src/game/sculptedPig3d.ts`, `server/uploads/skins/` (66 SVG), `client/public/models/` (53 outfit GLB + 9 special/root GLB).

---

## QUY ƯỚC PHÂN BIỆT DỮ LIỆU (BẮT BUỘC)

Mọi thông tin trong tài liệu được tách bạch rõ 3 lớp để không nhầm lẫn thiết kế mới với hiện trạng code:
- **`[HIỆN TẠI / SOURCE CODE]`**: Dữ liệu đang tồn tại thật trong mã nguồn (`id`, `name`, `rarity`, `description`, `visualConfig`, SVG/GLB, công thức `BF-001..BF-060`).
- **`[ĐỀ XUẤT MỚI]`**: Toàn bộ cấu trúc `Clan`, `Element`, `Theme[]`, `Combat Role`, `Genetic Traits`, `Evolution Potential`, `Lore mở rộng` và cơ chế chiến đấu/Boss/bí mật.
- **`[CHƯA ĐỦ CƠ SỞ]`**: Những giống thiếu dữ liệu về nguyên tố/vai trò chiến đấu trong lore & asset hiện tại, được gắn `Neutral / Chưa xác định` kèm mức chắc chắn `Low` hoặc `Medium` và chuyển sang `HEODEX_2.0_DECISION_LOG.md` để Chủ dự án quyết định.

---

## 1. TỔNG QUAN THẾ GIỚI, ĐỐI CHIẾU BÁO CÁO & HỆ THỐNG CLAN

### 1.1. Đối chiếu Source Code Thực tế vs Các Báo cáo Trước đó (`FULL_TEXT_REVIEW_REPORT.md` & `PIG_COLLECTION_REORGANIZATION_AUDIT.md`)

Kiểm tra chéo trực tiếp Source Code ngày `2026-12-18` ghi nhận **3 điểm khác biệt / chi tiết cần đính chính so với cách hiểu tổng quát trong các báo cáo trước**:

| Hạng mục kiểm tra | Thông tin trong báo cáo cũ / matrix | Dữ liệu thực tế trong Source Code (`server/src/seed.ts` & `shared/`) | Đánh giá & Tác động |
| :--- | :--- | :--- | :--- |
| **1. Thời gian ấp trứng Rare** | `breeding_matrix.json` ghi `hatchSeconds = 300s` cho 8 công thức Rare (`BF-001, 004, 005, 006, 007, 008, 020, 024`). | `shared/hatchery.ts` (`RARITY_INCUBATION_SECONDS`) tính theo `rare: 120` (**120 giây = 2 phút**). | `breeding_matrix.json` đang ghi mốc cũ `300s`, còn runtime server lấy `120s` theo `hatchery.ts`. Cần chốt đồng bộ (`DEC-11`). |
| **2. Thời gian lớn (`growthSeconds`) của 11 loài đời đầu** | Bảng tóm tắt độ hiếm trong `FULL_TEXT_REVIEW_REPORT.md` ghi mức chung của `shared/retention.ts` (`420s` Rare, `900s` Epic, `1800s` Legendary). | Trong `server/src/seed.ts`, **11 loài đời đầu được gán cứng nhanh hơn `2.5x–6.4x`**: `panda=170s, nong_dan=165s, tieu_thu=175s, bang_gia=185s` (Rare); `thien_than=220s, ac_quy=220s, phi_hanh_gia=230s, hoang_tu=240s, trung_thu=230s` (Epic); `rong_lua=280s, than_tai=300s` (Legendary). Các loài batch sau bỏ trống nên ăn theo `RARITY_GROWTH_SECONDS`. | Tạo ra **chênh lệch nhịp nuôi** giữa 11 loài đời đầu (lớn trong 3–5 phút) và 47 loài trung–cao cấp sau này (15–60 phút). Xem `DEC-11`. |
| **3. Phân bổ Asset 3D theo từng giống** | Báo cáo tổng hợp nêu tổng `53 outfit GLBs + 9 root GLBs`. | Đối chiếu chính xác từng loài: **53 loài** dùng `client/public/models/outfits/<id>_outfit.glb`; **6 loài** dùng file riêng ở `client/public/models/` (`heo_hong.glb`, `heo_nong_dan_outfit.glb`, `heo_phu_thuy_outfit.glb`, `heo_than_tai_outfit.glb`, `heo_ho_ly_tinh_base/outfit.glb`, `heo_hoang_kim_thanh_long_base/outfit/dragon_form.glb`); và **7 loài Common/Uncommon** (`heo_sua`, `heo_dau`, `heo_vang`, `heo_xam`, `heo_cam`, `heo_matcha`, `heo_socola`) **không có file GLB riêng**, chạy bằng hình học procedural + họa tiết `visualConfig` trong `sculptedPig3d.ts`. Cả **66/66** đều có đủ file SVG tại `server/uploads/skins/`. | Hoàn toàn đồng nhất về hiển thị trong game, nhưng cần lưu ý nếu mở rộng biến thể skin cá thể cho 7 loài procedural. |

### 1.2. Thế giới quan PIGORA WORLD & Định hướng 5 Hệ thống Tương lai
Thế giới PIGORA WORLD không bó hẹp trong một chuồng heo nông trại tĩnh, mà được quy hoạch thành **lục địa sinh vật Pigora** gồm 6 vùng đất (Thảo nguyên Chính `Zone 1`, Nông trại Sinh vật `Zone 2`, Rừng Cổ & Đồng Hoa `Zone 3`, Biển Hồ & Đại Dương `Zone 4`, Thánh Địa Cổ Tích `Zone 5`, và Vùng Đất Chinh Phục / Hầm Ngục `Zone 6` + Vũ Trụ / Đỉnh Băng).  
Trong đó **HeoDex 2.0** đóng vai trò *Bộ Bách Khoa Sinh Vật Trung Tâm*, cung cấp dữ liệu nền tảng cho: (1) **Genetic System**, (2) **Breeding 2.0**, (3) **Combat System (Tổ đội Theo lượt)**, (4) **Dungeon & Boss**, và (5) **Evolution**.

### 1.3. Hệ thống Clan (Gia tộc Theo Nguồn gốc & Dòng họ)
*Lưu ý thiết kế:* Clan thể hiện **nguồn gốc / dòng máu / văn hóa**, không đơn thuần chỉ là ngoại hình. Để giải quyết việc trùng tên `Celestial` (vốn là tên Độ hiếm bậc 7) và giao thoa giữa Long Tộc ↔ Tứ Tượng, đề xuất cấu trúc **11 Clan (1 Clan Chính + tối đa 1 Clan Phụ)** như sau:

| # | Mã Clan | Tên Đề xuất | Dòng họ / Nguồn gốc Thế giới quan | Giá trị Clan Synergy (khi ra trận 2 / 4 cùng Clan) | Số loài (`Primary`) |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | `DRAGON_CLAN` | **Long Tộc** | Huyết thống rồng cổ đại phương Đông & phương Tây (`rong_lua`, `rong_ngoc`, `rong_vang_hoang_hon`, `hoang_dao_rong`, `huyen_thoai_rong_bang`, `hoang_kim_thanh_long`). | Tăng Sát thương Kỹ năng & Xuyên Giáp. | 6 |
| 2 | `FOUR_SYMBOLS` | **Tứ Tượng Thần Thú** | Dòng dõi Tứ Linh canh giữ tứ phương & linh thú Á Đông cổ (`huyen_vu`, `bach_ho`, `chu_tuoc`, `thai_cuc_than_thu`, `ho_ly_tinh`; *Thanh Long mang Clan phụ này*). | Cộng hưởng Âm Dương / Tứ phương, tăng Toàn chỉ số khi đứng chung đội hình. | 5 |
| 3 | `RADIANT_HEAVEN` | **Thiên Giới Quang Minh** *(tách tên khỏi Rarity Celestial)* | Các thiên sứ, nữ thần ánh sáng, kỳ lân thánh và thái dương (`thien_than`, `thien_su`, `nu_than_anh_sang`, `thai_duong`, `cau_vong`, `thien_ha_ky_lan`, `tien_hoa_anh_dao`). | Hồi phục định kỳ mỗi lượt & Miễn nhiễm 1 hiệu ứng xấu. | 7 |
| 4 | `COSMIC_ORDER` | **Vũ Trụ Tinh Vân** | Những nhà du hành và thực thể sinh ra từ tinh vân – dải ngân hà (`phi_hanh_gia`, `phi_hanh_gia_meo`, `vu_tru_tinh_van`, `ngan_ha`, `chi_ton_vu_tru`, `chien_than_khong_gian`). | Tăng Tốc độ hành động (SPD) & Bỏ qua một phần Kháng phép. | 6 |
| 5 | `ROYAL_WARRIOR` | **Hoàng Gia & Chiến Binh** | Dòng dõi vương thất và đội quân hiệp sĩ bảo vệ vương quốc (`tieu_thu`, `hoang_tu`, `tuong_quan`, `hiep_si`, `ngoc_bich`). | Tạo Khiên đầu trận & Giảm sát thương nhận vào tuyến đầu. | 5 |
| 6 | `NATURE_SEA` | **Thiên Nhiên & Biển Cả** | Sinh vật sinh ra từ rừng rậm, cây trái, thảo nguyên hoa và đại dương sâu (`dau`, `cam`, `panda`, `tien_hoa_anh_dao`, `hoa_huong_duong`, `than_rung`, `ho_phach`, `thien_nga_trang`, `ky_lan_bien`, `tien_ca_ngoc`). | Hồi HP theo % máu tối đa mỗi lượt & Tăng sản lượng Crop/Aqua. | 10 |
| 7 | `ICE_SNOW` | **Băng Tuyết Phương Bắc** | Cư dân vùng cực giá lạnh & tuyết vĩnh cửu (`bang_gia`, `chim_canh_cut`, `noel_tuyet`, `ky_si_bang`). | Tăng xác suất Đóng băng / Làm chậm địch; Kháng Băng. | 4 |
| 8 | `FOOD_SWEETS` | **Hội Ẩm Thực & Tiệm Bánh** | Các nghệ nhân làm bánh, đồ uống ngọt và hương vị bản địa (`socola`, `matcha`, `tra_sua`, `mochi_dau`, `banh_macaron`, `ca_phe_sua`, `hoang_de_banh_quy`, `nu_hoang_tra_sua`, `may_keo_bong`). | Hồi Năng lượng (Mana) đầu lượt & Tăng hiệu lực Thức ăn Buff trước Dungeon. | 9 |
| 9 | `FORTUNE_FESTIVAL` | **Tài Lộc & Lễ Hội** | Những linh vật mang phước lành, tài lộc và lễ hội trăng rằm/mùa xuân (`trung_thu`, `than_tai`, `meo_may_man`, `lan_su_rong`, `tho_ngoc`). | Tăng Vàng rơi & Tỷ lệ rớt nguyên liệu hiếm từ Boss. | 5 |
| 10 | `DARK_MAGIC` | **Hắc Ám & Ma Thuật** | Dòng máu ma thuật bóng đêm và tiểu ác quỷ (`ac_quy`, `phu_thuy` — *hiện cực ít, trọng tâm mở rộng ở các mùa tới*). | Tăng Sát thương Chí mạng & Hút sinh lực. | 2 |
| 11 | `MEADOW_CRITTER` | **Thảo Nguyên & Thú Cưng** *(Đề xuất bổ sung)* | Những giống heo dân dã thuần hậu, bác nông dân và dòng thú cưng gần gũi (`hong`, `sua`, `vang`, `xam`, `nong_dan`, `shiba`, `su_tu_nho`). | Tăng tốc độ trưởng thành, giảm cooldown ấp & hỗ trợ tài nguyên cơ bản. | 7 |

*(Lưu ý: `su_tu_nho` mang `MEADOW_CRITTER` / `ROYAL_WARRIOR`; `hong, sua, vang, xam, nong_dan, shiba` đứng vững trong `MEADOW_CRITTER`, giúp không phải nhét ép các giống nông trại vào các tộc thần thoại).*

---

## 2. HỆ THỐNG 8 NGUYÊN TỐ (`ELEMENTS`) + TRẠNG THÁI `NEUTRAL`

Để tránh lỗi **"nhìn màu lông đoán nguyên tố"**, nguyên tố chỉ được gán khi giống heo có cơ sở rõ từ cơ chế/mô tả/kỹ năng biểu tượng (`aura`, `visualConfig`, cốt truyện). Những loài thuần nông trại, đồ ngọt hoặc thú cưng không có phép thuật sẽ giữ trạng thái **`Neutral` (Chưa thức tỉnh nguyên tố)** hoặc chờ Chủ dự án quyết định ở `DEC-03`.

| Nguyên tố | Bản sắc & Đặc điểm | Tương khắc (`+25% DMG`) | Hỗ trợ / Cộng hưởng (`Resonance`) | Ứng dụng Chiến đấu Theo lượt | Khả năng Di truyền |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. `Fire` (Hỏa)** | Nhiệt huyết, bùng nổ, thiêu cháy | Khắc **`Nature`** & **`Ice`** | Cộng hưởng **`Light`** (Thái Dương), **`Wind/Lightning`** (Bão lửa) | Gây hiệu ứng *Thiêu Đốt (Burn)* trừ %HP theo lượt, phá Giáp băng. | Gen trội dễ truyền khi lai với hệ Hỏa/Ánh sáng. |
| **2. `Water` (Thủy)** | Uyển chuyển, sinh mệnh đại dương | Khắc **`Fire`** | Cộng hưởng **`Ice`** (Hàn Băng), **`Nature`** (Tưới mát hồi phục) | Xóa hiệu ứng Thiêu đốt, tạo Giáp nước và Hồi phục đồng minh. | Kết hợp khí lạnh cho ra Gen lặn Băng. |
| **3. `Nature` (Mộc / Thiên nhiên)** | Sinh trưởng, bám rễ, chữa lành | Khắc **`Earth`** & **`Lightning`** | Cộng hưởng **`Water`** (Sinh sôi), **`Light`** (Quang hợp) | Hồi HP mỗi lượt, *Trói Rễ (Root)* khóa di chuyển/đánh thường Boss. | Dễ di truyền bị động *Hồi phục* cho đời con. |
| **4. `Earth` (Thổ / Địa)** | Kiên cố, bất động, khoáng thạch cổ | Khắc **`Lightning`** & **`Water`** | Cộng hưởng **`Fire`** (Nham thạch/Hổ phách) | Tăng Giáp cứng (DEF), Khiêu khích bảo vệ hàng sau, Phản sát thương. | Truyền sàn HP & DEF cao cho thế hệ sau. |
| **5. `Ice` (Băng)** | Tĩnh lặng, đông cứng, vùng cực | Khắc **`Nature`** | Cộng hưởng **`Water`** (Đóng băng sâu) | Gây *Làm chậm (Slow)* giảm Tốc đánh & *Đóng băng (Freeze)* mất lượt. | Tỷ lệ đột biến xuất hiện khi lai trong thời tiết Tuyết (`snow`). |
| **6. `Lightning` (Lôi / Điện)** | Nhanh nhất, xuyên phá, năng lượng | Khắc **`Water`** & **`Ice`** | Cộng hưởng **`Fire`** (Nổ plasma) | Luôn đánh trước (High SPD), kỹ năng *Sét Lan (Chain)* đánh 2–3 mục tiêu. | **Khoảng trống lớn:** Hiện chỉ có `heo_bach_ho` rõ 100% Lôi; cần bổ sung mạnh. |
| **7. `Light` (Quang / Ánh sáng)** | Thuần khiết, thánh thiện, dẫn đường | Khắc chế 2 chiều **`Dark`** | Cộng hưởng **`Fire`**, **`Nature`** | Thanh tẩy debuff, Ban Khiên miễn nhiễm, Hồi sinh hoặc tăng Sĩ khí. | Dễ tạo Gen Trội Ánh Sáng ở các dòng Thiên Giới. |
| **8. `Dark` (Ám / Bóng tối)** | Bí ẩn, nguyền rủa, bạo kích hiểm | Khắc chế 2 chiều **`Light`** | Cộng hưởng **`Fire`** (Lửa địa ngục) | Gây *Nguyền rủa (Curse)* cấm hồi máu, Giảm Giáp địch, Bạo kích mạnh. | **Khoảng trống lớn:** Mới có `ac_quy` & `phu_thuy` (và nửa Âm của `thai_cuc`). |
| **+ `Neutral`** | Thuần khiết, chưa thức tỉnh nguyên tố | **Không bị khắc chế bởi 8 hệ** | Tiếp nhận buff từ mọi đồng minh | Đòn đánh vật lý/tiện ích ổn định; rất an toàn để đi mọi Dungeon khắc hệ. | **Phôi Sạch 100%:** Khi lai, tiếp nhận nguyên tố của bố/mẹ mang hệ còn lại. |

---

## 3. HỆ THỐNG THEME (CHỦ ĐỀ ĐA NHÃN)

Một giống heo có thể mang **1 đến 3 Theme** song song để vừa phục vụ lọc bộ sưu tập trong HeoDex 2.0, vừa kích hoạt sự kiện/Dungeon chuyên đề:

- **Các Theme Đã có hiện vật trong 66 giống:**
  1. `Farm & Rural` *(Nông trại đồng quê)*
  2. `Sweet & Culinary` *(Ẩm thực & Tiệm bánh)*
  3. `Cosplay & Cute Pet` *(Hóa trang thú cưng)*
  4. `Royal & Noble` *(Hoàng gia quý tộc)*
  5. `Knight & Warrior` *(Hiệp sĩ chiến binh)*
  6. `Mythology & Eastern Beast` *(Thần thoại & Thần thú Á Đông)*
  7. `Dragon` *(Long tộc)*
  8. `Heavenly & Angel` *(Thiên giới)*
  9. `Magic & Occult` *(Phép thuật & Huyền bí)*
  10. `Space & Sci-Fi` *(Vũ trụ & Khoa học viễn tưởng)*
  11. `Festival & Seasonal` *(Lễ hội Tết / Trung Thu / Noel)*
  12. `Winter & Ocean` *(Băng cực & Biển sâu)*
  13. `Nature & Ancient` *(Thiên nhiên & Cổ đại — mầm từ `heo_ho_phach`)*
- **Các Theme Chiến lược Chưa Có Giống Nào (`0 / 66` — Dành cho Mở rộng Tương lai):**
  - `Pirate` *(Hải tặc — có concept `PROP-004` trong đề xuất cũ)*
  - `Ninja` *(Nhẫn giả)*
  - `Robot / Mecha` *(Cơ khí — có thể nối từ nhánh Chiến Thần Không Gian)*
  - `Dinosaur` *(Khủng long — có thể nối từ nhánh Hổ Phách Cổ Đại)*
  - `Ancient Civilization` *(Văn minh Cổ đại — mở rộng từ Hổ Phách, Thần Rừng, Tứ Linh)*


---

## 4. BẢNG PHÂN LOẠI TOÀN BỘ 66 GIỐNG HEO (ĐỦ 12 CỘT BẮT BUỘC)

> **Quy tắc kiểm chứng:** Tất cả `ID`, `Name`, `Rarity`, và phần `[Hiện tại]` trong cột `Lore` trích xuất nguyên bản từ `server/src/seed.ts`. Không sửa đổi tên, ID, rarity hay công thức gốc.

| # | `ID` | `Name` | `Rarity` | `Clan` *(Đề xuất)* | `Element` *(Đề xuất)* | `Theme` | `Combat Role` | `Genetic Traits` | `Evolution` | `Lore` (`[Hiện tại]` + `[Đề xuất GDD]`) | `Reasoning` | `Confidence` |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | `heo_hong` | Heo Hồng Mũm Mĩm | `common` | `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Farm & Rural` | `Hybrid` *(Tân thủ đa dụng)* | Cố định: Neutral. Truyền: Phôi sạch 100%, nhận hệ đối tác. | Thức tỉnh sơ cấp theo hệ nhờ Đá Boss; mẹ của `BF-004,005,008`. | **[Hiện tại]:** Chú heo hồng mập mạp kinh điển, tính tình hiền lành và rất ham ăn. **[Đề xuất]:** Linh vật khởi đầu của thảo nguyên Pigora, dễ gắn bó nhất. | Ngoại hình/lore thuần heo nhà, không có yếu tố ma thuật hay nguyên tố (`pat=none, acc=none`). Đã duyệt Baseline. | `Low` |
| 2 | `heo_sua` | Heo Bò Sữa | `uncommon` | `MEADOW_CRITTER` / `FOOD_SWEETS` | `Neutral` *(Chưa xác định)* | `Farm & Rural`, `Cosplay & Cute Pet` | `Support` | Cố định: Đốm bò sữa (`cow`). Truyền: Passive *Nguồn Sữa (+Hồi phục nhẹ)*. | Giống nền sản xuất Sữa chế biến buff; mẹ 6 công thức. | **[Hiện tại]:** Bộ lông trắng điểm đốm đen ngộ nghĩnh, luôn vui vẻ chạy quanh chuồng. **[Đề xuất]:** Cung cấp sữa tươi nuôi lớn các thế hệ heo bánh ngọt. | Thuần thú trang trại/đốm bò sữa, không có nguyên tố tự nhiên rõ rệt. | `Medium` |
| 3 | `heo_dau` | Heo Dâu Tây | `uncommon` | `NATURE_SEA` / `FOOD_SWEETS` | `Nature` | `Farm & Rural`, `Sweet & Culinary` | `Healer` | Cố định: Đốm & lá xanh (`leaf`). Truyền: Passive *Hương Dâu (+% Heal)*. | Tiến hóa/nâng phẩm chất cây ăn quả; mẹ của `BF-002,005,007,022`. | **[Hiện tại]:** Màu đỏ hồng ngọt ngào kèm chiếc lá xanh trên đầu trông hệt quả dâu chín mọng. **[Đề xuất]:** Kết tinh từ vườn dâu Zone 3, mùi hương giúp xoa dịu vết thương. | Có lá xanh & trái cây tự nhiên (`acc=leaf, pat=spots`), trực tiếp liên kết thực vật `Nature`. | `High` |
| 4 | `heo_vang` | Heo Mơ Vàng | `common` | `MEADOW_CRITTER` / `NATURE_SEA` | `Neutral` *(hoặc Nature nhẹ)* | `Farm & Rural` | `Support` | Cố định: Hoa nhỏ (`flower`). Truyền: Passive *Nắng Mai (+Vàng rơi)*. | Thức tỉnh thành nhánh Hoa hướng dương / Tài lộc; mẹ 6 công thức. | **[Hiện tại]:** Làn da vàng kem óng ả như nắng mai, mang lại không khí ấm áp cho nông trại. **[Đề xuất]:** Mang sự ấm áp bình minh tới đồng cỏ thảo nguyên. | Chỉ mô tả màu vàng ấm áp, có phụ kiện hoa nhỏ; không được gán `Light` chỉ vì màu vàng. | `Low` |
| 5 | `heo_xam` | Heo Đám Mây Xám | `common` | `MEADOW_CRITTER` | `Neutral` *(Chưa đủ cơ sở)* | `Farm & Rural` | `Tank` | Cố định: Đuôi xù & vằn (`fluffy, stripes`). Truyền: Tăng HP nền, ngủ gật tự hồi sức. | Mẹ của `panda` & `bang_gia`; tiềm năng thức tỉnh thành hệ Khí/Bão nếu bổ sung nguyên tố Gió. | **[Hiện tại]:** Tròn lẳn như cục bông xám mềm mịn, thích nằm ngủ gà ngủ gật dưới nắng. **[Đề xuất]:** Dáng ngủ lì lợm giúp chịu đòn rất dẻo dai khi phòng thủ. | Tên mang nghĩa bóng "cục bông xám", chưa có yếu tố Băng hay Gió thật trong mô tả. | `Low` |
| 6 | `heo_cam` | Heo Quýt Ngọt | `common` | `NATURE_SEA` / `FOOD_SWEETS` | `Nature` | `Farm & Rural`, `Sweet & Culinary` | `Support` | Cố định: Lá cam (`leaf, spots`). Truyền: Hồi 10 Năng lượng khởi trận. | Nối sang nhánh Bánh & Trung thu (`BF-003,014`). | **[Hiện tại]:** Mũm mĩm màu cam rực rỡ với mùi hương trái cây tươi mát. **[Đề xuất]:** Quả cam mọng nước vùng vườn cây, tiếp thêm sinh lực cho đồng đội. | Tương đồng `heo_dau` với `acc=leaf` và chủ đề trái cây tươi. | `Medium` |
| 7 | `heo_panda` | Heo Gấu Trúc | `rare` | `NATURE_SEA` | `Nature` | `Cosplay & Cute Pet`, `Nature & Ancient` | `Tank` | Cố định: Gấu trúc & lá tre (`panda, leaf`). Truyền: Chỉ số HP/DEF cao. | Tiềm năng thức tỉnh thành *Võ Sư Tre Xanh* bằng vật phẩm Boss Rừng. | **[Hiện tại]:** Sinh ra từ Heo Bò Sữa và Heo Đám Mây, cực kỳ mê tre non và ngủ trưa. **[Đề xuất]:** Hộ vệ rừng trúc dùng thân hình dẻo dai che chắn cho đàn heo. | Gắn rõ ràng với rừng tre trúc & lá (`acc=leaf`), đã duyệt Batch 1 Rare. | `High` |
| 8 | `heo_matcha` | Heo Trà Xanh | `uncommon` | `FOOD_SWEETS` / `NATURE_SEA` | `Nature` | `Sweet & Culinary`, `Cosplay & Cute Pet` | `Support` | Cố định: Trà xanh (`bow, sparkle`). Truyền: Thanh tẩy 1 debuff nhẹ. | Hạt nhân của 7 công thức nhánh Ẩm thực, Hướng dương & Thần rừng. | **[Hiện tại]:** Mang sắc xanh thanh mát dịu nhẹ và chiếc nơ xinh xắn đậm chất Nhật Bản. **[Đề xuất]:** Nghệ nhân trà đạo vùng thảo nguyên, tinh chất lá trà giúp thanh tâm đồng đội. | Lá trà matcha xanh thanh mát nối sang `Thần Rừng` (`BF-042`) & `Hướng Dương` (`BF-033`). | `High` |
| 9 | `heo_socola` | Heo Sô-cô-la | `uncommon` | `FOOD_SWEETS` | `Neutral` *(Chưa xác định)* | `Sweet & Culinary` | `Support` | Cố định: Mũ đầu bếp (`hat_chef, hearts`). Truyền: Buff công thức nấu ăn tăng lực. | Tiến hóa theo nghề Barista/Đầu bếp (`BF-011,015,021,025,026`). | **[Hiện tại]:** Ngọt ngào như viên kẹo truffle, luôn thu hút mọi ánh nhìn trong chuồng. **[Đề xuất]:** Đầu bếp kẹo ngọt khởi xướng trào lưu tiệm bánh Pigora. | Chủ đề đầu bếp kẹo socola thuần túy, không có nguyên tố tự nhiên rõ rệt. | `Low` |
| 10 | `heo_nong_dan` | Heo Bác Nông Dân | `rare` | `MEADOW_CRITTER` / `ROYAL_WARRIOR` | `Earth` *(hoặc Neutral)* | `Farm & Rural` | `Tank` / `Support` | Cố định: Nón rơm (`hat_straw`). Truyền: +DEF & +Sản lượng nông trại. | Mở nhánh Chiến binh (`BF-035` → Tiểu Tướng Quân); nâng cấp Trưởng Thôn. | **[Hiện tại]:** Đội nón lá rơm đi tuần tra chuồng mỗi sáng, bảo vệ đàn heo con. **[Đề xuất]:** Người gác đồng ruộng cần mẫn, sẵn sàng cầm cuốc xẻng chống quái phá chuồng. | Rõ vai trò bảo vệ/tuần tra (`Tank/Support`), gắn bó đất đai (`Earth`/`Neutral`). Baseline chuẩn. | `Medium` |
| 11 | `heo_tieu_thu` | Heo Tiểu Thư Nơ Hồng | `rare` | `ROYAL_WARRIOR` | `Neutral` *(Chưa xác định)* | `Royal & Noble` | `Healer` | Cố định: Nơ lụa ngoại cỡ (`bow, hearts`). Truyền: Tăng % hồi máu nhận vào. | Mẹ trực tiếp của `Thiên Thần` (`BF-009/010`) & `Hoàng Tử` (`BF-013`). | **[Hiện tại]:** Duyên dáng, kiêu kỳ với đôi mắt lấp lánh và chiếc nơ lụa ngoại cỡ. **[Đề xuất]:** Tiểu thư vương thất, truyền cảm hứng giúp đồng đội giữ vững tinh thần. | Có yếu tố quý tộc (`ROYAL_WARRIOR`), nhưng hoàn toàn chưa có nguyên tố trong mô tả. | `Low` |
| 12 | `heo_bang_gia` | Heo Băng Giá | `rare` | `ICE_SNOW` | `Ice` | `Winter & Ocean`, `Magic & Occult` | `Control` | Cố định: Da pha lê + `aura=frost`. Truyền: Gây *Làm chậm* (Slow). | Gốc của 7 công thức Băng & Thủy (`chim_canh_cut`, `ky_si_bang`, `bach_ho`). | **[Hiện tại]:** Toát ra làn sương mát lạnh giữa ngày hè, da xanh pha lê lấp lánh. **[Đề xuất]:** Kết tinh của băng giá phương Bắc, bước đi đóng băng mặt đất. | Có `aura=frost` và mô tả sương lạnh/pha lê băng rõ 100%. Đã duyệt Batch 1. | `High` |
| 13 | `heo_thien_than` | Heo Thiên Thần | `epic` | `RADIANT_HEAVEN` | `Light` | `Heavenly & Angel` | `Healer` | Cố định: Cánh trắng + hào quang (`halo`). Truyền: Hồi HP + Giải trừ. | Tiến hóa thành `Thiên Sứ Ánh Sáng` (`BF-044`), lai tạo `Kỳ Lân Cầu Vồng`. | **[Hiện tại]:** Sở hữu đôi cánh trắng muốt và vòng hào quang thánh thiện tỏa sáng. **[Đề xuất]:** Sứ giả bình an hạ phàm từ tầng mây Thiên Giới. | Cánh trắng + `halo` + ánh sáng thánh thiện rõ 100% `Light` & `RADIANT_HEAVEN`. | `High` |
| 14 | `heo_ac_quy` | Heo Tiểu Ác Quỷ | `epic` | `DARK_MAGIC` | `Dark` *(phụ Fire)* | `Magic & Occult` | `Damage Dealer` | Cố định: Sừng + đuôi nhọn + `aura=fire`. Truyền: Passive *Hút máu* / *Chí mạng*. | Nòng cốt phe Bóng tối; có thể thức tỉnh Đại Ác Ma khi mở rộng Dark Clan. | **[Hiện tại]:** Tinh nghịch với cặp sừng nhỏ và đuôi mũi tên, nhưng thực ra lại rất thích được gãi bụng. **[Đề xuất]:** Tiểu yêu nghịch ngợm từ khe nứt bóng đêm, tuy nhỏ nhưng ra đòn rất hiểm. | Đại diện hiếm hoi phe Hắc Ám (`horns, tail=devil, aura=fire`). Đã duyệt Batch 2A (`fc01548`). | `High` |
| 15 | `heo_phi_hanh_gia` | Heo Phi Hành Gia | `epic` | `COSMIC_ORDER` | `Lightning` *(Tạm gán — Chưa rõ)* | `Space & Sci-Fi` | `Damage Dealer` | Cố định: Mũ kính vũ trụ (`helmet_astro, galaxy`). Truyền: +Tốc độ & +Xuyên giáp. | Tiến hóa trực tiếp thành `Tinh Vân Vũ Trụ` & `Ngân Hà`. | **[Hiện tại]:** Du hành qua dải ngân hà trên chiếc mũ kính vũ trụ để tìm thức ăn ngoài hành tinh. **[Đề xuất]:** Nhà thám hiểm tiền phong mở khóa bản đồ tinh cầu xa. | Rõ Clan `COSMIC_ORDER` & Theme `Space`; gán `Lightning` (năng lượng/laser) ở mức suy đoán vì 8 hệ chưa có hệ Space riêng (`DEC-04`). | `Low` |
| 16 | `heo_hoang_tu` | Heo Hoàng Tử | `epic` | `ROYAL_WARRIOR` | `Light` *(hoặc Earth/Neutral)* | `Royal & Noble` | `Support` | Cố định: Vương miện vàng (`crown, gold_coins`). Truyền: Buff +ATK% toàn đội. | Bố/mẹ của `Thần Tài`, `Tướng Quân`, `Hiệp Sĩ`, `Sư Tử Nhí`, `Đế Bánh Quy`. | **[Hiện tại]:** Mang dòng máu hoàng gia với vương miện vàng ròng và phong thái quý tộc. **[Đề xuất]:** Vị hoàng tử trẻ tập hợp hiệp sĩ và các gia tộc bảo vệ lục địa. | Rõ Clan & Role chỉ huy; nguyên tố chưa rõ rệt trong mô tả. Đã duyệt Batch 2A. | `Medium` |
| 17 | `heo_trung_thu` | Heo Đèn Lồng Trung Thu | `epic` | `FORTUNE_FESTIVAL` | `Fire` *(hoặc Light)* | `Festival & Seasonal` | `Support` / `Damage Dealer` | Cố định: Đèn lồng + `aura=fire`. Truyền: Tăng sát thương/sĩ khí ban đêm. | Lai tạo ra `Hỏa Long Vương`, `Thần Tài`, `Ông Già Noel Tuyết`. | **[Hiện tại]:** Mang theo ánh sáng ấm áp của đêm hội trăng rằm, tượng trưng cho đoàn viên. **[Đề xuất]:** Ngọn đèn lồng thắp lửa xua tan bóng tối đêm trăng. | Có `acc=lantern, aura=fire`; giao thoa giữa `Fire` (lửa đèn lồng) và `Light`. | `Medium` |
| 18 | `heo_rong_lua` | Heo Hỏa Long Vương | `legendary` | `DRAGON_CLAN` | `Fire` | `Dragon`, `Mythology & Eastern Beast` | `Damage Dealer` | Cố định: Cánh & vảy rồng (`wings, dragon, scales, aura=fire`). Truyền: *Thiêu đốt AoE*. | Tiến hóa thành `Hoàng Đạo Kim Long` (`BF-034`); lai `Phượng Hoàng`, `Rồng Ngọc`. | **[Hiện tại]:** Huyền thoại có vảy rồng rực cháy và đôi cánh uy nghiêm, báu vật của mọi nông trại. **[Đề xuất]:** Chiến tướng Long tộc giữ ngọn lửa cổ đại trong hang núi lửa. | Toàn bộ `scales + wings + dragon + aura=fire` + tên gọi khớp 100%. | `High` |
| 19 | `heo_than_tai` | Heo Thần Tài Vàng Ròng | `legendary` | `FORTUNE_FESTIVAL` | `Earth` *(hoặc Neutral/Kim)* | `Festival & Seasonal`, `Mythology & Eastern Beast` | `Support` | Cố định: Mão Thần Tài + thỏi vàng (`gold_coins`). Truyền: Passive *+Gold & Loot*. | Lai tạo ra `Hoàng Đạo Kim Long` (`BF-034`) & `Thiên Sứ` (`BF-044`). | **[Hiện tại]:** Skin vẽ riêng đặc biệt! Ôm thỏi vàng lớn mang tài lộc dồi dào cho chủ chuồng. **[Đề xuất]:** Vị thần giữ kho báu vương quốc, ban may mắn kinh tế cho đội thám hiểm. | Rõ Clan Tài Lộc & Role Support loot; `Earth` đại diện kim loại/kho báu (chưa có hệ Kim riêng). Đã duyệt Baseline. | `Medium` |
| 20 | `heo_cau_vong` | Heo Kỳ Lân Cầu Vồng | `legendary` | `RADIANT_HEAVEN` | `Light` | `Heavenly & Angel`, `Mythology & Eastern Beast` | `Hybrid` *(Buff + Cleanse)* | Cố định: Cánh mây (`wings, aura=rainbow`). Truyền: Xóa debuff & đa sắc. | Tiến hóa lên `Thiên Hà Kỳ Lân` (`BF-052`); lai `Kỳ Lân Biển`, `Tinh Vân`. | **[Hiện tại]:** Skin vẽ riêng huyền thoại! Tỏa sắc cầu vồng nhiệm màu và đôi cánh mây bồng bềnh. **[Đề xuất]:** Linh thú cầu nối ánh sáng bảy sắc giữa mặt đất và thiên giới. | Hiện tượng cầu vồng khúc xạ ánh sáng thuần khiết, gắn chặt nhánh `RADIANT`. | `High` |
| 21 | `heo_shiba` | Heo Hóa Trang Cún Shiba | `rare` | `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Cosplay & Cute Pet` | `Damage Dealer` *(Tốc độ/Trinh sát)* | Cố định: Tai cún (`sparkle`). Truyền: +SPD & tăng tỷ lệ tìm rương. | Cầu nối tạo ra `Mèo Thần Tài`, `Sư Tử Nhí` và `Hồ Ly Chín Đuôi`. | **[Hiện tại]:** Skin vẽ riêng siêu đáng yêu! Bé heo mặc bộ đồ cún Shiba cam mật ong với cặp tai tam giác vểnh tinh nghịch. **[Đề xuất]:** Chú trinh sát nhanh nhẹn chuyên đánh hơi kho báu ẩn trên bản đồ. | Thuần thú cưng hóa trang, không có phép thuật nguyên tố. Đã duyệt Batch 1. | `Low` |
| 22 | `heo_tra_sua` | Heo Trà Sữa Trân Châu | `epic` | `FOOD_SWEETS` | `Water` *(Tạm gán — Chưa rõ)* | `Sweet & Culinary` | `Support` | Cố định: Nắp vòm + ly trà (`hearts`). Truyền: Hồi Mana & Tốc độ nhẹ. | Đề xuất tiến hóa thẳng thành `Nữ Hoàng Trân Châu Vàng` (hiện đứt mạch). | **[Hiện tại]:** Skin vẽ riêng cực ngọt! Đội nắp vòm trà sữa trân châu đường đen và ôm ly trà sữa mát lạnh. **[Đề xuất]:** Thức uống tiếp tế không thể thiếu của mọi tiểu đội thám hiểm. | Rõ Clan Ẩm thực; là đồ uống lỏng nhưng chưa mang phép Thủy chuẩn → `Low` ở Element. | `Low` |
| 23 | `heo_mochi_dau` | Heo Bánh Mochi Dâu Tây | `epic` | `FOOD_SWEETS` / `NATURE_SEA` | `Nature` *(hoặc Neutral)* | `Sweet & Culinary` | `Healer` | Cố định: Cốc kem + dâu (`sparkle`). Truyền: Hồi HP nhẹ + Tạo khiên mềm. | Nối lên `Hoàng Đế Bánh Quy` (`BF-027`). | **[Hiện tại]:** Skin vẽ riêng mềm mịn! Nằm gọn trong cốc bánh ngọt phủ kem trắng và quả dâu tây đỏ mọng. **[Đề xuất]:** Chiếc bánh mềm giúp hấp thụ chấn động và hồi sức đồng minh. | Là con trực tiếp của `heo_dau` (`BF-022`), thừa hưởng phần nào `Nature` của Dâu Tây. | `Medium` |
| 24 | `heo_meo_may_man` | Heo Mèo Thần Tài | `legendary` | `FORTUNE_FESTIVAL` / `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Cosplay & Cute Pet`, `Festival & Seasonal` | `Support` | Cố định: Chuông vàng + Koban (`gold_coins`). Truyền: Tăng % rớt vật phẩm hiếm Boss. | Cụt nhánh (`parentUses=0`). Nên mở công thức bí mật cùng `Thần Tài` / `Phi Hành Gia`. | **[Hiện tại]:** Hóa thân Maneki-neko đeo chuông vàng, vẫy tay chiêu tài và ôm đồng Koban. **[Đề xuất]:** Biểu tượng chiêu tài xứ sở hoa anh đào, chuyên gọi vận may rớt đồ hiếm. | Hóa thân thú cưng chiêu tài, không mang nguyên tố tự nhiên rõ rệt. | `Low` |
| 25 | `heo_nu_hoang_tra_sua` | Heo Nữ Hoàng Trân Châu Vàng | `legendary` | `FOOD_SWEETS` / `ROYAL_WARRIOR` | `Water` *(Tạm gán — Chưa rõ)* | `Sweet & Culinary`, `Royal & Noble` | `Support` | Cố định: Vương miện & trượng trân châu (`gold_coins`). Truyền: Hồi Mana toàn đội. | **Cô lập (`childOf=NONE, parentUses=0`)** — Hợp tiến hóa từ `heo_tra_sua` + nguyên liệu sự kiện. | **[Hiện tại]:** Siêu phẩm Độc Quyền Piggy Pass Mùa 1! Đội vương miện trà sữa hoàng kim và trượng trân châu rực rỡ. **[Đề xuất]:** Nữ hoàng của Hội Ẩm Thực, quyền trượng tạo suối năng lượng tiếp sức đội hình. | Tương tự `tra_sua`, rõ Clan/Role nhưng chưa đủ cơ sở nguyên tố cứng. | `Low` |
| 26 | `heo_tien_hoa_anh_dao` | Heo Tiên Hoa Anh Đào | `legendary` | `NATURE_SEA` / `RADIANT_HEAVEN` | `Nature` | `Nature & Ancient`, `Magic & Occult` | `Healer` | Cố định: Cánh bướm & vòng hoa (`hearts`). Truyền: Hồi máu diện rộng + Giải debuff. | **Cô lập (`childOf=NONE, parentUses=0`)** — Đề xuất cầu nối lai bí mật mùa Xuân với `hoa_huong_duong`/`thien_than`. | **[Hiện tại]:** Siêu phẩm Banner Gacha Mùa 1! Đôi cánh bướm anh đào trong suốt và vòng hoa xuân bay bổng. **[Đề xuất]:** Tinh linh hoa xuân canh giữ Vườn Hoa Anh Đào Zone 5A. | Rõ bản sắc thực vật/hoa xuân `Nature` & vai trò `Healer`. | `High` |
| 27 | `heo_phi_hanh_gia_meo` | Heo Phi Hành Gia Mèo | `legendary` | `COSMIC_ORDER` / `MEADOW_CRITTER` | `Lightning` *(Tạm gán — Chưa rõ)* | `Space & Sci-Fi`, `Cosplay & Cute Pet` | `Damage Dealer` *(Assassin tốc độ)* | Cố định: Mũ phi hành gia tai mèo (`sparkle`). Truyền: +SPD & né đòn. | **Cô lập (`childOf=NONE, parentUses=0`)** — Đề xuất công thức bí mật `phi_hanh_gia` + `meo_may_man`. | **[Hiện tại]:** Siêu phẩm Banner Gacha Mùa 1! Mũ phi hành gia tai mèo dễ thương du hành qua ngân hà kẹo ngọt. **[Đề xuất]:** Đặc công không gian nhanh nhẹn với bộ phản lực tai mèo. | Trùng chủ đề với `phi_hanh_gia`; nguyên tố chưa rõ rệt trong 8 hệ chuẩn. | `Low` |
| 28 | `heo_lan_su_rong` | Heo Lân Sư Rồng | `epic` | `FORTUNE_FESTIVAL` / `FOUR_SYMBOLS` | `Fire` | `Festival & Seasonal`, `Mythology & Eastern Beast` | `Control` / `Support` | Cố định: Đầu lân đỏ vàng + trống hội (`aura=fire`). Truyền: Đánh trống gây *Choáng* & tăng sĩ khí. | **Cô lập (`childOf=NONE, parentUses=0`)** — Đề xuất nối từ `trung_thu` + Đá Lễ Hội Boss. | **[Hiện tại]:** Skin Sự Kiện Lễ Hội! Bé heo đội đầu lân đỏ-vàng rực rỡ bên trống hội và chuông may mắn. **[Đề xuất]:** Linh vật múa lân xua đuổi tà ma, nhịp trống làm rung chuyển đội hình địch. | Có `aura=fire` + màu sắc lễ hội lửa & vai trò xua tà khí rõ ràng. | `High` |
| 29 | `heo_tho_ngoc` | Heo Thỏ Ngọc Cung Trăng | `legendary` | `FORTUNE_FESTIVAL` / `RADIANT_HEAVEN` | `Light` | `Festival & Seasonal`, `Mythology & Eastern Beast` | `Healer` / `Support` | Cố định: Tai thỏ trắng + ánh trăng rằm (`sparkle`). Truyền: Tăng mạnh chỉ số vào ban đêm (`night`). | **Cô lập (`childOf=NONE, parentUses=0`)** — Mở công thức bí mật `trung_thu` vào `night`. | **[Hiện tại]:** Skin Sự Kiện Huyền Thoại! Đôi tai thỏ ngọc trắng muốt, ôm bánh trung thu dưới ánh trăng rằm vàng óng. **[Đề xuất]:** Thỏ Ngọc giã thuốc trường sinh trên cung trăng, ban ánh sáng dịu êm ban đêm. | Gắn trực tiếp với ánh trăng rằm (`Light`) và lễ hội truyền thuyết Á Đông. | `High` |
| 30 | `heo_banh_macaron` | Heo Bếp Trưởng Macaron | `rare` | `FOOD_SWEETS` | `Neutral` *(Chưa xác định)* | `Sweet & Culinary` | `Support` | Cố định: Mũ đầu bếp + macaron (`sparkle`). Truyền: Tăng hiệu quả Chế biến món ăn. | Bố/mẹ tạo `Hoàng Đế Bánh Quy` (`BF-028`) & `Thiên Nga Trắng` (`BF-029`). | **[Hiện tại]:** Mùa 2 Tiệm Bánh Ngọt! Đội mũ đầu bếp trắng tinh ôm bánh macaron dâu thơm lừng. **[Đề xuất]:** Bếp trưởng sáng tạo các món bánh chiến thuật cho toàn đội. | Đã duyệt Batch 1; thuần đầu bếp tiệm bánh, không có nguyên tố. | `Low` |
| 31 | `heo_ca_phe_sua` | Heo Cà Phê Sữa Đá | `epic` | `FOOD_SWEETS` | `Ice` *(hoặc Neutral — Chưa rõ)* | `Sweet & Culinary` | `Support` *(Tăng Haste/Tốc độ)* | Cố định: Ly cà phê đá (`sparkle`). Truyền: Passive *Tỉnh Táo (+Tốc độ hành động)*. | Tiến hóa thành `Hoàng Đế Bánh Quy` (`BF-028`). | **[Hiện tại]:** Mùa 2 Hương Vị Việt! Bộ lông nâu caramel béo ngậy cùng ly cà phê sữa đá mát lạnh. **[Đề xuất]:** Món đặc sản tiếp năng lượng giúp đồng đội tỉnh táo và hành động nhanh hơn. | Đã duyệt Batch 2A (`fc01548`). Gán Role Haste cực hợp tính chất cà phê, nhưng Element Ice/Neutral vẫn là `Low`. | `Low` |
| 32 | `heo_hoang_de_banh_quy` | Heo Hoàng Đế Bánh Quy | `legendary` | `FOOD_SWEETS` / `ROYAL_WARRIOR` | `Earth` *(hoặc Neutral — Chưa rõ)* | `Sweet & Culinary`, `Royal & Noble` | `Hybrid` *(Tank/Support)* | Cố định: Áo choàng + vương miện bánh gừng (`gold_coins`). Truyền: Tăng HP toàn nhóm Ẩm thực. | Cụt nhánh (`parentUses=0`). Thủ lĩnh nhánh Tiệm Bánh Ngọt. | **[Hiện tại]:** Huyền Thoại Mùa 2! Khoác áo choàng hoàng gia và vương miện bánh quy gừng vàng óng. **[Đề xuất]:** Vị vua cai quản Tiệm Bánh Hoàng Gia, bảo trợ mọi đầu bếp Pigora. | Bánh gừng cứng cáp + hoàng gia nhưng thiếu nguyên tố phép thật sự. | `Low` |
| 33 | `heo_may_keo_bong` | Heo Mây Kẹo Bông | `epic` | `FOOD_SWEETS` | `Neutral` *(Chưa đủ cơ sở)* | `Sweet & Culinary` | `Tank` / `Support` | Cố định: Đám mây kẹo bông (`rainbow`). Truyền: Giảm sát thương vật lý (nệm mềm). | **Cô lập (`childOf=NONE, parentUses=0`)** — Gợi ý nối từ `mochi_dau + xam`. | **[Hiện tại]:** Banner Mùa 2! Chú heo bồng bềnh như đám mây kẹo bông ngọt ngào giữa tiệm bánh pastel. **[Đề xuất]:** Tấm nệm bông êm ái che chở đồng đội khỏi đòn đánh vật lý. | Thuần kẹo ngọt pastel, không có nguyên tố trong 8 hệ chuẩn. | `Low` |
| 34 | `heo_rong_vang_hoang_hon` | Heo Rồng Vàng Hoàng Hôn | `legendary` | `DRAGON_CLAN` | `Fire` *(phụ Light)* | `Dragon`, `Mythology & Eastern Beast` | `Damage Dealer` | Cố định: Vảy cam rực + hào quang hoàng hôn (`aura=fire`). Truyền: Đánh tầm xa gây Thiêu đốt. | **Cô lập (`childOf=NONE, parentUses=0`)** — Đề xuất công thức bí mật `rong_lua` lúc hoàng hôn (`sunset`). | **[Hiện tại]:** Huyền Thoại Banner Mùa 2! Vảy rồng ánh cam rực rỡ hòa cùng vầng hào quang hoàng hôn ấm áp. **[Đề xuất]:** Hậu duệ Long tộc hấp thụ ráng chiều, tung ra luồng hơi thở hoàng hôn rực lửa. | Có vảy rồng + `aura=fire` + hào quang hoàng hôn rõ hệ `Fire` & `DRAGON_CLAN`. | `High` |
| 35 | `heo_thien_nga_trang` | Heo Thiên Nga Trắng | `epic` | `NATURE_SEA` / `RADIANT_HEAVEN` | `Water` *(hoặc Light)* | `Royal & Noble`, `Winter & Ocean` | `Healer` / `Support` | Cố định: Vương miện ngọc trai + cánh thiên nga (`sparkle`). Truyền: +Né tránh & +Heal nhẹ. | Cụt nhánh (`parentUses=0`). Gợi ý làm cầu nối lai với `tien_ca_ngoc` hoặc `thien_su`. | **[Hiện tại]:** Mùa 2 Sàn Diễn! Bé heo đội vương miện ngọc trai cùng đôi cánh thiên nga trắng muốt thanh lịch. **[Đề xuất]:** Vũ công mặt hồ lướt trên làn nước, né tránh uyển chuyển và trị thương nhẹ. | Mang vương miện ngọc trai + thiên nga mặt hồ, giao thoa Thủy/Quang. | `Medium` |
| 36 | `heo_su_tu_nho` | Heo Sư Tử Nhí | `legendary` | `MEADOW_CRITTER` / `ROYAL_WARRIOR` | `Fire` *(hoặc Earth)* | `Cosplay & Cute Pet`, `Knight & Warrior` | `Damage Dealer` | Cố định: Bờm cam vàng + `aura=fire`. Truyền: *Tiếng Gầm Uy Nghi* (-ATK địch). | Bố/mẹ trực tiếp của `Bạch Hổ Lôi Thần` (`BF-057`). | **[Hiện tại]:** Huyền Thoại Sàn Diễn! Hóa trang bờm sư tử cam vàng oai vệ nhưng vẫn tròn ủm siêu cưng. **[Đề xuất]:** Tiểu mãnh thú thảo nguyên luôn mơ ước trở thành vua của muôn loài. | Có `aura=fire` và là tiền thân của Bạch Hổ; tuy nhiên bản chất là cosplay sư tử → `Medium`. | `Medium` |
| 37 | `heo_chim_canh_cut` | Heo Chim Cánh Cụt | `epic` | `ICE_SNOW` / `NATURE_SEA` | `Ice` *(phụ Water)* | `Winter & Ocean`, `Cosplay & Cute Pet` | `Damage Dealer` / `Control` | Cố định: Bộ cánh cụt + `aura=frost`. Truyền: Trượt băng tăng Tốc đánh. | Cụt nhánh (`parentUses=0`). Hợp nối tiếp nhánh Băng/Biển Bắc Cực. | **[Hiện tại]:** Mùa Đông Bắc Cực! Bé heo khoác bộ áo chim cánh cụt xanh trắng cùng khăn quàng cổ ấm áp. **[Đề xuất]:** Chiến binh vùng cực trượt trên lớp băng mỏng tấn công bất ngờ. | Mô tả Bắc Cực + `aura=frost` + con trực tiếp của `bang_gia` (`BF-031`). Đã duyệt Batch 2A. | `High` |
| 38 | `heo_ky_lan_bien` | Heo Kỳ Lân Biển Cả | `mythic` | `NATURE_SEA` | `Water` | `Winter & Ocean`, `Mythology & Eastern Beast` | `Damage Dealer` / `Healer` | Cố định: Sừng ngọc trai + vây cá tiên (`rainbow`). Truyền: Điều khiển thủy triều AoE. | Cha/mẹ của `Băng Long Chí Tôn` (`BF-050`) & `Tiên Cá Ngọc Trai` (`BF-053`). | **[Hiện tại]:** Huyền Thoại Đại Dương! Sừng kỳ lân ngọc trai lấp lánh cùng vây cá tiên rực rỡ sắc cầu vồng. **[Đề xuất]:** Thần thú hộ vệ đại dương Pigora, thống lĩnh các dòng hải lưu sâu. | Bằng chứng Đại Dương + Thủy triều + Vây cá 100% `Water` & `NATURE_SEA`. | `High` |
| 39 | `heo_hoa_huong_duong` | Heo Hoa Hướng Dương | `epic` | `NATURE_SEA` / `RADIANT_HEAVEN` | `Nature` *(phụ Light)* | `Farm & Rural`, `Nature & Ancient` | `Support` / `Healer` | Cố định: Vòng hoa hướng dương (`sparkle`). Truyền: Hồi Mana & HP mạnh vào ban ngày (`day`). | Lai tạo thành `Thần Rừng Cổ Thụ` (`BF-042`) & `Thái Dương Thần Thú` (`BF-047`). | **[Hiện tại]:** Ánh Dương Rực Rỡ! Bé heo đội vòng hoa hướng dương vàng óng luôn hướng về mặt trời. **[Đề xuất]:** Đóa hoa hấp thụ quang năng biến thành sinh lực cho đội hình. | Hoa thực vật quang hợp + là mẹ trực tiếp của Thần Rừng & Thái Dương. Đã duyệt Batch 2A. | `High` |
| 40 | `heo_hoang_dao_rong` | Heo Hoàng Đạo Kim Long | `mythic` | `DRAGON_CLAN` | `Light` *(hoặc Fire)* | `Dragon`, `Mythology & Eastern Beast` | `Damage Dealer` | Cố định: Vảy kim long + ngọc châu (`gold_coins`). Truyền: *Long Ấn* tăng Chí mạng. | Tiến hóa trực tiếp thành **`heo_hoang_kim_thanh_long`** (`BF-056`). | **[Hiện tại]:** Tuyệt Tác Huyền Thoại! Vảy kim long rực rỡ cùng ngọc châu mang lại đại cát cho nông trại. **[Đề xuất]:** Chiến long hoàng đạo nắm giữ long châu định mệnh trước khi hóa Thánh Long. | Rõ 100% `DRAGON_CLAN`; giữa `Light` (hoàng đạo/thần thánh) và `Fire` (con của Hỏa Long) có 2 góc nhìn → `Medium`. | `Medium` |
| 41 | `heo_tuong_quan` | Heo Tiểu Tướng Quân | `epic` | `ROYAL_WARRIOR` | `Earth` *(hoặc Fire)* | `Knight & Warrior`, `Mythology & Eastern Beast` | `Tank` / `Support` | Cố định: Giáp tướng + cờ chiến thắng (`aura=fire`). Truyền: Buff +ATK tuyến đầu. | Tiền thân tiến hóa trực tiếp thành `Heo Hiệp Sĩ Hoàng Kim` (`BF-037`). | **[Hiện tại]:** Chiến Binh Chibi! Bé heo đội mũ giáp tướng quân oai phong cầm cờ chiến thắng rực rỡ. **[Đề xuất]:** Vị tướng trẻ dẫn đầu quân đoàn Pigora bảo vệ biên cương vương quốc. | Rõ vai trò tướng quân (`ROYAL_WARRIOR`); có `aura=fire` nhưng mặc giáp thép/đất → `Medium`. | `Medium` |
| 42 | `heo_vu_tru_tinh_van` | Heo Tinh Vân Vũ Trụ | `celestial` | `COSMIC_ORDER` | `Dark` *(Tạm gán — Chưa rõ)* | `Space & Sci-Fi` | `Control` | Cố định: Lông tím tinh vân (`rainbow`). Truyền: Hút trọng lực gom mục tiêu. | Tạo ra `Phù Thủy` (`BF-039`), `Ngân Hà` (`BF-046`), `Chiến Thần Không Gian` (`BF-054`). | **[Hiện tại]:** Tuyệt Tác Ngân Hà! Bộ lông tím ngân hà lấp lánh ánh sao và vầng tinh vân huyền ảo. **[Đề xuất]:** Thực thể trọng lực sinh ra từ bụi sao sâu thẳm. | Rõ `COSMIC_ORDER` & `Control` (hút trọng lực); trong 8 nguyên tố gốc chưa có hệ Cosmic/Gravity nên gán tạm `Dark` (vực sâu vũ trụ) cần quyết định ở `DEC-04`. | `Low` |
| 43 | `heo_hiep_si` | Heo Hiệp Sĩ Hoàng Kim | `epic` | `ROYAL_WARRIOR` | `Light` *(hoặc Earth)* | `Knight & Warrior` | `Tank` | Cố định: Giáp vàng + khiên trái tim (`sparkle`). Truyền: *Khiên Hiệp Sĩ* đỡ đòn cho đồng minh yếu máu. | Tiến hóa lên `Kỵ Sĩ Băng Giá` (`BF-041`) hoặc `Chiến Thần Không Gian` (`BF-054`). | **[Hiện tại]:** Chiến Binh Chibi! Bé heo khoác giáp vàng lấp lánh, khiên trái tim và mũ chiến binh oai vệ. **[Đề xuất]:** Hiệp sĩ thánh điện lấy tấm khiên trái tim che chắn cho kẻ yếu. | Rõ Clan & Role Tanker tuyệt đối; thiên về `Light` hoặc `Earth` → `Medium`. | `Medium` |
| 44 | `heo_noel_tuyet` | Heo Ông Già Noel Tuyết | `legendary` | `ICE_SNOW` / `FORTUNE_FESTIVAL` | `Ice` | `Festival & Seasonal`, `Winter & Ocean` | `Support` | Cố định: Râu trắng + túi quà + `aura=frost`. Truyền: Ném quà tặng buff ngẫu nhiên đồng minh. | Cụt nhánh (`parentUses=0`). Giữ vai trò Tướng Sự Kiện Mùa Đông. | **[Hiện tại]:** Huyền Thoại Mùa Đông! Bộ râu trắng bông xốp cùng mũ Noel đỏ và túi quà giáng sinh. **[Đề xuất]:** Ông già Noel cưỡi gió tuyết mang quà tiếp viện giữa trận đánh. | Rõ `Ice` (`aura=frost`, Mùa Đông) & `Support` tặng quà. | `High` |
| 45 | `heo_phu_thuy` | Heo Phù Thủy Bóng Đêm | `epic` | `DARK_MAGIC` | `Dark` | `Magic & Occult` | `Control` / `Damage Dealer` | Cố định: Nón phù thủy tím + đũa sao đêm (`sparkle`). Truyền: *Lời Nguyền* giảm giáp/cấm hồi máu. | Nối lên `Hồ Ly Chín Đuôi` (`BF-051`); hạt nhân phát triển nhánh Dark Magic. | **[Hiện tại]:** Phép Thuật Bí Ẩn! Đội nón phù thủy tím lấp lánh cùng cây đũa sao đêm siêu huyền ảo. **[Đề xuất]:** Bậc thầy ma thuật bóng đêm nghiên cứu cổ thư thất truyền. | Gắn chặt ma thuật & bóng đêm trong cả tên lẫn ngoại hình (`Dark` 100%). Đã duyệt Baseline. | `High` |
| 46 | `heo_phuong_hoang` | Heo Phượng Hoàng Lửa | `mythic` | `RADIANT_HEAVEN` / `FOUR_SYMBOLS` | `Fire` | `Mythology & Eastern Beast` | `Damage Dealer` / `Hybrid` | Cố định: Cánh chim lửa + đuôi phượng (`aura=fire`). Truyền: *Tái Sinh Niết Bàn* (Hồi sinh 1 lần). | Nối lên `Thái Dương` (`BF-047`) & `Chu Tước` (`BF-059`). | **[Hiện tại]:** Huyền Thoại Tái Sinh! Đôi cánh lửa vàng cam rực cháy mang nguồn sinh khí bất diệt. **[Đề xuất]:** Thần điểu bất tử trỗi dậy từ tro tàn chiến trận. | `aura=fire` + cánh lửa + lore tái sinh rõ 100% `Fire`. Đã duyệt trực tiếp từ Chủ DA. | `High` |
| 47 | `heo_ky_si_bang` | Heo Kỵ Sĩ Băng Giá | `epic` | `ICE_SNOW` / `ROYAL_WARRIOR` | `Ice` | `Knight & Warrior`, `Winter & Ocean` | `Damage Dealer` / `Control` | Cố định: Giáp pha lê băng + kiếm tuyết (`aura=frost`). Truyền: *Kiếm Tuyết Đóng Băng*. | Tiến hóa thành `Băng Long Chí Tôn` (`BF-050`) & `Huyền Vũ` (`BF-055`). | **[Hiện tại]:** Hiệp Sĩ Phương Bắc! Khoác bộ giáp pha lê băng xanh biếc cùng thanh kiếm tuyết lấp lánh. **[Đề xuất]:** Chiến binh tiên phong của thành trì băng giá phương Bắc. | Đầy đủ dữ liệu Giáp băng + Kiếm tuyết + `aura=frost`. | `High` |
| 48 | `heo_than_rung` | Heo Thần Rừng Cổ Thụ | `mythic` | `NATURE_SEA` | `Nature` | `Nature & Ancient`, `Mythology & Eastern Beast` | `Control` / `Tank` | Cố định: Vương miện cành lá phát sáng (`sparkle`). Truyền: *Rễ Cổ Thụ* trói chân Boss. | Cụt nhánh (`parentUses=0`). Rất hợp làm **Thủ hộ / Boss Zone 3**. | **[Hiện tại]:** Huyền Thoại Rừng Xanh! Mang vương miện cành lá phát sáng và linh khí thiên nhiên thuần khiết. **[Đề xuất]:** Cổ thần bảo hộ rừng thiêng Zone 3 suốt hàng nghìn năm. | Linh khí thiên nhiên + cành lá phát sáng rõ 100% `Nature`. | `High` |
| 49 | `heo_rong_ngoc` | Heo Rồng Ngọc Lục Bảo | `epic` | `DRAGON_CLAN` / `NATURE_SEA` | `Nature` | `Dragon`, `Mythology & Eastern Beast` | `Hybrid` *(Tank/Warrior)* | Cố định: Vảy ngọc lục bảo + sừng pha lê (`sparkle`). Truyền: *Vảy Ngọc* kháng sát thương phép. | Nối lên `Ngọc Bích Hoàng Gia` (`BF-049`); dòng Rồng hệ Mộc. | **[Hiện tại]:** Song Long Bảo Ngọc! Vảy ngọc lục bảo lấp lánh cùng cặp sừng pha lê xanh biếc quý hiếm. **[Đề xuất]:** Long tộc sống ẩn dật giữa rừng ngọc lục bảo, hòa hợp với thiên nhiên. | Vảy rồng ngọc lục bảo + sinh ra từ `heo_matcha` (`BF-043`) rõ `DRAGON` + `Nature`. | `High` |
| 50 | `heo_thien_su` | Heo Thiên Sứ Ánh Sáng | `celestial` | `RADIANT_HEAVEN` | `Light` | `Heavenly & Angel` | `Healer` / `Support` | Cố định: Cánh thiên sứ vàng + hào quang thánh (`gold_coins`). Truyền: Hồi sinh & giải toàn bộ debuff. | Bố/mẹ tạo `Chí Tôn`, `Thanh Long`, `Nữ Thần Ánh Sáng`. | **[Hiện tại]:** Cột Mốc Loài Thứ 50! Đôi cánh thiên sứ vàng rực cùng vầng hào quang thánh thiện tỏa sáng. **[Đề xuất]:** Tổng lãnh thiên sứ dẫn dắt ánh sáng cứu rỗi quân đoàn Pigora. | 100% rõ `Light` & `RADIANT_HEAVEN`. | `High` |
| 51 | `heo_ho_phach` | Heo Hổ Phách Cổ Đại | `epic` | `NATURE_SEA` *(Mầm Dinosaur)* | `Earth` | `Nature & Ancient`, `Ancient Civilization` | `Tank` | Cố định: Tinh thể hổ phách cổ đại (`sparkle`). Truyền: *Hóa Thạch* giảm sát thương vật lý. | Nối lên `Huyền Vũ` (`BF-055`). **Hạt nhân mở nhánh Khủng Long / Tiền sử (`Dinosaur`)!** | **[Hiện tại]:** Kho Báu Hổ Phách! Bộ lông vàng mật ong trong suốt ẩn chứa tinh thể cổ đại lấp lánh. **[Đề xuất]:** Hóa thạch sống lưu giữ ADN tiền sử của thế giới Pigora. | Tinh thể khoáng vật cổ đại + kết nối thẳng lên Huyền Vũ Băng Thạch. Đã duyệt Batch 2A. | `High` |
| 52 | `heo_ngan_ha` | Heo Ngân Hà Vũ Trụ | `celestial` | `COSMIC_ORDER` | `Light` *(hoặc Cosmic/Lightning)* | `Space & Sci-Fi` | `Damage Dealer` | Cố định: Dải sao tím xanh + hành tinh xoay (`rainbow`). Truyền: *Mưa Sao Băng* AoE. | Nối lên `Chí Tôn Khởi Nguyên` (`BF-048`) & `Thiên Hà Kỳ Lân` (`BF-052`). | **[Hiện tại]:** Huyền Thoại Dải Ngân Hà! Khoác dải sao tím xanh lung linh và vòng hành tinh xoay quanh. **[Đề xuất]:** Thực thể mang cả hệ hành tinh quay quanh, trút mưa sao băng xuống chiến trường. | Rõ Clan `COSMIC_ORDER` & DPS; ánh sao nên gán `Light` ở mức `Medium` (hoặc chờ `DEC-04`). | `Medium` |
| 53 | `heo_thai_duong` | Heo Thái Dương Thần Thú | `mythic` | `RADIANT_HEAVEN` | `Fire` *(phụ Light)* | `Mythology & Eastern Beast`, `Heavenly & Angel` | `Damage Dealer` / `Support` | Cố định: Hào quang mặt trời (`aura=fire`). Truyền: *Nhật Quang* đốt cháy địch + buff ATK đội. | Nối lên `Nữ Thần Ánh Sáng` (`BF-058`) & `Chu Tước` (`BF-059`). | **[Hiện tại]:** Thần Thoại Mặt Trời! Khoác vầng hào quang thái dương vàng rực rỡ và sưởi ấm cả nông trại. **[Đề xuất]:** Mặt trời thu nhỏ đốt cháy bóng tối và tiếp sức mạnh cho đồng minh. | Hào quang mặt trời + `aura=fire` + liên kết trực tiếp với Hướng Dương & Phượng Hoàng. | `High` |
| 54 | `heo_chi_ton_vu_tru` | Heo Chí Tôn Khởi Nguyên | `celestial` | `COSMIC_ORDER` / `RADIANT_HEAVEN` | `Light` *(Tối thượng)* | `Space & Sci-Fi`, `Mythology & Eastern Beast` | `Hybrid` *(Boss/DPS tối thượng)* | Cố định: Ngự trên ngân hà + vương miện tinh tú (`rainbow`). Truyền: Bỏ qua một phần kháng nguyên tố. | Cụt nhánh (`parentUses=0`). Đỉnh cao dòng Cosmos; ứng viên Raid Boss. | **[Hiện tại]:** Chí Tôn Tối Thượng! Ngự trên dải ngân hà khởi nguyên với vương miện tinh tú bất diệt. **[Đề xuất]:** Thực thể khởi nguyên chứng kiến sự hình thành của lục địa Pigora. | Hội tụ từ `Ngân Hà` + `Thiên Sứ` (`BF-048`), bản chất vương miện tinh tú tối cao. | `High` |
| 55 | `heo_ngoc_bich` | Heo Ngọc Bích Hoàng Gia | `epic` | `ROYAL_WARRIOR` / `NATURE_SEA` | `Water` *(hoặc Earth)* | `Royal & Noble`, `Mythology & Eastern Beast` | `Support` / `Tank` | Cố định: Xanh ngọc bích + trâm ngọc (`sparkle`). Truyền: Tăng Kháng phép đồng đội. | Nối lên `Tiên Cá Ngọc Trai` (`BF-053`). | **[Hiện tại]:** Quý Tộc Phương Đông! Bộ lông xanh ngọc bích mượt mà cùng trâm ngọc lấp lánh. **[Đề xuất]:** Bảo vật hoàng cung phương Đông, viên ngọc bích hộ mệnh chống tà thuật. | Rõ Clan & Role; đá ngọc bích nghiêng giữa `Earth` (đá quý) và `Water` (con nối sang Tiên Cá) → `Medium`. | `Medium` |
| 56 | `heo_huyen_thoai_rong_bang` | Heo Băng Long Chí Tôn | `celestial` | `DRAGON_CLAN` / `ICE_SNOW` | `Ice` | `Dragon`, `Winter & Ocean`, `Mythology & Eastern Beast` | `Control` / `Damage Dealer` | Cố định: Cánh pha lê tuyết + sừng băng long (`aura=frost`). Truyền: *Bão Tuyết Toàn Sân*. | Cụt nhánh (`parentUses=0`). Thủ lĩnh Băng Tộc & ứng viên Boss Đỉnh Băng. | **[Hiện tại]:** Chí Tôn Băng Giá! Đôi cánh pha lê tuyết vĩnh cửu và sừng băng long huyền thoại. **[Đề xuất]:** Cổ long ngủ sâu dưới sông băng, một cái vỗ cánh đủ đóng băng cả biển lớn. | 100% `DRAGON` + `Ice` (`aura=frost`). | `High` |
| 57 | `heo_ho_ly_tinh` | Heo Hồ Ly Chín Đuôi | `mythic` | `FOUR_SYMBOLS` / `DARK_MAGIC` | `Fire` *(Hồ hỏa lam)* | `Mythology & Eastern Beast`, `Magic & Occult` | `Control` / `Damage Dealer` | Cố định: Tai cáo + 9 đuôi lửa lam (`aura=fire`). Truyền: *Mê Hoặc* khiến địch mất kiểm soát. | Cụt nhánh (`parentUses=0`). Tiềm năng Boss Mê Cung hoặc thức tỉnh Cửu Vĩ Thiên Hồ. | **[Hiện tại]:** Thần Thoại Quyến Rũ! Đôi tai hồ ly trắng hồng cùng 9 chiếc đuôi lửa lam huyền bí. **[Đề xuất]:** Yêu linh ngàn năm tu luyện nơi rừng đêm, dùng hồ hỏa lam mê hoặc tâm trí kẻ địch. | `aura=fire` + 9 đuôi lửa lam + phép thuật (`BF-051` từ Phù Thủy). Đã duyệt Baseline chuẩn. | `High` |
| 58 | `heo_thien_ha_ky_lan` | Heo Thiên Hà Kỳ Lân | `celestial` | `RADIANT_HEAVEN` / `COSMIC_ORDER` | `Light` | `Mythology & Eastern Beast`, `Space & Sci-Fi` | `Damage Dealer` / `Hybrid` | Cố định: Sừng pha lê ánh trăng + cánh sao băng (`rainbow`). Truyền: Xuyên giáp theo Tốc độ. | Cụt nhánh (`parentUses=0`). Đỉnh cao dòng Kỳ Lân. | **[Hiện tại]:** Chí Tôn Kỳ Lân! Sừng pha lê ánh trăng và đôi cánh sao băng rực rỡ dải thiên hà. **[Đề xuất]:** Thánh thú vượt không gian với tốc độ ánh sáng trăng sao. | Kết hợp trực tiếp `Kỳ Lân Cầu Vồng` (`Light`) + `Ngân Hà` (`BF-052`). | `High` |
| 59 | `heo_tien_ca_ngoc` | Heo Tiên Cá Ngọc Trai | `mythic` | `NATURE_SEA` | `Water` | `Winter & Ocean`, `Mythology & Eastern Beast` | `Healer` / `Support` | Cố định: Đuôi tiên cá + vương miện san hô (`sparkle`). Truyền: *Khúc Hát Biển Sâu* (Heal + Shield). | Cụt nhánh (`parentUses=0`). Thủ hộ lý tưởng cho **Dungeon Zone 4 (Biển Sâu)**. | **[Hiện tại]:** Thần Thoại Biển Sâu! Đuôi tiên cá lấp lánh ngọc trai cùng vương miện san hô quý hiếm. **[Đề xuất]:** Công chúa đại dương dùng tiếng hát chữa lành thương tích cho toàn quân. | Biển sâu + đuôi tiên cá + san hô = 100% `Water` & `NATURE_SEA`. | `High` |
| 60 | `heo_chien_than_khong_gian` | Heo Chiến Thần Không Gian | `celestial` | `COSMIC_ORDER` / `ROYAL_WARRIOR` | `Lightning` *(hoặc Energy)* | `Space & Sci-Fi`, `Knight & Warrior`, `Robot/Mecha` *(tiềm năng)* | `Damage Dealer` | Cố định: Giáp năng lượng ánh sao + cánh tinh vân (`rainbow`). Truyền: Sát thương bùng nổ xuyên khiên. | Cụt nhánh (`parentUses=0`). **Cầu nối tự nhiên sang chủ đề `Robot / Mecha`!** | **[Hiện tại]:** Cột Mốc Loài Thứ 60! Giáp năng lượng ánh sao và đôi cánh tinh vân tối thượng. **[Đề xuất]:** Chiến binh mặc chiến giáp công nghệ cao cấp bảo vệ biên giới thiên hà. | Rõ Clan & Role DPS giáp năng lượng; gắn `Lightning` đại diện cho năng lượng công nghệ → `Medium`. | `Medium` |
| 61 | `heo_huyen_vu` | Heo Huyền Vũ Băng Thạch | `mythic` | `FOUR_SYMBOLS` / `ICE_SNOW` | `Water` *(phụ Earth/Ice)* | `Mythology & Eastern Beast`, `Winter & Ocean` | `Tank` | Cố định: Mai ngọc bích cổ văn + băng tinh (`sparkle`). Truyền: *Phản Sát Thương* + Giáp cổ văn. | Nối lên `Thái Cực Thần Thú` (`BF-060`). Là 1 trong Tứ Tượng Phương Bắc. | **[Hiện tại]:** Thần thú phương Bắc mang mai ngọc bích khắc cổ văn và băng tinh vĩnh cửu. **[Đề xuất]:** Bức tường thành bất khả xâm phạm của Tứ Tượng. | Thần thú phương Bắc (hành Thủy theo Tứ Tượng) + mai đá băng = 100% `FOUR_SYMBOLS` & `Tank`. | `High` |
| 62 | `heo_hoang_kim_thanh_long` | Heo Hoàng Kim Thánh Long | `celestial` | `DRAGON_CLAN` / `FOUR_SYMBOLS` | `Lightning` *(hoặc Wind/Light)* | `Dragon`, `Mythology & Eastern Beast` | `Hybrid` *(Boss-tier DPS/Buff)* | Cố định: Vảy vàng + sừng ngọc + **Form Rồng V5.2** (`rainbow`). Truyền: *Khí Tức Thánh Long* (+toàn chỉ số). | Cụt nhánh (`parentUses=0`). **Đã có Form Biến Rồng 4 pha V5.2 Option A Final** — Giữ nguyên bản 100%! | **[Hiện tại]:** Cột Mốc Loài Thứ 62! Thánh long vảy vàng rực rỡ và sừng ngọc cổ đại tối thượng. **[Đề xuất]:** Chí tôn Long tộc kiêm Thanh Long Tứ Tượng phương Đông, làm chủ sấm chớp & khí trời. | Rõ tuyệt đối `DRAGON` + `FOUR_SYMBOLS` + `Hybrid` biến rồng; về 8 nguyên tố (Thanh Long truyền thống là Mộc/Lôi) cần chốt tại `DEC-09` → `Medium` ở Element. | `Medium` |
| 63 | `heo_bach_ho` | Heo Bạch Hổ Lôi Thần | `mythic` | `FOUR_SYMBOLS` | `Lightning` | `Mythology & Eastern Beast` | `Damage Dealer` | Cố định: Lông bạch kim **sọc sấm xanh** (`sparkle`). Truyền: *Chuỗi Sét* đánh lan 3 mục tiêu. | Nối lên `Thái Cực Thần Thú` (`BF-060`). **Giống duy nhất hiện tại có từ khóa Sấm Sét rõ 100%!** | **[Hiện tại]:** Thần thú phương Tây lông bạch kim sọc sấm xanh, uy nghi và dễ mến. **[Đề xuất]:** Chiến thần Tứ Tượng tốc độ tia chớp, giữ lôi ấn phương Tây. | Mô tả có rõ "Lôi Thần" + "sọc sấm xanh" → bằng chứng `Lightning` duy nhất rõ tuyệt đối trong 66 loài. | `High` |
| 64 | `heo_nu_than_anh_sang` | Heo Nữ Thần Ánh Sáng | `celestial` | `RADIANT_HEAVEN` | `Light` | `Heavenly & Angel`, `Mythology & Eastern Beast` | `Support` / `Healer` | Cố định: Vương miện nhật quang + cánh ánh sáng (`rainbow`). Truyền: Ban *Bất Tử* tạm thời 1 lượt. | Cụt nhánh (`parentUses=0`). Thủ lĩnh tối cao của Thiên Giới Quang Minh. | **[Hiện tại]:** Cột Mốc Loài Thứ 64! Vương miện nhật quang rạng ngời và cánh ánh sáng thánh khiết. **[Đề xuất]:** Đấng sáng thế ánh sáng ban phước cho toàn lục địa Pigora. | 100% `Light` & `RADIANT_HEAVEN`. | `High` |
| 65 | `heo_chu_tuoc` | Heo Chu Tước Lửa Thiêng | `mythic` | `FOUR_SYMBOLS` | `Fire` | `Mythology & Eastern Beast` | `Damage Dealer` | Cố định: Lông cánh phượng lửa thiêng (`sparkle`). Truyền: *Bão Lửa* giảm hồi máu địch. | **Cụt nhánh (`parentUses=0`)** — Đề xuất kết nối vào công thức Tứ Tượng / Thái Cực (`DEC-09`). | **[Hiện tại]:** Thần thú phương Nam rực cháy lửa thiêng, lông cánh phượng hoàng lộng lẫy. **[Đề xuất]:** Hỏa thần Tứ Tượng canh giữ phương Nam, thiêu rụi mọi tà khí. | Rõ 100% Tứ Tượng phương Nam + Lửa thiêng (`Fire`). | `High` |
| 66 | `heo_thai_cuc_than_thu` | Heo Thái Cực Thần Thú | `celestial` | `FOUR_SYMBOLS` / `DARK_MAGIC` | `Light` + `Dark` *(Song hệ Âm Dương)* | `Mythology & Eastern Beast`, `Magic & Occult` | `Hybrid` *(Đổi thế Âm/Dương)* | Cố định: Vòng Âm Dương Bát Quái (`rainbow`). Truyền: Thế Dương buff/hồi, Thế Âm bạo kích/khống chế. | Cụt nhánh (`parentUses=0`), cột mốc loài thứ 66. Đã duyệt trực tiếp từ Chủ dự án. | **[Hiện tại]:** Cột Mốc Loài Thứ 66! Hợp nhất Âm Dương Bát Quái, uy lực tối thượng Tứ Linh. **[Đề xuất]:** Biểu tượng cân bằng tuyệt đối giữa Quang và Ám trên lục địa Pigora. | Hợp nhất Âm–Dương Bát Quái & Tứ Linh rõ 100%. | `High` |


---

## 5. ĐÁNH GIÁ TOÀN BỘ 60 CÔNG THỨC LAI TẠO (`BF-001` → `BF-060`)

> **Quy ước:** Tất cả 60 công thức dưới đây đều là **`[HIỆN TẠI / SOURCE CODE]`** đang hoạt động trong `server/src/seed.ts` (`72%` không catalyst / `92%` có catalyst `400G`, cộng bonus tới `99%`). Không sửa hoặc xóa công thức hiện tại; chỉ đối chiếu và đề xuất hướng nâng cấp cho Breeding 2.0.

### 5.1. Bảng Đối Chiếu Đầy Đủ 60/60 Công Thức Theo Hệ Thống HeoDex 2.0

| Mã | Cặp Bố Mẹ (`A + B`) | Đời Con (`Rarity`) | Catalyst / Weight | Hợp lý Clan & Element? | Nhánh Di truyền / Bí mật / Boss Đề xuất | Trạng thái / Cảnh báo |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| `BF-001` | `sua` (Neutral) + `xam` (Neutral) | `heo_panda` (`rare`, Nature) | Không / 65 | Màu trắng đen giống gấu trúc; chưa rõ tính Mộc từ bố/mẹ. | Di truyền IV Tank; cạnh tranh với `BF-006`. | **Cạnh tranh cặp (`BF-006`)** |
| `BF-002` | `dau` (Nature) + `vang` (Neutral) | `heo_matcha` (`uncommon`, Nature) | Không / 65 | Tạm hợp (`dau` truyền `Nature` cho `matcha`). | Mở khóa gen lá trà thanh tẩy cho nhánh Ẩm Thực. | Bình thường |
| `BF-003` | `sua` (Neutral) + `cam` (Nature) | `heo_socola` (`uncommon`, Neutral) | Không / 65 | Sữa + Cam → Socola: theo chủ đề ẩm thực nhiều hơn nguyên tố. | Khởi nguồn nhánh Ẩm thực; truyền Passive Bếp. | Bình thường |
| `BF-004` | `hong` (Neutral) + `vang` (Neutral) | `heo_nong_dan` (`rare`, Earth/Neutral) | Không / 65 | Rất hợp dòng Đồng Cỏ (`MEADOW_CRITTER`). | Truyền Passive *Tăng DEF & Nông sản*. | Bình thường |
| `BF-005` | `hong` (Neutral) + `dau` (Nature) | `heo_tieu_thu` (`rare`, Neutral) | Không / 65 | Tông hồng quý tộc từ `hong + dau`. | So với `BF-008`, đời con từ `dau` mang gen lặn `Nature` (+% Heal). | **2 CT ra `tieu_thu` (`BF-008`)** |
| `BF-006` | `xam` (Neutral) + `sua` (Neutral) | `heo_bang_gia` (`rare`, Ice) | Không / 50 | **Phi logic nguyên tố:** 2 heo thường tạo ra hệ Băng (`Ice`). | **Đề xuất:** Chỉ ra `bang_gia` khi lai trong thời tiết **Tuyết (`snow`)** hoặc giữ xác suất thấp. | **Cạnh tranh (`BF-001`) + 2 CT (`BF-007`)** |
| `BF-007` | `xam` (Neutral) + `dau` (Nature) | `heo_bang_gia` (`rare`, Ice) | Không / 60 | **Phi logic nguyên tố:** Xám + Dâu → Băng. | Đề xuất cho nhận Gen lặn `Nature` nếu sinh từ `BF-007` hoặc gắn điều kiện đêm lạnh. | **2 CT ra `bang_gia` (`BF-006`)** |
| `BF-008` | `hong` (Neutral) + `sua` (Neutral) | `heo_tieu_thu` (`rare`, Neutral) | Không / 55 | Hợp dòng thuần trang trại. | Nhận Passive *Nguồn Sữa* từ `heo_sua`. | **2 CT ra `tieu_thu` (`BF-005`)** |
| `BF-009` | `tieu_thu` (Neutral) + `panda` (Nature) | `heo_thien_than` (`epic`, Light) | Không / 60 | Thiếu yếu tố Thiên Giới từ `panda`. | Cho truyền Gen Tank/HP cao hơn từ `heo_panda` (`IV` nhỉnh hơn `BF-010`). | **2 CT ra `thien_than` (`BF-010`)** |
| `BF-010` | `tieu_thu` (Neutral) + `matcha` (Nature) | `heo_thien_than` (`epic`, Light) | Không / 60 | Mềm mại, thanh tao (`tieu_thu + matcha`). | Cho truyền Passive *Thanh Tẩy* từ `heo_matcha`. | **2 CT ra `thien_than` (`BF-009`)** |
| `BF-011` | `socola` (Neutral) + `bang_gia` (Ice) | `heo_ac_quy` (`epic`, Dark/Fire) | Không / 60 | **Mâu thuẫn nguyên tố:** Socola + Băng lại ra Ác quỷ Lửa/Bóng tối. | Trong tương lai nên gắn xúc tác Boss Đêm để biến dị sang phe Hắc Ám hợp lý hơn. | Mâu thuẫn nguyên tố |
| `BF-012` | `bang_gia` (Ice) + `panda` (Nature) | `heo_phi_hanh_gia` (`epic`, Cosmos) | Không / 60 | **Thiếu liên kết:** Băng + Gấu trúc → Phi hành gia Vũ trụ. | Mở nhánh Cosmic; cho truyền gen `Ice` hoặc `Nature` làm Gen lặn. | Thiếu liên kết logic |
| `BF-013` | `nong_dan` (Earth) + `tieu_thu` (Neutral) | `heo_hoang_tu` (`epic`, Light/Earth) | Không / 60 | Hợp Clan (`ROYAL_WARRIOR` nâng cấp từ dân dã + tiểu thư). | Mở nhánh Hoàng gia Chiến binh; truyền Buff ATK/DEF. | Hợp lý |
| `BF-014` | `cam` (Nature) + `matcha` (Nature) | `heo_trung_thu` (`epic`, Fire/Light) | Không / 55 | Quýt cam + Trà xanh hợp không khí Trung thu truyền thống. | Truyền Gen `Nature` hồi phục nhẹ cho `trung_thu`. | **2 CT ra `trung_thu` (`BF-015`)** |
| `BF-015` | `nong_dan` (Earth) + `socola` (Neutral) | `heo_trung_thu` (`epic`, Fire/Light) | Không / 60 | Chưa rõ logic Nông dân + Socola → Đèn lồng. | Truyền Passive *Tăng Vàng/Thể lực*; cạnh tranh với `BF-025`. | **Cạnh tranh (`BF-025`) + 2 CT (`BF-014`)** |
| `BF-016` | `ac_quy` (Dark/Fire) + `trung_thu` (Fire) | `heo_rong_lua` (`legendary`, Fire) | Không / 55 | **Rất hợp:** Hỏa khí từ cả 2 bố/mẹ hội tụ tạo Rồng Lửa. | Truyền Gen lặn `Dark` giúp Rồng Lửa có thêm sát thương bạo kích. | Hợp lý |
| `BF-017` | `hoang_tu` (Light) + `trung_thu` (Fire) | `heo_than_tai` (`legendary`, Earth/Light) | Không / 55 | **Hợp:** Hoàng gia + Lễ hội → Thần Tài. | Mở dòng *Tài Lộc (+Gold/Drop)*. | Hợp lý |
| `BF-018` | `thien_than` (Light) + `phi_hanh_gia` (Cosmic) | `heo_cau_vong` (`legendary`, Light) | Không / 55 | Bay lên trời gặp ánh sáng → Cầu Vồng. | Nhận thêm +SPD từ `phi_hanh_gia`. | **2 CT ra `cau_vong` (`BF-019`)** |
| `BF-019` | `thien_than` (Light) + `ac_quy` (Dark) | `heo_cau_vong` (`legendary`, Light) | **Có** / 65 | Quang + Ám + Thuốc Đột Biến tạo Cầu Vồng *(PROP-006 gợi ý Song Sinh)*. | Vì tốn `Thuốc Đột Biến 400G`, **đề xuất:** con sinh từ `BF-019` **được sàn IV `S` & Gen Song hệ Quang–Ám**. | **2 CT (`BF-018`), Cần Catalyst** |
| `BF-020` | `vang` (Neutral) + `sua` (Neutral) | `heo_shiba` (`rare`, Neutral) | Không / 60 | Vàng + Trắng đốm → Shiba vàng trắng (hợp ngoại hình). | Mở nhánh Thú cưng & Trinh sát. | Hợp ngoại hình |
| `BF-021` | `socola` (Neutral) + `matcha` (Nature) | `heo_tra_sua` (`epic`, Food/Water) | Không / 60 | **Rất hợp:** Đồ uống socola + matcha → Trà sữa. | Nối sang tiến hóa `Nữ Hoàng Trân Châu Vàng`. | Rất hợp Clan |
| `BF-022` | `tieu_thu` (Neutral) + `dau` (Nature) | `heo_mochi_dau` (`epic`, Food/Nature) | Không / 60 | **Hợp:** Dâu tây + Phong cách ngọt ngào → Mochi Dâu. | Giữ nguyên Gen `Nature` hồi máu từ `heo_dau`. | Rất hợp Clan |
| `BF-023` | `hoang_tu` (Light) + `shiba` (Neutral) | `heo_meo_may_man` (`legendary`, Neutral) | **Có** / 55 | **Cạnh tranh trực tiếp với `BF-030`!** Cùng cặp bố mẹ, cùng cần Catalyst. | Tách điều kiện/xúc tác Boss: nếu dùng **Đồng Xu Lễ Hội** hoặc ban ngày → `meo_may_man`. | **Cạnh tranh cặp (`BF-030`), Cần Catalyst** |
| `BF-024` | `matcha` (Nature) + `vang` (Neutral) | `heo_banh_macaron` (`rare`, Neutral) | Không / 60 | **Cạnh tranh với `BF-033`!** | Đề xuất nếu lai bằng Bếp/Đầu bếp ưu tiên `macaron`; nếu lai ban ngày nắng (`day`) ưu tiên `hoa_huong_duong`. | **Cạnh tranh cặp (`BF-033`)** |
| `BF-025` | `socola` (Neutral) + `nong_dan` (Earth) | `heo_ca_phe_sua` (`epic`, Food/Ice) | Không / 60 | Hợp hương vị cà phê Việt Nam gắn với nông dân trồng cà phê. | Truyền thêm +DEF từ Bác Nông Dân. | **Cạnh tranh (`BF-015`) + 2 CT (`BF-026`)** |
| `BF-026` | `socola` (Neutral) + `tra_sua` (Food) | `heo_ca_phe_sua` (`epic`, Food/Ice) | Không / 60 | **Rất hợp:** Socola + Trà sữa → Cà phê sữa đá. | Nên cho +Haste/Mana cao hơn so với `BF-025`. | **2 CT ra `ca_phe_sua` (`BF-025`)** |
| `BF-027` | `hoang_tu` (Royal) + `mochi_dau` (Food) | `heo_hoang_de_banh_quy` (`legendary`, Food/Earth) | Không / 55 | **Hợp:** Hoàng gia + Bánh ngọt → Hoàng Đế Bánh Quy. | So với `BF-028`, dễ ra hơn (`không catalyst`). | **2 CT (`BF-028`)** |
| `BF-028` | `ca_phe_sua` (Food) + `banh_macaron` (Food) | `heo_hoang_de_banh_quy` (`legendary`, Food/Earth) | **Có** / 65 | **Rất hợp:** Combo đồ uống + bánh ngọt + Catalyst → Thủ lĩnh Bánh Quy. | **Đề xuất:** Vì tốn `Thuốc Đột Biến`, `BF-028` cho sàn IV cao hơn (`A/S`) so với `BF-027`. | **2 CT (`BF-027`), Cần Catalyst** |
| `BF-029` | `thien_than` (Light) + `banh_macaron` (Food) | `heo_thien_nga_trang` (`epic`, Water/Light) | Không / 60 | Thiên thần (cánh trắng) + Thanh lịch → Thiên Nga. | Truyền được gen `Light` giải trừ từ `thien_than`. | Bình thường *(Cụt nhánh)* |
| `BF-030` | `hoang_tu` (Royal) + `shiba` (Pet) | `heo_su_tu_nho` (`legendary`, Fire/Earth) | **Có** / 60 | Vương giả + Họ thú → Vua thảo nguyên Sư Tử Nhí. | Cầu nối trực tiếp lên `heo_bach_ho` (`BF-057`). | **Cạnh tranh (`BF-023`), Cần Catalyst** |
| `BF-031` | `bang_gia` (Ice) + `sua` (Neutral) | `heo_chim_canh_cut` (`epic`, Ice) | Không / 60 | **Hợp:** Băng + Đen trắng → Chim cánh cụt. | Truyền `Ice` hoàn chỉnh; hợp nối nhánh Băng/Biển. | Hợp lý *(Cụt nhánh)* |
| `BF-032` | `cau_vong` (Light) + `bang_gia` (Ice) | `heo_ky_lan_bien` (`mythic`, Water) | **Có** / 60 | **Rất hợp:** Kỳ lân + Băng → Kỳ Lân Biển Cả (Mythic). | Mở dòng Thủy đỉnh cao (`tien_ca_ngoc`, `bang_long`). | Hợp lý, **Cần Catalyst** |
| `BF-033` | `vang` (Neutral) + `matcha` (Nature) | `heo_hoa_huong_duong` (`epic`, Nature) | Không / 60 | **Hợp:** Sắc vàng + Thực vật xanh → Hoa hướng dương. | Rất hợp lai ban ngày (`day`); truyền quang năng. | **Cạnh tranh (`BF-024`)** |
| `BF-034` | `rong_lua` (Dragon/Fire) + `than_tai` (Gold) | `heo_hoang_dao_rong` (`mythic`, Dragon/Light) | **Có** / 60 | **Tuyệt vời:** Rồng + Vàng ròng → Hoàng Đạo Kim Long. | Tiến hóa tiếp lên **Thanh Long V5.2 (`BF-056`)**. | Rất hợp, **Cần Catalyst** |
| `BF-035` | `nong_dan` (Meadow) + `hoang_tu` (Royal) | `heo_tuong_quan` (`epic`, Royal/Earth) | Không / 60 | **Hợp:** Nông dân tuần tra + Hoàng tử → Tướng quân bảo vệ. | Khởi nguồn nhánh Chiến binh (`BF-037`). | Hợp lý |
| `BF-036` | `phi_hanh_gia` (Cosmos) + `cau_vong` (Light) | `heo_vu_tru_tinh_van` (`celestial`, Cosmos) | **Có** / 60 | **Hợp:** Du hành vũ trụ + Ánh sáng bảy sắc → Tinh Vân. | Mở khóa toàn bộ tầng Vũ Trụ Celestial. | Hợp lý, **Cần Catalyst** |
| `BF-037` | `tuong_quan` (Royal) + `hoang_tu` (Royal) | `heo_hiep_si` (`epic`, Royal) | Không / 65 | **Rất hợp:** Tiến bậc từ Tướng Quân → Hiệp Sĩ Hoàng Kim. | Nối lên Kỵ Sĩ Băng (`BF-041`) & Chiến Thần (`BF-054`). | Rất hợp lý |
| `BF-038` | `bang_gia` (Ice) + `trung_thu` (Festival) | `heo_noel_tuyet` (`legendary`, Ice) | **Có** / 60 | **Tuyệt vời:** Băng tuyết + Lễ hội → Ông Già Noel Tuyết. | Giữ vai trò Tướng / Boss Lễ Hội Mùa Đông. | Rất hợp, **Cần Catalyst** *(Cụt)* |
| `BF-039` | `ac_quy` (`epic`) + `vu_tru_tinh_van` (`celestial`) | `heo_phu_thuy` (`epic`, Dark) | Không / 65 | **BẤT HỢP LÝ ĐỘ HIẾM:** Lấy `Celestial` lai ra `Epic`! | Đề xuất giữ công thức cũ để không phá game, nhưng **bổ sung thêm công thức phụ Epic×Epic** hoặc dùng đá Boss để khỏi phí lượt Celestial. | **CẢNH BÁO GIẢM ĐỘ HIẾM (`DEC-08`)** |
| `BF-040` | `rong_lua` (Fire) + `thien_than` (Light/Wings) | `heo_phuong_hoang` (`mythic`, Fire) | **Có** / 60 | **Rất hợp:** Lửa + Đôi cánh thánh → Phượng Hoàng Tái Sinh. | Truyền Passive *Hồi sinh / Cánh lửa*; nối lên Thái Dương & Chu Tước. | Rất hợp, **Cần Catalyst** |
| `BF-041` | `bang_gia` (Ice) + `hiep_si` (Royal) | `heo_ky_si_bang` (`epic`, Ice) | Không / 65 | **Rất hợp:** Băng + Hiệp sĩ → Kỵ Sĩ Băng Giá. | Tiến hóa tiếp thành `Băng Long` & `Huyền Vũ`. | Rất hợp lý |
| `BF-042` | `hoa_huong_duong` (Nature) + `matcha` (Nature) | `heo_than_rung` (`mythic`, Nature) | **Có** / 60 | **Hoàn hảo:** 2 dòng thực vật hội tụ tạo Thần Rừng. | Boss/Thủ hộ Zone 3 Rừng Cổ. | Hoàn hảo, **Cần Catalyst** *(Cụt)* |
| `BF-043` | `rong_lua` (`legendary`) + `matcha` (`uncommon`) | `heo_rong_ngoc` (`epic`, Dragon/Nature) | Không / 65 | Về nguyên tố hợp (`Fire + Nature → Dragon Ngọc`), **nhưng tụt độ hiếm từ Legendary xuống Epic**. | Cho nhận Gen tấn công cao từ `rong_lua` (`BF-043`). | **CẢNH BÁO GIẢM ĐỘ HIẾM (`DEC-08`)** |
| `BF-044` | `thien_than` (Light) + `than_tai` (Gold) | `heo_thien_su` (`celestial`, Light) | **Có** / 60 | **Hợp:** Thiên thần + Hoàng kim → Thiên Sứ Ánh Sáng. | Mở đỉnh cao Thiên Giới. | Hợp lý, **Cần Catalyst** |
| `BF-045` | `vang` (Neutral) + `trung_thu` (Fire) | `heo_ho_phach` (`epic`, Earth) | Không / 65 | Tạm hợp theo ánh vàng hổ phách + lửa cổ đại. | **Mầm mở nhánh Khủng Long / Tiền sử** nếu lai với Đá Cổ Sinh. | Tạm hợp |
| `BF-046` | `phi_hanh_gia` (Cosmos) + `vu_tru_tinh_van` (Cosmos) | `heo_ngan_ha` (`celestial`, Cosmos) | **Có** / 60 | **Hoàn hảo:** Cùng gia tộc Vũ trụ thăng cấp lên Ngân Hà. | Nối tiếp lên `Chí Tôn Khởi Nguyên` (`BF-048`). | Hoàn hảo, **Cần Catalyst** |
| `BF-047` | `hoa_huong_duong` (Nature/Sun) + `phuong_hoang` (Fire) | `heo_thai_duong` (`mythic`, Fire/Light) | Không / 55 | **Hoàn hảo:** Hướng dương + Lửa bất tử → Thái Dương. | Truyền cộng hưởng Hỏa–Quang mạnh nhất. | Hoàn hảo |
| `BF-048` | `ngan_ha` (Cosmos) + `thien_su` (Light) | `heo_chi_ton_vu_tru` (`celestial`, Cosmos/Light) | **Có** / 50 | **Rất hợp:** Đỉnh cao Vũ trụ × Thiên giới. | Cụt nhánh Endgame; ứng viên Raid Boss Vũ Trụ. | Rất hợp, **Cần Catalyst** |
| `BF-049` | `rong_ngoc` (Nature) + `tieu_thu` (Royal) | `heo_ngoc_bich` (`epic`, Royal/Water-Earth) | Không / 60 | **Hợp:** Ngọc Lục Bảo + Quý tộc → Ngọc Bích Hoàng Gia. | Mở đường sang Tiên Cá Ngọc Trai (`BF-053`). | Hợp lý |
| `BF-050` | `ky_si_bang` (Ice) + `ky_lan_bien` (Water) | `heo_huyen_thoai_rong_bang` (`celestial`, Dragon/Ice) | **Có** / 50 | **Rất hợp:** Băng + Thần thú biển → Băng Long Chí Tôn. | Boss Đỉnh Băng / Thủ lĩnh phe Băng. | Rất hợp, **Cần Catalyst** |
| `BF-051` | `phu_thuy` (Dark/Magic) + `shiba` (Pet/Fox-like) | `heo_ho_ly_tinh` (`mythic`, Four Symbols/Fire) | Không / 55 | **Rất hợp:** Ma thuật + Thú họ Khuyển/Cáo → Hồ Ly Chín Đuôi. | Tiềm năng **Công thức Bí mật**: lai thêm vào đêm trăng ra biến thể Cửu Vĩ Thiên Hồ. | Rất hợp lý *(Cụt nhánh)* |
| `BF-052` | `cau_vong` (Light) + `ngan_ha` (Cosmos) | `heo_thien_ha_ky_lan` (`celestial`, Radiant/Cosmos) | **Có** / 50 | **Hoàn hảo:** Kỳ Lân + Ngân Hà → Thiên Hà Kỳ Lân. | Đỉnh cao tốc độ ánh sáng. | Hoàn hảo, **Cần Catalyst** |
| `BF-053` | `ky_lan_bien` (Water) + `ngoc_bich` (Royal/Water) | `heo_tien_ca_ngoc` (`mythic`, Water) | Không / 55 | **Hoàn hảo:** Đại dương + Ngọc bích → Tiên Cá Ngọc Trai. | Thủ hộ Dungeon Biển Sâu Zone 4. | Hoàn hảo *(Cụt nhánh)* |
| `BF-054` | `hiep_si` (Royal) + `vu_tru_tinh_van` (Cosmos) | `heo_chien_than_khong_gian` (`celestial`, Cosmos) | **Có** / 50 | **Rất hợp:** Hiệp sĩ + Vũ trụ → Chiến Thần Không Gian. | Mở cầu nối sang chủ đề **Robot / Mecha**. | Rất hợp, **Cần Catalyst** |
| `BF-055` | `ky_si_bang` (Ice) + `ho_phach` (Earth) | `heo_huyen_vu` (`mythic`, Four Symbols/Water-Earth) | Không / 55 | **Rất hợp:** Băng tinh + Khoáng thạch cổ → Huyền Vũ Băng Thạch. | Mảnh ghép Tanker của Tứ Tượng (`BF-060`). | Rất hợp lý |
| `BF-056` | `hoang_dao_rong` (Dragon) + `thien_su` (Radiant) | `heo_hoang_kim_thanh_long` (`celestial`, Dragon/Four Symbols) | **Có** / 50 | **Tuyệt vời:** Kim Long + Thiên Sứ → Hoàng Kim Thánh Long (**V5.2**). | Giữ nguyên bản 100%; có sẵn 4-pha biến rồng. | Hoàn hảo, **Cần Catalyst** |
| `BF-057` | `su_tu_nho` (Meadow/Fire) + `bang_gia` (Ice) | `heo_bach_ho` (`mythic`, Four Symbols/Lightning) | Không / 55 | **Thiếu yếu tố Lôi:** Sư tử + Băng lại ra Bạch Hổ Lôi Thần. | Khi mở rộng hệ Lôi/Boss Sét, cần gắn xúc tác Lõi Sét để hợp lý hóa nguyên tố `Lightning`. | Thiếu logic nguyên tố |
| `BF-058` | `thien_su` (Light) + `thai_duong` (Fire/Light) | `heo_nu_than_anh_sang` (`celestial`, Radiant/Light) | **Có** / 50 | **Hoàn hảo:** Thiên sứ + Thái dương → Nữ Thần Ánh Sáng. | Đỉnh cao Light/Support. | Hoàn hảo, **Cần Catalyst** |
| `BF-059` | `phuong_hoang` (Fire) + `thai_duong` (Fire) | `heo_chu_tuoc` (`mythic`, Four Symbols/Fire) | Không / 55 | **Rất hợp:** Hỏa điểu + Thái dương → Chu Tước Lửa Thiêng. | **Thiếu hụt lớn:** Chu Tước bị bỏ cụt nhánh, **chưa nối vào `BF-060` Thái Cực**! | Hợp nhưng **Bị cụt nhánh (`DEC-09`)** |
| `BF-060` | `huyen_vu` (Water/Earth) + `bach_ho` (Lightning) | `heo_thai_cuc_than_thu` (`celestial`, Four Symbols/Dark+Light) | **Có** / 50 | Tứ Tượng hội tụ tạo Thái Cực, nhưng **thiếu Chu Tước & Thanh Long** và thiếu yếu tố Âm (Dark). | **Đề xuất (`DEC-09`):** Mở thêm điều kiện bí mật dùng vật phẩm Chu Tước/Thanh Long để thức tỉnh tối đa. | Hợp một phần, **Cần Catalyst** |

### 5.2. Tổng hợp 5 Vấn đề Trọng tâm trong 60 Công thức
1. **7 trường hợp nhiều công thức cùng 1 kết quả:** `heo_tieu_thu` (`BF-005/008`), `heo_bang_gia` (`BF-006/007`), `heo_thien_than` (`BF-009/010`), `heo_trung_thu` (`BF-014/015`), `heo_cau_vong` (`BF-018/019`), `heo_ca_phe_sua` (`BF-025/026`), `heo_hoang_de_banh_quy` (`BF-027/028`). *Giải pháp đề xuất:* Phân hóa chất lượng đời con bằng Hệ Di Truyền (công thức khó/tốn `Thuốc Đột Biến` đảm bảo sàn IV `A/S` và truyền gen nguyên tố/passive quý từ bố/mẹ).
2. **4 cặp bố mẹ có kết quả cạnh tranh:** `sua+xam` (`panda 65` vs `bang_gia 50`), `nong_dan+socola` (`trung_thu 60` vs `ca_phe_sua 60`), `hoang_tu+shiba` (`meo_may_man 55` vs `su_tu_nho 60`), `matcha+vang` (`banh_macaron 60` vs `hoa_huong_duong 60`). *Giải pháp:* Giữ cả 2 công thức nhưng phân tách bằng điều kiện môi trường (Thời tiết / Thời gian) hoặc hiển thị rõ tỷ lệ % trong HeoDex 2.0 (`DEC-06`).
3. **2 công thức làm giảm độ hiếm đời con:** `BF-039` (`Celestial + Epic → Epic`) và `BF-043` (`Legendary + Uncommon → Epic`). Cần quyết định có thêm công thức song song cùng bậc để tránh lãng phí cooldown Celestial (`DEC-08`).
4. **7 giống bị cô lập 100% & 23 giống cụt nhánh:** Chi tiết tại Mục 8 & `DEC-05`, `DEC-09`.

---

## 6. HỆ THỐNG ĐẶC ĐIỂM DI TRUYỀN ĐỀ XUẤT (`GENETIC TRAITS`)

Để giải quyết triệt để tình trạng "mọi con heo cùng loài đều giống hệt nhau" và giúp người chơi **yêu quý từng cá thể heo riêng biệt**, kiến trúc Di truyền được tách làm **3 tầng minh bạch**:

| Tầng Dữ Liệu | Thuộc tính chi tiết | Cố định / Biến đổi? | Có truyền cho Đời con không? | Tác dụng trong Gameplay |
| :--- | :--- | :--- | :---: | :--- |
| **1. Đặc điểm CỐ ĐỊNH của Giống** *(Species Identity)* | - `speciesId`, Model 3D (`GLB/SVG`), `Rarity`<br>- `Primary Clan`, `Primary Element`<br>- 2 Kỹ năng bản mệnh của loài | **Cố định** 100% ở mọi cá thể cùng loài | Truyền theo luật Công thức (`BF-001..060`) hoặc Fallback | Giữ nguyên hình dáng 3D đã được Chủ dự án phê duyệt. |
| **2. Đặc điểm RIÊNG từng Cá thể** *(Individual Personality & Stats)* | - **Gen Tiềm Năng (IV Grade: `C / B / A / S / SS`)**: Hệ số `0.88x` → `1.22x` chỉ số chiến đấu.<br>- **Tính cách (`Personality`)**: 6 tính cách (Dũng cảm, Lanh lợi, Kiên trì, Hào phóng, Tinh quái, Dịu dàng) cộng nhẹ chỉ số + lời thoại riêng khi chạm vào trong chuồng!<br>- **Gen Đột Biến Ánh Sắc (`Shiny / Variant Aura`)**: `2%` cơ hội phát sáng/viền phụ đặc biệt. | **Biến đổi riêng** từng bé heo sinh ra | `IV` lấy trung bình bố/mẹ + biên độ ngẫu nhiên; `Shiny` di truyền +5% tỷ lệ nếu bố/mẹ có sẵn | Tạo cảm giác "bé heo này là duy nhất của mình", ngay cả một bé *Heo Hồng IV-SS Tính Cách Dũng Cảm* cũng rất đáng giữ. |
| **3. Đặc điểm TRUYỀN CHO ĐỜI CON** *(Hereditary / Recessive Genes)* | - **Gen Nguyên tố Lặn (`Recessive Element`)**: 1 slot nguyên tố kế thừa từ Bố hoặc Mẹ nếu bố mẹ khác hệ (`+15%` sát thương phụ hoặc mở khóa đòn đánh nguyên tố thứ 2).<br>- **Passive Trait kế thừa (1–2 slot)**: Truyền từ Bố/Mẹ (VD: *Hồi 5% HP sau diệt địch*, *+10% Tốc chạy*, *+12% Vàng Boss*).<br>- **Gen Ẩn (`Hidden Bloodline Tag`)**: Lưu dấu vết Huyết thống (VD: *Mang dòng máu Long Tộc / Tứ Tượng*) dù đang ở hình hài Common/Rare — **là chìa khóa mở Công Thức Bí Mật ở thế hệ F2/F3!** | Có thể di truyền & cộng dồn qua nhiều đời | **Có** (tỷ lệ truyền tăng nếu dùng `Thuốc Đột Biến` hoặc `Xúc tác Boss`) | Biến lai tạo thành trò chơi chiến thuật thực sự: người chơi nuôi dòng *Heo Nông Dân mang Gen Lặn Lửa + Passive Hút Máu* để truyền sang thế hệ sau. |

---

## 7. HỆ THỐNG VAI TRÒ CHIẾN ĐẤU (`COMBAT ROLE`) & CÂN BẰNG PHI PAY-TO-WIN

### 7.1. Phân bổ 6 Vai trò trên 66 Giống Hiện tại
- **`Support` (17 giống):** Nhóm Ẩm Thực & Tiệc trà (`sua`, `vang`, `cam`, `matcha`, `socola`, `tra_sua`, `nu_hoang_tra_sua`, `banh_macaron`, `ca_phe_sua`), Tài Lộc (`than_tai`, `meo_may_man`), Lễ hội/Hoàng gia (`hoang_tu`, `trung_thu`, `hoa_huong_duong`, `noel_tuyet`, `ngoc_bich`, `nu_than_anh_sang`).
- **`Damage Dealer` (18 giống):** Nhóm Long/Hỏa/Lôi/Vũ trụ (`rong_lua`, `rong_vang_hoang_hon`, `hoang_dao_rong`, `bach_ho`, `chu_tuoc`, `phuong_hoang`, `thai_duong`, `ac_quy`, `ngan_ha`, `phi_hanh_gia`, `phi_hanh_gia_meo`, `chien_than_khong_gian`, `thien_ha_ky_lan`, `ky_si_bang`, `ky_lan_bien`, `chim_canh_cut`, `shiba`, `su_tu_nho`).
- **`Healer` (9 giống):** `dau`, `tieu_thu`, `thien_than`, `mochi_dau`, `tien_hoa_anh_dao`, `tho_ngoc`, `thien_nga_trang`, `thien_su`, `tien_ca_ngoc`.
- **`Tank` (8 giống):** `huyen_vu`, `hiep_si`, `ho_phach`, `panda`, `nong_dan`, `tuong_quan`, `xam`, `may_keo_bong`.
- **`Control` (7 giống):** `bang_gia`, `than_rung`, `phu_thuy`, `ho_ly_tinh`, `vu_tru_tinh_van`, `lan_su_rong`, `huyen_thoai_rong_bang`.
- **`Hybrid` (7 giống):** `heo_hoang_kim_thanh_long` (Heo ↔ Rồng), `heo_thai_cuc_than_thu` (Âm ↔ Dương), `heo_cau_vong`, `heo_chi_ton_vu_tru`, `heo_rong_ngoc`, `heo_hoang_de_banh_quy`, `heo_hong` (Tân thủ đa dụng).

### 7.2. 4 Nguyên Tắc Giữ Giá Trị Cho `Common / Uncommon / Rare` (Không Để Độ Hiếm Quyết Định Tuyệt Đối)
1. **Hệ thống Điểm Đội Hình (`Team Cost Cap`):** Một tổ đội 4 heo vào Dungeon có trần chi phí (ví dụ tối đa `16 Cost`): `Celestial` tốn `6 Cost`, `Mythic` `5 Cost`, `Epic` `3 Cost`, `Common/Uncommon` chỉ `1–2 Cost`! Người chơi **không thể nhét 4 con Celestial** đi mọi ải đầu/trung, buộc phải phối hợp với `Common/Rare` chi phí thấp mà hiệu quả cao.
2. **Hệ số Chênh lệch Rarity bị Nén Hợp Lý:** Chỉ số gốc giữa `Common` và `Celestial` chỉ chênh nhau khoảng `1.35x–1.55x` (không chênh `10x`). Phần lớn sức mạnh nằm ở **IV Grade (`S/SS`) + Cấp Thức Tỉnh + Khắc Hệ Nguyên Tố (`+25%`) + Clan Synergy (2/4 con)** + **Thức ăn Buff**.
3. **Kỹ năng Độc nhất của Heo Thường:** Ví dụ `heo_nong_dan` (`rare`) có chiêu *Báo Động Chuồng* giúp toàn đội miễn choáng; `heo_matcha` (`uncommon`) có chiêu giải độc cực nhanh; `heo_hong` (`common`) làm **Phôi Sạch** có tốc độ đánh rất nhanh và dễ nâng lên Max Sao (`5★`) gấp 10 lần Celestial!
4. **Hợp đồng Cá thể & Tình cảm (Bond Level):** Cho ăn, tắm, nựng mỗi ngày tại chuồng 3D tăng **Điểm Gắn Kết (`Bond Lv.1 → Lv.10`)** giúp chính chú heo yêu thích đó nhận tới `+20%` chỉ số chiến đấu — biến hành động chăm chuồng hằng ngày gắn trực tiếp vào sức mạnh chiến đấu!

---

## 8. TIỀM NĂNG TIẾN HÓA (`EVOLUTION POTENTIAL`)

*(Lưu ý: Chỉ đánh giá tiềm năng hệ thống; TUYỆT ĐỐI KHÔNG tự tạo hoặc thay thế model 3D mới trong nhiệm vụ này)*:

1. **Nhánh Tiến hóa Bậc loài (`Species Promotion`):**
   - `heo_hong` → thức tỉnh thành phôi Nguyên tố sơ cấp (`Fire/Water/Nature/Earth`).
   - `heo_tra_sua` (`epic`) → `heo_nu_hoang_tra_sua` (`legendary`).
   - `heo_tuong_quan` (`epic`) → `heo_hiep_si` (`epic` cao) → `heo_chien_than_khong_gian` (`celestial`).
   - `heo_rong_lua` (`legendary`) → `heo_hoang_dao_rong` (`mythic`) → `heo_hoang_kim_thanh_long` (`celestial`).
   - `heo_thien_than` (`epic`) → `heo_cau_vong` (`legendary`) / `heo_thien_su` (`celestial`).
   - `heo_phi_hanh_gia` (`epic`) → `heo_vu_tru_tinh_van` (`celestial`) / `heo_ngan_ha` (`celestial`).
2. **Hình thái Đặc biệt (`Form Shift` — Đã chứng minh qua V5.2):**
   - Hiện tại đã có **`heo_hoang_kim_thanh_long` (Dragon Form V5.2)**.
   - Giống có tiềm năng lớn nhất cho cơ chế tương tự ở tương lai xa (khi được duyệt riêng từng con): `heo_thai_cuc_than_thu` (Đổi thế Âm ↔ Dương), `heo_chu_tuoc` (Hóa Phượng Hoàng Lửa), `heo_ho_ly_tinh` (Thức tỉnh 9 đuôi phát sáng rực trong Combat).
3. **Biến đổi nhờ Vật phẩm Boss (`Boss Catalyst`):**
   - `heo_ho_phach` + *Hóa Thạch Boss Cổ Đại* → mở nhánh **Khủng Long (`Dinosaur`)**.
   - `heo_shiba` / `heo_matcha` + *Ấn Nhẫn Giả Boss* → mở nhánh **Ninja**.
   - `heo_chien_than_khong_gian` / `heo_phi_hanh_gia` + *Lõi Cơ Khí Boss* → mở nhánh **Robot / Mecha**.
   - `heo_ky_lan_bien` / `heo_tien_ca_ngoc` + *Bản Đồ Kho Báu Boss Biển* → mở nhánh **Hải Tặc (`Pirate`)**.
4. **Lai tạo Bí mật (`Secret Hybrid`):** Xem sơ đồ cầu nối ở Phần 9.


---

## 9. Sơ đồ quan hệ toàn bộ hệ sinh vật

Các sơ đồ dưới đây trực quan hóa kiến trúc liên kết thực tế giữa **11 Gia tộc (`Clans`)**, **8 Nguyên tố (`Elements`) + `Neutral`**, mạng lưới **60 công thức lai (`BF-001`–`BF-060`) + 7 loài cô lập + hướng Tiến hóa/Boss**, và **Kiến trúc 5 Hệ thống Tương lai** của HeoDex 2.0.

### 9.1. Bản đồ 11 Gia tộc & Trục chuyển hóa Thần thoại – Đời thường

```mermaid
flowchart TD
  MC["MEADOW_CRITTER (Thảo nguyên & Thú cưng - 7 loài)"]
  FS["FOOD_SWEETS (Ẩm thực & Tiệm bánh - 9 loài)"]
  NS["NATURE_SEA (Thiên nhiên & Biển cả - 10 loài)"]
  IS["ICE_SNOW (Băng tuyết - 4 loài)"]
  FF["FORTUNE_FESTIVAL (Tài lộc & Lễ hội - 5 loài)"]
  RW["ROYAL_WARRIOR (Hoàng gia & Chiến binh - 5 loài)"]
  CO["COSMIC_ORDER (Vũ trụ Tinh vân - 6 loài)"]
  RH["RADIANT_HEAVEN (Thiên giới Quang minh - 7 loài)"]
  DM["DARK_MAGIC (Hắc ám & Ma thuật - 2 loài)"]
  FSYM["FOUR_SYMBOLS (Tứ Tượng Thần Thú - 5 loài)"]
  DC["DRAGON_CLAN (Long Tộc - 6 loài)"]

  MC -->|"Sữa, Trà & Bánh"| FS
  MC -->|"Rừng xanh & Thảo mộc"| NS
  MC -->|"Lễ hội Dân gian & Tài lộc"| FF
  MC -->|"Vương miện & Rèn luyện"| RW
  NS -->|"Hàn khí & Cực địa"| IS
  FS -->|"Trà cung trăng & Năng lượng"| CO
  FF -->|"Linh khí Phương Đông & Đèn trời"| FSYM
  RW -->|"Thánh hóa & Thiên sứ"| RH
  RW -->|"Sa ngã & Phù thủy thuật"| DM
  RH -->|"Nghịch lý Sáng - Tối"| DM
  CO -->|"Tinh hoa Vũ trụ & Rồng Sao"| DC
  FSYM -->|"Đỉnh cao Thanh Long & Tứ Linh"| DC
```

### 9.2. Vòng tuần hoàn 8 Nguyên tố & Trạng thái `Neutral`

```mermaid
flowchart LR
  FIRE["Fire (Hỏa - 9 loài)"] -->|"Khắc (1.25x)"| NATURE["Nature (Mộc - 9 loài)"]
  NATURE -->|"Khắc (1.25x)"| EARTH["Earth (Thổ - 5 loài)"]
  EARTH -->|"Khắc (1.25x)"| LIGHTNING["Lightning (Lôi - 5 loài)"]
  LIGHTNING -->|"Khắc (1.25x)"| WATER["Water (Thủy - 7 loài)"]
  WATER -->|"Khắc (1.25x)"| FIRE

  FIRE -->|"Làm tan chảy (1.25x)"| ICE["Ice (Băng - 6 loài)"]
  ICE -->|"Đóng băng bề mặt (1.25x)"| WATER
  ICE -->|"Làm chậm dẫn truyền (1.25x)"| NATURE

  LIGHT["Light (Quang - 11 loài)"] <-->|"Đối xứng Khắc nhau (1.25x)"| DARK["Dark (Ám - 3 loài)"]
  TAICHI["Light + Dark (heo_thai_cuc_than_thu - 1 loài)"] -.->|"Cộng hưởng Song hệ"| LIGHT
  TAICHI -.->|"Cộng hưởng Song hệ"| DARK
  NEUTRAL["Neutral (Trung tính - 10 loài)"] -.->|"Nhận hệ từ Đối tác / An toàn 1.0x"| LIGHT
```

### 9.3. Mạng lưới Di truyền, 7 Loài Cô lập, Tiến hóa & Liên kết Boss/Dungeon

```mermaid
flowchart LR
  subgraph BASE["Nhóm Khởi Nguyên (6 loài không có công thức đầu ra)"]
    C1["heo_hong, heo_vang, heo_xam, heo_cam (common)"]
    C2["heo_sua, heo_dau (uncommon)"]
  end

  subgraph CORE_TREE["Nhánh Lai Chính (BF-001 đến BF-060)"]
    U["heo_matcha, heo_socola + Rare Hub (6 loài)"]
    E["Epic Branch (20 loài, gồm 2 cô lập)"]
    L["Legendary Peak (12 loài, gồm 4 cô lập)"]
    M["Mythic Tier (10 loài, nhiều nút cụt)"]
    CEL["Celestial Apex (10 loài, gồm Thanh Long & Thái Cực)"]
  end

  subgraph ISOLATED["7 Loài Cô Lập 100% (0 Công Thức Tạo / 0 Làm Bố Mẹ)"]
    ISO1["Epic: heo_lan_su_rong, heo_may_keo_bong"]
    ISO2["Legendary: heo_nu_hoang_tra_sua, heo_tien_hoa_anh_dao"]
    ISO3["Legendary: heo_phi_hanh_gia_meo, heo_tho_ngoc, heo_rong_vang_hoang_hon"]
  end

  subgraph FUTURE_HOOKS["Định Hướng Tiến Hóa & Dungeon/Boss (Đề Xuất)"]
    EVO1["Thức tỉnh Bond / Biến thể Chiến đấu giữ nguyên chuồng"]
    EVO2["Dungeon Drops: Hóa Thạch / Ấn Nhẫn Giả / Lõi Mecha / Kho Báu"]
    EVO3["Cầu nối Secret Hybrid cho 7 loài Cô lập (DEC-05)"]
    EVO4["Nối heo_chu_tuoc & Thanh Long vào Thái Cực (DEC-09)"]
  end

  C1 -->|"BF-001..BF-010"| U
  C2 -->|"Lai Sữa & Dâu"| U
  U -->|"BF-011..BF-035"| E
  E -->|"BF-036..BF-050"| L
  L -->|"BF-051..BF-058"| M
  M -->|"BF-059, BF-060"| CEL

  C1 -.->|"Cầu nối đề xuất"| EVO1
  ISO1 -.->|"Liên kết Lễ Hội & Đám Mây"| EVO3
  ISO2 -.->|"Liên kết Trà Sữa & Hoa Đào"| EVO3
  ISO3 -.->|"Liên kết Không Gian, Trăng & Rồng"| EVO3
  M -.->|"Mảnh Tứ Tượng"| EVO4
  EVO2 -.->|"Mở khóa Theme Cổ Đại / Ninja / Robot / Pirate"| E
```

### 9.4. Kiến trúc Hợp nhất 5 Hệ thống Tương lai trên Nền tảng HeoDex 2.0

```mermaid
flowchart TD
  HDEX["HEODEX 2.0 (Identity Registry: 11 Clans + 8 Elements + Themes + Role)"]
  GEN["1. Genetic System (Gen Cố định / Cá thể IV / Di truyền Phôi Sạch)"]
  BRD["2. Breeding 2.0 (Đa công thức, Phân hóa 4 cặp trùng, Secret Hybrid)"]
  CMB["3. Turn-Based Combat (6 Roles, Team Cost Cap 16, Element Cycle)"]
  DNG["4. Dungeon & Boss (Zone 3-6 Drops theo Clan/Element)"]
  EVO["5. Evolution & Bond (Thức tỉnh Chuồng + Form Biến hình)"]

  HDEX --> GEN
  GEN --> BRD
  HDEX --> CMB
  GEN --> CMB
  CMB --> DNG
  DNG -->|"Boss Catalyst"| EVO
  BRD -->|"Cầu nối 7 Loài Cô lập"| HDEX
  EVO -->|"Mở khóa Hình thái & Skill"| CMB
```

---

## 10. Các vấn đề và mâu thuẫn phát hiện

Tổng hợp toàn bộ điểm bất nhất phát hiện từ **Source Code thực tế**, **Báo cáo Audit cũ**, và **Bản chất dữ liệu 66 loài / 60 công thức**, chia làm 4 nhóm kèm mã quyết định tại [`HEODEX_2.0_DECISION_LOG.md`](HEODEX_2.0_DECISION_LOG.md).

### 10.1. Sai lệch giữa Source Code và Báo cáo Audit trước đây

| # | Hạng mục | Thực tế trong Source Code | Mô tả trong Báo cáo cũ | Tác động & Tham chiếu |
|---|---|---|---|---|
| **DISC-01** | Thời gian ấp 8 công thức Rare (`BF-001, 004, 005, 006, 007, 008, 020, 024`) | `breeding/genetics/breeding_matrix.json` ghi `hatchSeconds = 300`; `shared/hatchery.ts` đặt `rare = 120` (server chạy theo `hatchery.ts`) | Chưa nêu rõ độ lệch `300s` vs `120s` giữa JSON thiết kế và hằng số runtime | Gây hiểu nhầm thời gian ấp gấp 2.5 lần nếu lấy số từ JSON (`DEC-11`) |
| **DISC-02** | Thời gian lớn (`growthSeconds`) của 11 loài đầu | `server/src/seed.ts` gán nhanh hơn `RARITY_GROWTH_SECONDS` (`shared/retention.ts`: `420/900/1800s`): `panda=170`, `nong_dan=165`, `tieu_thu=175`, `bang_gia=185`, `thien_than=220`, `ac_quy=220`, `phi_hanh_gia=230`, `hoang_tu=240`, `trung_thu=230`, `rong_lua=280`, `than_tai=300` | Chỉ tóm tắt mức chung của `shared/retention.ts` | Tạo chênh lệch nhịp nuôi `2.5x–6.4x` giữa 11 loài đời đầu và 47 loài batch sau (`DEC-11`) |
| **DISC-03** | Phân bổ Asset 3D theo từng giống (`66/66`) | `53` loài dùng `outfits/<id>_outfit.glb`; `6` loài dùng model riêng ở root (`heo_hong`, `heo_nong_dan`, `heo_phu_thuy`, `heo_than_tai`, `heo_ho_ly_tinh`, `heo_hoang_kim_thanh_long` — tổng `9` file `.glb`); `7` Common/Uncommon (`sua`, `dau`, `vang`, `xam`, `cam`, `matcha`, `socola`) procedural-only (`0` GLB riêng). `66/66` đủ SVG | Gộp chung `53 + 9` GLB dễ hiểu nhầm 7 loài procedural có model riêng | Cần chốt chiến lược Evolution cho 7 loài procedural-only (`DEC-10`) |

### 10.2. Lỗ hổng bản sắc: Nhóm 16 loài `Confidence = Low` & 10 loài `Element = Neutral`

Kiểm tra trực tiếp `description` và `visualConfig` trong `server/src/seed.ts`:
1. **10 loài giữ `Element = Neutral`** *(do thuần nông trại, thú cưng hoặc đồ ngọt, chưa có yếu tố nguyên tố)*: `heo_hong` (common), `heo_vang` (common), `heo_xam` (common), `heo_sua` (uncommon), `heo_socola` (uncommon), `heo_tieu_thu` (rare), `heo_shiba` (rare), `heo_banh_macaron` (rare), `heo_may_keo_bong` (epic), `heo_meo_may_man` (legendary) — xem `DEC-03`.
2. **Nhóm `Confidence = Low` (`16` loài trong Bảng Mục 4):** Bao gồm `heo_hong`, `heo_vang`, `heo_xam`, `heo_socola`, `heo_tieu_thu`, `heo_shiba`, `heo_banh_macaron`, `heo_phi_hanh_gia`, `heo_tra_sua`, `heo_ca_phe_sua`, `heo_may_keo_bong`, `heo_meo_may_man`, `heo_nu_hoang_tra_sua`, `heo_phi_hanh_gia_meo`, `heo_hoang_de_banh_quy`, `heo_vu_tru_tinh_van`. Nguyên nhân chính:
   - Cụm **Ẩm thực & Thú cưng** thiếu liên hệ nguyên tố vật lý/ma thuật (`DEC-03`).
   - Cụm **Vũ trụ (`phi_hanh_gia`, `vu_tru_tinh_van`, `phi_hanh_gia_meo`)** đang phải tạm ánh xạ sang `Lightning`/`Dark` do 8 nguyên tố gốc chưa có hệ Không gian (`DEC-04`).

### 10.3. Xung đột & Bất cân đối trong mạng lưới 60 công thức (`BF-001`..`BF-060`)

1. **7 loài cô lập 100% (`0` công thức đầu ra và `0` lần làm bố mẹ):**
   - `heo_lan_su_rong` (epic), `heo_may_keo_bong` (epic), `heo_nu_hoang_tra_sua` (legendary), `heo_tien_hoa_anh_dao` (legendary), `heo_phi_hanh_gia_meo` (legendary), `heo_tho_ngoc` (legendary), `heo_rong_vang_hoang_hon` (legendary). Hiện người chơi không thể tự lai ra 7 loài này (`DEC-05`).
2. **16 loài nút cụt chỉ làm con (`Dead-end`, tổng cộng `23` loài chưa từng làm bố mẹ):**
   - Đáng chú ý nhất là **`heo_chu_tuoc` (`mythic`)** bị cụt nhánh và chưa kết nối vào công thức Thái Cực `BF-060` (`huyen_vu + bach_ho`), đồng thời **`heo_hoang_kim_thanh_long` (`celestial`)** cũng không có nhánh hậu duệ hay vai trò xúc tác Tứ Tượng (`DEC-09`).
3. **4 cặp bố mẹ có 2 kết quả cạnh tranh:**
   - `heo_sua + heo_xam` → `BF-001` (`heo_panda`, weight 65) vs `BF-006` (`heo_bang_gia`, weight 50).
   - `heo_nong_dan + heo_socola` → `BF-015` (`heo_trung_thu`, weight 60) vs `BF-025` (`heo_ca_phe_sua`, weight 60).
   - `heo_hoang_tu + heo_shiba` → `BF-023` (`heo_meo_may_man`, weight 55) vs `BF-030` (`heo_su_tu_nho`, weight 60).
   - `heo_matcha + heo_vang` → `BF-024` (`heo_banh_macaron`, weight 60) vs `BF-033` (`heo_hoa_huong_duong`, weight 60). (`DEC-06`)
4. **2 công thức làm giảm bậc độ hiếm (`Rarity Downgrade`):**
   - `BF-039`: `heo_ac_quy` (**epic**) + `heo_vu_tru_tinh_van` (**celestial**) → `heo_phu_thuy` (**epic**).
   - `BF-043`: `heo_rong_lua` (**legendary**) + `heo_matcha` (**uncommon**) → `heo_rong_ngoc` (**epic**). (`DEC-08`)
5. **7 đầu ra có 2 công thức tạo thành:** `heo_tieu_thu` (`BF-005/008`), `heo_bang_gia` (`BF-006/007`), `heo_thien_than` (`BF-009/010`), `heo_trung_thu` (`BF-014/015`), `heo_cau_vong` (`BF-018/019`), `heo_ca_phe_sua` (`BF-025/026`), `heo_hoang_de_banh_quy` (`BF-027/028`) (`DEC-06`).

### 10.4. Mất cân đối phân bổ Gia tộc & Chồng lấn Theme

1. **`DARK_MAGIC` chỉ có 2 loài (`heo_ac_quy`, `heo_phu_thuy`)**, rất mỏng so với đối trọng `RADIANT_HEAVEN` (`7` loài) hoặc `NATURE_SEA` (`10` loài) (`DEC-01`).
2. **Các cặp tên/chủ đề gần nhau dễ nhầm vai trò nếu thiếu Lore bổ sung:**
   - `heo_thien_than` (`epic`) vs `heo_thien_su` (`celestial`) vs `heo_nu_than_anh_sang` (`celestial`).
   - `heo_tra_sua` (`epic`) vs `heo_nu_hoang_tra_sua` (`legendary`, lại bị cô lập khỏi `heo_tra_sua` trong `breeding_matrix`).
   - `heo_phi_hanh_gia` (`epic`) vs `heo_phi_hanh_gia_meo` (`legendary`, cô lập) vs `heo_vu_tru_tinh_van` (`celestial`) vs `heo_ngan_ha` (`celestial`).
   - `heo_bang_gia` (`rare`) vs `heo_ky_si_bang` (`mythic`) vs `heo_huyen_thoai_rong_bang` (`celestial`).

---

## 11. Lộ trình phát triển tiếp theo

### 11.1. Lộ trình 5 Giai đoạn (Chỉ triển khai sau khi Chủ dự án phê duyệt `DEC-01` → `DEC-12`)

| Giai đoạn | Phạm vi | Đầu việc chính | Điều kiện tiên quyết | Mức rủi ro & Bảo toàn |
|---|---|---|---|---|
| **GĐ 1: Khóa Metadata & Nâng cấp `HeoDexModal.tsx`** | Client + Shared | Đưa bảng `Clan`, `Element`, `Theme`, `CombatRole`, `Lore`, `VisualBadge` vào file metadata đọc-chỉ (`shared/heodexMetadata.ts`); thêm bộ lọc đa trục & cây gia phả vào `HeoDexModal.tsx` | Owner duyệt `DEC-01`, `DEC-02`, `DEC-03`, `DEC-04`, `DEC-10` | **Thấp** — Không chạm DB, không sửa công thức gốc |
| **GĐ 2: Genetic System & Breeding 2.0** | Server + Shared + Client | Triển khai 3 tầng Gen (`Cố định / Cá thể IV / Di truyền Phôi Sạch`); phân hóa 4 cặp trùng & 7 kết quả đa CT; xử lý 7 loài cô lập & đồng bộ `hatchSeconds`/`growthSeconds` | Owner duyệt `DEC-05`, `DEC-06`, `DEC-08`, `DEC-11` | **Trung bình** — Bảo toàn tương thích 100% dữ liệu heo cũ |
| **GĐ 3: Chăm sóc Chuồng → `Bond` & Turn-Based Combat** | Server + Client | Gắn chỉ số `Bond Lv.1–10` từ việc cho ăn/tắm/nựng tại chuồng 3D vào sức mạnh đội hình; triển khai 6 Role + `Team Cost Cap 16` + Vòng khắc 8 Nguyên tố | Owner duyệt `DEC-07` | **Trung bình** — Cân bằng `Common/Rare` vs `Celestial` |
| **GĐ 4: Dungeon, Boss & Hệ thống `Zone 3/4/5/6`** | World + Server | Liên kết `Zone 3–6` thành lộ trình săn nguyên liệu theo Clan/Element (Hóa Thạch, Ấn Nhẫn Giả, Lõi Mecha, Bản Đồ Hải Tặc, Ấn Tứ Tượng) | GĐ 3 ổn định & Owner duyệt `DEC-12` | **Trung bình–Cao** — Giữ nhịp cozy, tránh ép farm nặng |
| **GĐ 5: Evolution & Hình thái Biến hình Có kiểm soát** | Server + Art Pipeline | Triển khai **Awakening / Combat Transform** (không thay thế hình thái chuồng đã duyệt; ưu tiên lộ trình Tứ Tượng / Thái Cực / Form Shift) | Owner duyệt `DEC-09` & quy chuẩn Art 3D riêng | **Cao** — Mọi thay đổi hình ảnh phải qua bước duyệt riêng |

### 11.2. Nguyên tắc Thiết kế Trải nghiệm Người chơi (Player Experience Guardrails)

1. **Không Ép Nhiệm Vụ Tuyến Tính Khô Cứng:** Cho phép người chơi tự chọn hướng tập trung (Sưu tầm & Lai tạo HeoDex 2.0, Trang trí & Chăm chuồng `Bond`, hoặc Chiến thuật `Cost Cap 16` đi Dungeon).
2. **Kiểm soát Thời Gian Chờ & Tận Dụng Tác Vụ Chuồng:** Đồng bộ mốc ấp/lớn hợp lý (`DEC-11`); biến các thao tác cho ăn/tắm/nựng thành nguồn tăng **Bond + Thức ăn Buff** có giá trị trực tiếp trong Dungeon.
3. **Giá trị Lâu Dài Cho Mọi Bậc Hiếm:** Kết hợp `Team Cost Cap 16`, độ chênh lệch chỉ số nền hợp lý (`1.35x–1.55x`), trạng thái an toàn `Neutral` của các loài `Common`, và cơ chế Phôi Sạch truyền Gen.

---

> **TRẠNG THÁI TÀI LIỆU:** **HOÀN THÀNH THIẾT KẾ (READ-ONLY).**  
> **DỪNG TẠI ĐÂY ĐỂ CHỜ CHỦ DỰ ÁN PHÊ DUYỆT** toàn bộ 12 quyết định trong [`HEODEX_2.0_DECISION_LOG.md`](HEODEX_2.0_DECISION_LOG.md) trước khi chuyển sang giai đoạn lập trình.
