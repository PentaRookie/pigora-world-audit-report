# PIGORA WORLD — BREEDING-001: BREEDING 2.0 GAMEPLAY DESIGN

**Mã nhiệm vụ:** `BREEDING-001`  
**Trạng thái:** Chờ Chủ dự án phê duyệt (`PENDING OWNER APPROVAL`)  
**Chế độ:** `READ-ONLY RESEARCH & DESIGN` *(Không sửa code, database, API, 60 công thức gốc, GLB/SVG hay production)*  
**Tài liệu đồng bộ:**
- [`BREEDING_2.0_SIMULATION_REPORT.md`](BREEDING_2.0_SIMULATION_REPORT.md) *(5 Case mô phỏng & kết quả Monte Carlo `1.000` / `10.000` lượt)*
- [`BREEDING_2.0_ECONOMY_ANALYSIS.md`](BREEDING_2.0_ECONOMY_ANALYSIS.md) *(Chi phí, thời gian, nguồn nguyên liệu & chống lạm phát)*
- [`BREEDING_2.0_DECISION_LOG.md`](BREEDING_2.0_DECISION_LOG.md) *(Hồ sơ `BDEC-01` → `BDEC-12` chờ Chủ dự án chọn)*

---

## 1. Triết lý Thiết kế & Ranh giới Giả định (Liên kết `HDEX-001` / `HDEX-002`)

### 1.1. Triết lý Cốt lõi
> **"Người chơi phải cảm thấy mình đang khám phá một thế giới sinh vật có di truyền và ký ức riêng, không phải đang vận hành một máy quay xổ số."**

Breeding 2.0 không thay thế toàn bộ lối chơi nông trại ấm áp hiện có; nó **mở rộng chiều sâu trên nền 60 công thức cũ** bằng 4 nguyên tắc:
1. **Dễ với người mới (`Basic`):** Hai chú heo thường vẫn lai đơn giản bằng 1 chạm như hiện tại.
2. **Có chủ đích với người khám phá (`Secret` + `Clues`):** Mỗi công thức bí mật đều có **manh mối sinh học/văn hóa** để suy luận thay vì thử mò hàng trăm lần.
3. **Giá trị gắn bó từng cá thể (`Genetics`):** Cùng một loài nhưng mỗi con có **Bộ Gen (`IV`, `Tính cách`, `Gen Lặn`, `Passive`, `Variant`)** riêng.
4. **Kết nối vòng lặp toàn game (`Dungeon ↔ Crop/Aqua ↔ Breeding`):** Nguyên liệu đột biến rơi từ Boss/Dungeon & nông sản Zone 3–4, không phải bán độc quyền trong Shop.

### 1.2. Ranh giới Giả định (Không mặc định `HDEX` đã được duyệt)
Do cả `HDEX-001` và `HDEX-002` đều đang ở trạng thái **`PENDING OWNER APPROVAL`**, bảng dưới đây tách bạch phần nào đã khóa trong Source Code và phần nào chỉ là giả định cấu trúc chờ duyệt:

| Thành phần | Trạng thái Hiện tại | Quy ước trong `BREEDING-001` |
| :--- | :--- | :--- |
| `66` loài (`pig_species`), `60` công thức `SEED_RECIPES`, `breeding_matrix.json` | **Thật / Đã chạy Production** | Bảo toàn 100%, không sửa đổi. |
| Phí ổ ấp `BREED_NEST_FEE_GOLD`, phí mượn `NEIGHBOR_BORROW_FEE_GOLD`, `catalyst_mutation` (`400G`), `RARITY_INCUBATION_SECONDS`, `RARITY_BREED_COOLDOWN_MS`, `Butler (+15%)` | **Thật / Đã chạy Production** | Làm mốc Baseline để thiết kế & mô phỏng. |
| `10/11 Clan`, `8 Element + Neutral`, `IV Grade (C–SS)`, `Recessive Element`, `Passive Trait` | **`[Giả định từ HDEX-001/002 — Chưa duyệt]`** | Được sử dụng dưới dạng **mẫu cấu trúc module**; nếu Chủ dự án thay đổi số Clan/Element tại `DEC-01..04`, Breeding 2.0 tự cập nhật theo bảng ánh xạ metadata. |
| `Dragon Dungeon`, *Dragon Scale*, *Ancient Dragon Horn*, *Dragon Heart*, *Phoenix Feather*, `Holy Dragon Pig` | **`[Ví dụ định hướng / Concept mô phỏng — Chưa có trong game]`** | Chỉ dùng để kiểm chứng cơ chế & toán học mô phỏng ở `BREEDING_2.0_SIMULATION_REPORT.md`. |

---

## 2. Kiểm toán Hệ thống Lai tạo Hiện tại (10 Hạng mục) & Sai lệch Phát hiện

Kiểm tra trực tiếp Source Code (`server/src/seed.ts`, `server/src/simulation.ts`, `server/src/routes/game.ts`, `server/src/routes/hatchery.ts`, `server/src/db.ts`, `shared/hatchery.ts`, `shared/retention.ts`, `shared/items.ts`, `shared/butler.ts`, `client/src/components/BreedingModal.tsx`, `breeding/genetics/breeding_matrix.json`) và đối chiếu với `FULL_TEXT_REVIEW_REPORT.md`, `PIG_COLLECTION_REORGANIZATION_AUDIT.md`, `HEODEX_2.0_DESIGN_PROPOSAL.md`, `HEODEX_2.0_REVIEW_REPORT.md`, `HEODEX_2.0_DECISION_LOG.md`:

### 2.1. Bảng Kiểm kê 10 Hạng mục Hệ thống Hiện tại

| # | Hạng mục kiểm tra | Thực tế trong Source Code |
| :---: | :--- | :--- |
| **1** | **66 giống heo (`pig_species`)** | Đủ 66 loài (`common=4, uncommon=4, rare=6, epic=20, legendary=12, mythic=10, celestial=10`), đủ `66/66` SVG. |
| **2–3** | **60 công thức lai (`SEED_RECIPES`)** | Khớp 100% giữa `server/src/seed.ts` và `breeding_matrix.json`: `uncommon=2, rare=8, epic=21, legendary=9, mythic=10, celestial=10` (`19` cần `catalyst_mutation`, `41` không cần). |
| **4** | **`breeding_matrix.json`** | Ghi `implementedRecipesCount=60`, `proposedConceptCount=9` (`PROP-001..009`), `speciesCount=66`. |
| **5** | **`catalyst_mutation`** | Vật phẩm Shop duy nhất cho lai (`400G`, `shared/items.ts`), trừ 1 bình mỗi lần lai chọn `useCatalyst=true` (`routes/game.ts:L784-788`). |
| **6** | **Cách tính xác suất (`simulation.ts:L316-377`)** | - Nếu cặp bố mẹ khớp công thức hợp lệ (và đủ điều kiện catalyst): tỷ lệ trúng công thức = `min(0.99, baseRecipeChance + bonusRatio)` với `baseRecipeChance = 0.72` (thường) hoặc `0.92` (có catalyst); `bonusRatio` tối đa `0.25` (Butler `+15%` + Friendship tier `0%/+10%/+20%`?).<br>- Nếu có nhiều công thức trùng cặp (4 cặp cạnh tranh), roll theo `weight * rarityWeightScale` (tăng nhẹ trọng số cho bậc hiếm khi có `bonusRatio > 0`).<br>- Nếu trượt công thức (`28%` hoặc `8%`) hoặc không có công thức: **rơi về Fallback (`L366-376`)** chọn 1 trong 2 giống bố/mẹ theo `FALLBACK_HIGHER_RARITY_CHANCE_BY_GAP` (`[0.5, 0.25, 0.1, 0.04, 0.015, 0.005, 0.002]`). |
| **7** | **Thừa hưởng ngoại hình & Rarity** | Đời con thừa hưởng 100% hình hài + Rarity cố định của loài `childSpecies` được chọn; cá thể chỉ random thêm `gender` (`50% M / 50% F`) và `adultWeightKg` (`routes/game.ts:L848,868`). **Chưa có ngoại hình biến thể, chưa có Gen/IV/Passive.** |
| **8** | **Thời gian & Chi phí (`retention.ts`, `hatchery.ts`)** | - **Phí Ổ Ấp (`BREED_NEST_FEE_GOLD`):** `50 / 100 / 150 / 350 / 600 / 850 / 1200G` theo Rarity cao nhất của bố mẹ.<br>- **Phí Mượn Hàng Xóm (`NEIGHBOR_BORROW_FEE_GOLD`):** tối đa `3 lượt/ngày`, chủ heo nhận `30%` qua Mailbox.<br>- **Cooldown lai bố mẹ (`RARITY_BREED_COOLDOWN_MS`):** `45s / 90s / 3m / 8m / 15m / 20m / 30m` (nhân với hệ số Trạm Ổ Ấp và Quản Gia `0.7`).<br>- **Thời gian ấp trứng (`RARITY_INCUBATION_SECONDS`):** `8s / 20s / 120s / 1200s (20m) / 2700s (45m) / 4500s (75m) / 7200s (2h)` (giảm `15p` khi xem QC, giới hạn `15` QC/ngày). |
| **9** | **Vật phẩm hiện có** | `7` vật phẩm Shop (`shared/items.ts`), cộng thêm tài nguyên nông trại/thủy sản mới ở Stage 4 (`carrot`, `corn`, `strawberry`, `golden_apple` trong `shared/crops.ts`; `koi_gold`, `lotus_shrimp`, `jade_carp`, `pearl_clam` trong `shared/aqua.ts`). |
| **10** | **API & Giao diện lai tạo** | - **API:** `POST /api/game/pigs/breed`, `GET /api/hatchery`, `POST /api/hatchery/:eggId/watch-ad`, `POST /api/hatchery/:eggId/hatch`.<br>- **UI:** `BreedingModal.tsx` (`814` dòng — chọn Bố/Mẹ hoặc Heo mượn, bật `Thuốc Đột Biến`, xem dự đoán Fallback/Recipe & phí Vàng, Helper Pass xem gợi ý công thức mới) + `HatcheryModal.tsx` (tối đa `4` slot + `2` slot Helper Pass). |

### 2.2. 6 Sai lệch Phát hiện giữa Tài liệu Cũ & Source Code (`B-DISC-01` → `B-DISC-06`)

| Mã | Sai lệch phát hiện | Trong Tài liệu / Mô tả Shop | Trong Source Code Thực tế |
| :--- | :--- | :--- | :--- |
| **B-DISC-01** | **Công dụng thật của `catalyst_mutation`** | `shared/items.ts` ghi: *"Mở khóa sinh sản hiếm & `+35%` tỉ lệ đột biến"*. | `server/src/simulation.ts:L331,366` chỉ tăng xác suất trúng công thức từ `72%` → **`92%` (`+20%`)**, mở `requires_catalyst=1`, và **LUÔN trả `mutated: false`** (đột biến ngẫu nhiên phi công thức đang bị khóa ở `L367`). |
| **B-DISC-02** | **Comment thời gian Cooldown** | `routes/game.ts:L800` ghi comment `(3m / 15m / 45m / 2h)`. | `shared/retention.ts:L113-121` thực chạy **`45s / 90s / 3m / 8m / 15m / 20m / 30m`**. |
| **B-DISC-03** | **Thời gian ấp `Rare` trong JSON** | `breeding_matrix.json` ghi `hatchSeconds = 300s` cho 8 công thức Rare. | `shared/hatchery.ts:L6` chạy **`120s`**. |
| **B-DISC-04** | **Dữ liệu Gen ở `user_pigs`** | `FULL_TEXT_REVIEW_REPORT` nhắc tiềm năng di truyền, `HEODEX 2.0` đề xuất 3 tầng Gen. | `server/src/db.ts` (`user_pigs`) **chưa có bất kỳ cột Gen/IV/Trait nào**, mới chỉ có `species_id`, `parent_a/b_species_id`, `gender`, `adult_weight_kg`. |
| **B-DISC-05** | **Trần Bonus Lai** | Nhiều báo cáo chỉ cộng tay `Butler +15%` + `Friendship`. | `simulation.ts:L330-332` ép kẹp **`bonusRatio <= 0.25`** và **`recipeSuccessChance <= 0.99`**. |
| **B-DISC-06** | **Nguồn nguyên liệu Stage 4 chưa nối vào Breeding** | `PIG_COLLECTION_AUDIT` gợi ý dùng nguyên liệu nông trại. | `shared/crops.ts` (`carrot`, `corn`, `strawberry`, `golden_apple`) và `shared/aqua.ts` (`koi_gold`, `lotus_shrimp`, `jade_carp`, `pearl_clam`) đã tồn tại trong shared/server nhưng **chưa có bất kỳ kết nối nào vào `Breeding`**. |

---

## 3. Thiết kế Cấu trúc Lai tạo 4 Cơ chế (Breeding 2.0 Architecture)

```mermaid
flowchart TD
  INPUT["Chọn Bố (A) + Mẹ (B) + Kỹ thuật Lai + Vật phẩm (Tùy chọn)"]
  CHECK{"Kiểm tra Điều kiện Lai"}
  BASIC["A. BASIC BREEDING (Khớp 60 SEED_RECIPES đã mở)"]
  SECRET["C. SECRET BREEDING (Rule/Tag Engine + Manh mối 3 Tầng)"]
  MUT["D. MUTATION BREEDING (Boss / Farm Catalysts kích hoạt Đột biến)"]
  GEN["B. GENETIC INHERITANCE (3 Tầng Gen: Cố định / Cá thể IV / Di truyền)"]
  OUT["Trứng / Bé Heo Mới + Cập nhật Manh mối HeoDex 2.0"]

  INPUT --> CHECK
  CHECK -->|"Khớp cặp cơ bản"| BASIC
  CHECK -->|"Khớp Rule ẩn (Clan/Elem/Trait/Item)"| SECRET
  CHECK -->|"Có Boss/Farm Catalyst"| MUT
  BASIC --> GEN
  SECRET --> GEN
  MUT --> GEN
  GEN --> OUT
```

### 3.1. Cơ chế A — `BASIC BREEDING` (Lai tạo Cơ bản)
*Dành cho Người chơi mới & vòng lặp hằng ngày — Giữ nguyên `100%` độ đơn giản của `60` công thức hiện tại.*
- **Cách hoạt động:** Chọn 2 heo trưởng thành (của mình hoặc 1 heo mượn hàng xóm), không bắt buộc vật phẩm đặc biệt (ngoại trừ `19` công thức gốc có `requiresCatalyst = true` dùng `catalyst_mutation`).
- **Hỗ trợ tân thủ:** Những công thức đã mở khóa được ghim ngay trong **Sổ Tay Công Thức**, chỉ cần **1 chạm "Chọn Bố Mẹ Phù Hợp"** là tự điền vào ổ lai.
- **Thời gian lai hợp lý:** Giữ tốc độ nhanh ở tầng thấp (`8s` Common, `20s` Uncommon, `120s` Rare) theo `shared/hatchery.ts`, không tạo wait-wall.

### 3.2. Cơ chế B — `GENETIC BREEDING` (Lai tạo Di truyền — 3 Tầng Tinh Gọn)
*Giải quyết dứt điểm tình trạng "mọi con heo cùng loài đều giống nhau" mà KHÔNG biến màn hình thành bảng Excel rối chữ.*

| Tầng Gen | Thuộc tính | Quy tắc Di truyền | Hiển thị trực quan trên UI |
| :--- | :--- | :--- | :--- |
| **1. Đặc điểm CỐ ĐỊNH của Giống** | `speciesId`, ngoại hình gốc (`GLB/SVG`), `Rarity`, `[Giả định HDEX: Clan & Primary Element]` | Theo loài đầu ra được chọn từ Basic / Secret / Fallback. | Khung thẻ & huy hiệu loài + biểu tượng hệ chính. |
| **2. Đặc điểm RIÊNG của Cá thể** *(Đời con tự sinh từ bố mẹ)* | - **1 Chỉ số `IV Grade` (`C / B / A / S / SS`):** Biên độ chỉ số `0.88x → 1.22x` (có trần `SS <= 15%`).<br>- **1 `Personality` (Tính cách):** 1 trong 6 tính cách (Dũng cảm, Lanh lợi, Kiên trì, Dịu dàng, Tinh quái, Hào phóng) — ảnh hưởng nhẹ câu thoại & 1 chỉ số nhỏ.<br>- **1 `Variant Aura / Coat` (Hiếm `1.5%–3%`):** Ánh kim (`Shiny`) hoặc đốm màu phụ nhẹ (shader rim-tint). | `IV` kế thừa trung bình IV bố mẹ + phân phối chuẩn giới hạn `SS <= 15%`; `Variant` tăng xác suất nếu bố/mẹ có sẵn hoặc có Kỹ thuật/Catalyst. | **Tối đa 3–4 Icon Badge nhỏ gọn**, hoàn toàn không hiển thị chục dòng chỉ số rối mắt! |
| **3. Đặc điểm TRUYỀN SANG ĐỜI CON** *(Hereditary Pool)* | - **1 `Recessive Element` (Gen Nguyên tố Lặn):** Có thể kế thừa từ bố/mẹ khác hệ để mang sang đời F2/F3.<br>- **1 `Passive Trait` Kế thừa:** Tối đa `1` slot chủ lực (VD: *Long Ấn*, *Nguồn Sữa*, *Hút Nhiệt*, *Tăng Tốc*).<br>- **1 `Bloodline Tag` (Dấu ấn Dòng máu):** VD *Huyết thống Long Tộc*, *Dấu ấn Thiên Giới* — dù mang thân xác Common/Rare vẫn kích hoạt được công thức Bí mật! | Mỗi cá thể chỉ giữ **tối đa `1` Gen Lặn + `1` Passive + `1` Bloodline Tag** để bảng gen luôn sạch gọn. Dùng kỹ thuật lai hoặc khóa gen để ưu tiên giữ slot mong muốn. | Sơ đồ nối 2 chấm tròn từ Bố & Mẹ tụ vào phôi Trứng ở giữa! |

### 3.3. Cơ chế C — `SECRET BREEDING` (Lai tạo Bí mật Bằng Manh mối & Rule Engine)
*Không khóa cứng thời tiết/giờ thực, không biến thành trò thử mò 100 lần vô định.*
- **Nguyên tắc Tag-Based Rule Engine:** Thay vì chỉ viết cứng cặp `(speciesA, speciesB)` — dễ làm công thức bí mật bế tắc — một công thức Secret được định nghĩa bằng **Điều kiện Hợp thành (Rule)**:
  - Ví dụ cấu trúc Rule: `[Parent A: mang Bloodline Dragon] + [Parent B: thuộc Clan/Hệ Light (hoặc có Gen Lặn Light)] + [Vật phẩm: Dragon Scale / Holy Crest] + [Kỹ thuật: Đồng Tâm]` *(Tất cả nhãn Clan/Element ở trạng thái `[Giả định — chờ duyệt HDEX]`)*.
- **Hệ thống Manh mối 3 Tầng (`Clue Discovery`):** Thay vì để ô `???` mù tịt, người chơi thu thập manh mối tự nhiên qua Gameplay (đánh Dungeon, thu hoạch Zone 3–4, hoặc **Thử nghiệm lai thất bại có hướng dẫn**):
  - **Manh mối Cấp 1 (Vùng Nghi vấn):** Hiển thị hình bóng (silhouette) + gợi ý 1 điều kiện lớn (VD: *"Cần sự giao thoa giữa Huyết thống Rồng và Ánh Sáng"*).
  - **Manh mối Cấp 2 (Khớp 1 Nửa):** Khi người chơi đặt đúng 1 bên Bố/Mẹ hoặc đúng Clan/Gen nhưng thiếu vật phẩm, nút **"Xem Trước"** phát sáng **Vòng Cộng Hưởng 50%** và ghi gợi ý cụ thể (VD: *"Phát hiện xung đột năng lượng Rồng–Quang! Thiếu một vật dẫn mang vảy rồng từ Hang Rồng"*).
  - **Manh mối Cấp 3 (Công Thức Khám Phá):** Ngay khoảnh khắc mở ra giống mới lần đầu, công thức đầy đủ + câu chuyện khám phá được khắc vào **Sổ Tay HeoDex 2.0**, kèm phần thưởng Gems/Danh hiệu Nhà Thám Hiểm.
- **Điều kiện Môi trường & Kỹ thuật Lai:**
  - Thời tiết (`Nắng / Mưa / Tuyết`) hoặc Thời gian (`Ngày / Đêm`) chỉ tạo **Soft Bonus (`+10%–15%`)**, **TUYỆT ĐỐI KHÔNG KHÓA CỨNG** công thức.
  - **3 Kỹ thuật Lai tạo (`Breeding Techniques`)** người chơi tự chọn (không tốn tiền thật):
    1. *Cân Bằng (Standard):* Tỷ lệ đều, phí thấp.
    2. *Tập Trung Giống (`Lineage Focus`):* `+10%` tỷ lệ ra công thức/giống mới, `-5%` đột biến ngẫu nhiên.
    3. *Kích Hoạt Đột Biến (`Resonance Surge`):* `+8%` tỷ lệ xuất hiện Gen Lặn/Passive hiếm/Variant khi dùng kèm Catalyst, `+15%` thời gian ấp.
- **Cơ chế Giảm Xui Xẻo (`Soft-Pity Cộng hưởng`):** Không dùng mốc `100%` cứng vô lý sau `N` lần cố định; thay vào đó, mỗi lần thử đúng điều kiện Secret/Rare mà không ra giống đích, **Chỉ số Cộng Hưởng (`Resonance Charge`)** tích lũy thêm **`+10%`** (tới trần **`72%`**), khiến 94%+ người chơi khám phá thành công trong `≤ 5` lần thử (đã kiểm chứng bằng Monte Carlo ở Phần 3 của Báo cáo Mô phỏng).

### 3.4. Cơ chế D — `MUTATION BREEDING` (Lai tạo Đột biến Qua Vật phẩm Gameplay)
*Cấm tuyệt đối tạo vật phẩm đột biến chỉ để bán lấy Gem/Vàng trong Shop.*

| Vật phẩm *(Ví dụ định hướng — Chưa duyệt)* | Nguồn gốc Gameplay Bắt buộc | Tác dụng Cơ chế trong Breeding 2.0 |
| :--- | :--- | :--- |
| **`catalyst_mutation` *(Hiện có — `400G`)*** | Shop Chuồng / Quà Nhiệm vụ / Bounty | Mở khóa `19` công thức gốc + tăng xác suất trúng công thức lên `88%–92%` + cộng nhẹ xác suất giữ Gen hiếm. |
| **Vật phẩm Nông Sản / Thủy Sản (`Z3/Z4 Catalyst`)** *(Đề xuất)* | Chế biến từ `strawberry`, `golden_apple` (`shared/crops.ts`) & `jade_carp`, `pearl_clam` (`shared/aqua.ts`) | **Target Catalyst (Xúc tác Định hướng):** Giúp chọn đích danh 1 nhánh trong 4 cặp bố mẹ trùng nhau, hoặc cộng `ivBoost` nhẹ (`<= +0.15` trên thang `IV`) + rút ngắn cooldown. |
| **Dragon Scale** *(Ví dụ định hướng)* | Rơi từ **Dragon Dungeon Boss** | Mở khóa/tăng mạnh xác suất di truyền **`Dragon Bloodline Gene`** sang đời con & làm chìa khóa cho nhánh Secret Long Tộc. |
| **Ancient Dragon Horn** *(Ví dụ định hướng)* | Rơi từ **Ancient Boss / Dungeon Tầng Cao** | Tăng cơ hội truyền **Gen Huyết Thống Cổ Đại** + dịch chuyển nhẹ phân phối IV về ngưỡng cao (`ivBoost <= +0.25`, vẫn giữ trần `SS <= 15%`). |
| **Dragon Heart** *(Ví dụ định hướng)* | Rơi từ **Fire/Dragon Raid Boss** | Tăng xác suất mang **`Recessive Element: Fire`** + Passive thuộc tính Hỏa cho cả các loài khác tộc/Neutral. |
| **Phoenix Feather** *(Ví dụ định hướng)* | Rơi từ **Celestial / Flame Trial Boss** | Mở cơ hội đột biến Passive **Tái Sinh / Hồi Phục** và tăng nhẹ xác suất **`Variant Aura`**. |
| **Gen Lock Charm *(Bùa Khóa Gen)*** | Guild Shop / Bounty Tuần (bằng Guild Coin + Vàng) | Cho phép khóa **1 Passive Trait** hoặc **1 Recessive Element** chắc chắn truyền sang đời con (`100%` ở slot Gen, không ảnh hưởng tỷ lệ ra loài hiếm). |

---

## 4. Quy trình UI/UX Trải nghiệm Người chơi (10 Bước Trực quan)

Thiết kế ưu tiên **hình ảnh nhân vật 3D/2D + biểu đồ di truyền nối dây trực quan + ít chữ tối đa** cho cả Desktop lẫn Mobile Portrait (`390×844`):

```mermaid
flowchart LR
  S1["1. Vào Khu Lai"] --> S2["2. Chọn Bố & Mẹ"] --> S3["3. Xem Thẻ Gen Trực Quan"] --> S4["4. Chọn Phương Pháp"] --> S5["5. Gắn Xúc Tác / Bùa"]
  S5 --> S6["6. Xem Dự Đoán & Manh Mối"] --> S7["7. Xác Nhận Chi Phí"] --> S8["8. Hiệu Ứng & Ấp/Nở"] --> S9["9. Soi Cá Thể Mới"] --> S10["10. Khắc HeoDex 2.0"]
```

| Bước | Hành động | Người chơi nhìn thấy gì trên màn hình? | Nguyên tắc tối giản UX |
| :---: | :--- | :--- | :--- |
| **1** | **Mở khu vực lai tạo** | Giao diện chia 2 vùng: **Sân khấu Ghép Đôi 3D/2D** ở trên (Bố trái – Phôi Trứng giữa – Mẹ phải) và **2 Tab đơn giản**: *Lai Nhanh (Công thức đã biết)* / *Phòng Thí Nghiệm Gen (Khám phá & Di truyền)*. | Tân thủ mặc định mở ở *Lai Nhanh*; tab *Thí Nghiệm Gen* mở từ Lv.4–5 để không choáng ngợp. |
| **2** | **Chọn bố mẹ** | Lưới chọn heo hiển thị **ảnh + Rarity màu + Icon Hệ + huy hiệu `IV Grade` (`S/SS`)**. Kéo/chạm để đưa 2 chú heo lên bệ. Hỗ trợ lọc nhanh *Có công thức mới*, *Mang Gen hiếm*, *Heo hàng xóm*. | Tự ẩn/làm mờ heo chưa trưởng thành hoặc đang cooldown kèm đồng hồ tròn nhỏ. |
| **3** | **Xem thông tin di truyền** | Dưới chân mỗi bố/mẹ hiện đúng **1 thanh gọn gồm tối đa 4 Icon Badge**: `[IV: S]` `[Hệ Lặn: Băng]` `[Passive: Long Ấn]` `[Dòng máu: Long Tộc]`. Bấm vào icon mới mở tooltip ngắn 1 câu. | Tuyệt đối không trình bày dạng bảng chữ 10 dòng. |
| **4** | **Chọn phương pháp lai** | 3 nút thẻ hình nhỏ dễ bấm: **Cơ Bản** *(mặc định)* / **Tập Trung Giống** / **Kích Hoạt Đột Biến**. | Chỉ hiển thị icon + con số tác động (VD `+10% Khám phá`), không viết đoạn văn dài. |
| **5** | **Chọn vật phẩm** | 2 ô gắn tròn ngay dưới Phôi Trứng ở giữa: **Ô Xúc Tác** (`catalyst_mutation`, *Target Catalyst*, *Dragon Scale*...) & **Ô Khóa Gen** *(tùy chọn)*. Chạm vào mở túi vật phẩm có gắn chú thích nguồn rơi (*"Rơi ở Hang Rồng"*). | Chỉ sáng đèn những vật phẩm có tác dụng thật sự với cặp bố mẹ đang chọn. |
| **6** | **Xem dự đoán và manh mối** | **Vòng Tròn Dự Đoán Trực Quan** ở giữa tự xoay sáng lên:<br>- Hiện thanh tỷ lệ màu sắc (`72% Loài A / 28% Dự phòng`) — tổng luôn `100%`.<br>- Nếu gần khớp Secret Recipe: hiện **Tia Sáng Cộng Hưởng + Manh mối** (*"Đạt 2/3 điều kiện: Thiếu Xúc tác Long Tộc"*).<br>- Hiện biểu đồ nối dây mảnh dự báo **Gen Lặn & Khoảng IV có thể ra (`A–S`)**. | Tạo cảm giác háo hức suy luận trước khi bấm nút! |
| **7** | **Xác nhận** | Nút CTA to rõ ràng: **`ẤP TRỨNG (Phí Vàng)`**. Hiện xác nhận cảnh báo duy nhất nếu công thức đang tụt độ hiếm (`BF-039`, `BF-043`) hoặc dùng vật phẩm Boss hiếm. | Minh bạch 100% chi phí trước khi trừ tài nguyên. |
| **8** | **Nhận kết quả** | Hiệu ứng gộp tia sáng từ Bố & Mẹ → Trứng rung theo màu độ hiếm/ánh cầu vồng nếu trúng Secret/Shiny → Vào Ổ Ấp hoặc Nở Trứng với hoạt cảnh đập vỏ trứng. | Trứng trúng Secret hoặc Variant Shiny có **viền vỏ trứng hoa văn đặc biệt** để tạo phấn khích ngay từ lúc đang ấp! |
| **9** | **Xem thông tin di truyền cá thể mới** | Thẻ **"Chào Đời!"** nổi bật: 3D/2D heo con ở trung tâm + **Sơ đồ Cội nguồn 3 nhánh** chỉ rõ *Lấy IV từ đâu, Kế thừa Gen Lặn nào từ Bố/Mẹ, Đột biến mới (nếu có)* + nút **[Giữ vào Chuồng / Cất Kho]** hoặc **[Khóa Bảo Vệ]**. | Giải thích ngay **vì sao kết quả đó xuất hiện** (VD: *"Nhờ Dragon Scale + Heo Lửa → Thức tỉnh Gen Lặn Long Tộc!"*). |
| **10** | **Cập nhật HeoDex & Lịch sử khám phá** | Biểu tượng HeoDex nảy nhẹ với badge `MỚI!`: Ghi nhận loài mới hoặc cập nhật **Biến thể Gen mới** của loài cũ, mở khóa **Manh mối mới** & trao **Thưởng Khám Phá Lần Đầu**. | Lưu lịch sử công thức vừa thử vào tab *Nhật ký Thử nghiệm* để người chơi không quên mình đã ghép gì. |

---

## 5. Quản lý & Khai thác Giá trị Cá thể Trùng lặp (Mục 8)

Nguyên tắc bắt buộc: **KHÔNG mặc định bắt người chơi hy sinh hay hợp nhất heo trùng**. Thay vào đó cung cấp 5 công cụ lưu giữ & khai thác tự nguyện:

| Tình huống Cá thể | Cơ chế Bảo vệ & Khai thác Giá trị (Không ép hy sinh) |
| :--- | :--- |
| **1. Cùng giống nhưng khác Gen** | Hiển thị nhãn phân biệt trực tiếp trên thẻ heo trong Chuồng/Kho (VD: *Heo Hỏa Long [IV: A • Hệ Lặn: Băng]* vs *Heo Hỏa Long [IV: S • Passive: Hồi Mana]*). Cho phép đặt **biệt danh** hoặc gắn tag mục tiêu (*Phôi F2*). |
| **2. Cá thể có Gen hiếm** *(Passive / Bloodline / Recessive)* | Có thể đưa vào **Sổ Lai Ké (`Stud Registry`)** cho bạn bè mượn phối giống nhận thưởng chia sẻ Vàng/Guild Coin; hoặc giữ nguyên làm "Mỏ Gen" vô hạn khi hết cooldown để truyền sang các loài cao hơn. |
| **3. Cá thể có Ngoại hình Đặc biệt (`Shiny / Variant`)** | Tự động bật khung sưu tập **`Variant Gallery`** trong HeoDex 2.0 (tạo thành tựu sưu tập riêng không bắt buộc) và được ưu tiên đặt ở **Khu Trưng Bày (`Sanctuary Zone 5`)** hoặc **Slot Tự Động Khóa** chống bán nhầm. |
| **4. Cá thể có `IV` Cao (`S / SS`)** | Trở thành chủ lực cho đội hình **Dungeon/Combat** và đóng vai trò "Giống Chuẩn" kéo chỉ số IV trung bình của đời con khi lai tạo. |
| **5. Cá thể có `Bond` Cao** *(Chăm sóc lâu dài trong chuồng)* | Bật **Khóa Bảo Vệ Tuyệt Đối (`Heart Lock`)** ngăn mọi thao tác bán/chuyển/hy sinh nhầm; chỉ số `Bond` tăng thẳng hiệu suất chiến đấu trong Combat/Dungeon và cộng nhẹ `+3–5%` xác suất giữ tính cách tốt cho con. |
| **6. Cá thể Trùng Hoàn Toàn** *(Cùng giống, IV thấp, không gen hiếm, không gắn Bond)* | Người chơi được **tự do chọn 1 trong 3 lối đi**:<br>(a) Cất vào **Kho Lưu Trữ Di Truyền (`Sanctuary Vault` — 150–200 chỗ không tốn render 3D)** để giữ kỷ niệm hoặc chờ ghép;<br>(b) Đặt vào **Slot Hỗ Trợ Nông Trại (`Farm Assist`)** giúp tăng tốc sản xuất nông sản/thủy sản Zone 3–4;<br>(c) **Tự nguyện** gửi đi **Thả Thảo Nguyên / Chuyển Hóa Tự Nguyện** nhận **`Heritage Points` (Điểm Di Sản)** để đổi Bùa Khóa Gen hoặc Target Catalyst *(thay vì bán tháo lấy Vàng thô gây lạm phát)* — tuyệt đối không ép buộc. |

---

## 6. Đánh giá Đối chiếu 10 Tiêu Chuẩn Bắt buộc (Mục 10)

| # | Câu hỏi Đánh giá | Câu trả lời trực diện & Bằng chứng |
| :---: | :--- | :--- |
| **1** | **Người chơi thực sự làm gì khi lai tạo?** | Chọn cặp bố mẹ phù hợp theo **Clan/Gen/IV**, chọn **Kỹ thuật lai**, gắn **Vật phẩm xúc tác/Boss/Khóa Gen**, quan sát **Vòng Cộng Hưởng & Manh mối** trước khi bấm lai, và nuôi/gắn kết với cá thể mới. |
| **2** | **Họ có thể kiểm soát kết quả đến mức nào?** | Kiểm soát có giới hạn rõ ràng: Chọn `Target Catalyst` để khóa nhánh trong cặp trùng; chọn `Gen Lock` để giữ **1 Passive hoặc 1 Gen Lặn**; chọn `Kỹ thuật` để nghiêng về độ ổn định hoặc đột biến; nhưng **không có vật phẩm nào đẩy loài hiếm/bí mật lên 100% ở lần đầu**, giữ trọn niềm vui bất ngờ. |
| **3** | **Gen được truyền như thế nào?** | Theo mô hình **3 tầng**: Loài & hệ chính theo Rule; `IV` theo phân phối trung bình bố mẹ có trần `SS <= 15%`; tối đa `1 Gen Lặn + 1 Passive + 1 Bloodline` kế thừa qua slot di truyền (tỷ lệ tăng khi dùng Catalyst hoặc Bùa Khóa Gen). |
| **4** | **Vật phẩm Boss tác động ra sao?** | Mở khóa công thức Secret theo Tag/Rule Engine, kích hoạt tỷ lệ xuất hiện `Bloodline Gene` / `Element Mutation` từ **0% → ngưỡng hữu dụng (`18%–52%`)**, và cộng tối đa `ivBoost <= +0.25`. Rơi từ Dungeon/Boss nên Combat tạo giá trị trực tiếp cho Breeding. |
| **5** | **Làm sao khám phá giống bí mật?** | Qua **3 tầng Manh mối (`Clue Discovery`)** + **Rule Engine** (dựa trên Bloodline/Clan/Element/Boss Item) + **Soft-Pity Cộng hưởng (`+10%/lần trượt`, trần `72%`)** — không phụ thuộc thời tiết/giờ thực, không bắt thử mò 100 lần. |
| **6** | **Làm sao giữ giá trị cá thể?** | Mỗi cá thể khác nhau ở `IV` + `Personality` + `Recessive` + `Passive` + `Variant` + `Bond`. Người chơi có **Kho 150–200 chỗ**, **Khóa Bảo Vệ**, **Stud Registry**, và **Farm Assist** — không bị ép tiêu hủy heo trùng. |
| **7** | **Làm sao ngăn lạm phát giống hiếm?** | Phối hợp 4 van khóa: (a) Trần `IV SS <= 15%`; (b) Tỷ lệ rơi Boss Item có kiểm soát + Cooldown hợp lý; (c) **Chuyển hóa heo thừa thành `Heritage Points` / giảm giá bán Vàng heo lai**; (d) Kho chứa tách khỏi 40 slot 3D giúp người chơi giữ giống chứ không bán tháo. *(Xem chi tiết 3 kịch bản Monte Carlo ở `BREEDING_2.0_ECONOMY_ANALYSIS.md`)*. |
| **8** | **Làm sao để người chơi mới không bị choáng ngợp?** | **Mở khóa lũy tiến (`Progressive Disclosure`):** Ngày 1 chỉ thấy tab **Lai Nhanh** (`Basic`) khớp 60 công thức cũ và huy hiệu `IV` đơn giản. Sau Lv.4–5 mới mở **Phòng Thí Nghiệm Gen**, Boss Item và Gen Lặn. |
| **9** | **Hệ thống có thể mở rộng thêm hàng trăm giống không?** | **Có.** Nhờ tách **Rule Engine theo Tag (`Clan + Element + Trait + Item`)** khỏi danh sách cặp cứng `parentA + parentB`, thêm 100 loài mới chỉ cần thêm metadata loài + vài Rule theo dòng họ là tự động liên kết mượt với hệ gen cũ. |
| **10** | **Có thể triển khai trên kiến trúc hiện tại mà không phá vỡ hệ thống cũ không?** | **Có.** Chỉ cần thêm bảng phụ `user_pig_genetics (pig_id FK, iv_grade, personality, recessive_element, passive_id, bloodline_tag, variant_id, heritage_locked)` trên SQLite (`server/src/db.ts`) và bổ sung module `genetics.ts` chạy song song phía sau `resolveBreeding()` (`simulation.ts`). Dữ liệu cũ mặc định gán an toàn là `IV: B` + Gen sạch; **60 công thức gốc, API cũ và schema `user_pigs` hiện hữu chạy nguyên vẹn 100%**. *(Ghi chú: Cần đồng bộ lại `HDEX` để có trường `Clan/Element` chính thức trước khi code)*. |

---

> **TRẠNG THÁI:** **HOÀN THÀNH THIẾT KẾ (`BREEDING-001` — `READ-ONLY`).**  
> **KHÔNG CHUYỂN SANG IMPLEMENTATION.** Dừng chờ Chủ dự án xem xét toàn bộ bộ 4 tài liệu và quyết định tại [`BREEDING_2.0_DECISION_LOG.md`](BREEDING_2.0_DECISION_LOG.md).
