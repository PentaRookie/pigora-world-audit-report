# PIGORA WORLD — BREEDING-001: MÔ HÌNH XÁC SUẤT & BÁO CÁO MÔ PHỎNG (`1.000` & `10.000` LƯỢT)

**Mã nhiệm vụ:** `BREEDING-001`  
**Tài liệu thiết kế gốc:** [`BREEDING_2.0_GAMEPLAY_DESIGN.md`](BREEDING_2.0_GAMEPLAY_DESIGN.md)  
**Script kiểm chứng:** `scratch/simulate_breeding_2_0.mjs` *(PRNG `Mulberry32` seeded, chạy trực tiếp bằng Node.js `v24.14.0`)*  
**Trạng thái:** Chờ Chủ dự án phê duyệt (`READ-ONLY SIMULATION`)

---

## 1. Mô hình Toán học Xác suất Kiểm chứng (Mục 5)

Toàn bộ công thức xác suất dưới đây thỏa mãn 6 ràng buộc bắt buộc:
1. **Tổng xác suất từng bước chọn (`Species`, `Gene Pool`, `IV Grade`) luôn bằng `100.00%` (`∑ P_i = 1.000000`)**, kiểm tra bằng hàm `assertValidDist()`.
2. **Không có vật phẩm nào vượt quá `100%`:** Mọi hệ số cộng dồn được kẹp biên dưới `100%` (`recipeCap <= 99%` như `simulation.ts:L332`, `Soft-Pity Cap = 72%`, `ivBoost <= +0.25`, `SS Cap <= 15%`).
3. **Không biến kết quả hiếm thành quá dễ dàng:** Ngay cả khi ghép 2 bố mẹ `IV S` + dùng vật phẩm Boss (`CASE 03` / `CASE 04` / `CASE 05B`), xác suất đạt `IV SS` bị kẹp trần lý thuyết tối đa **`15.00%`**.
4. **Chống thử mò hàng trăm lần & Chống xui kéo dài không ép `100%` cứng vô lý:** Áp dụng **Soft-Pity Cộng hưởng (`Resonance Charge`)**:
   $$P_k = \min(P_{\text{cap}},\, P_{\text{base}} + k \cdot \Delta_{\text{miss}})$$
   Trong đó `P_base = 22%`, mỗi lần trượt cộng `Δ_miss = +10%`, trần `P_cap = 72%` (reset về `0` khi trúng). Người chơi **không bao giờ gặp tình trạng `100%` máy móc vô lý nếu chưa đủ điều kiện**, nhưng tỷ lệ kẹt trên `8` lần chỉ còn **`0.1%`**, kỳ vọng trung bình **`2.825` lượt**.
5. **Phân tách rõ Xác suất Lý thuyết (`Theo`) và Kết quả Mô phỏng thực tế (`1K` & `10K` lượt).**

### 1.1. Pseudocode Kiểm chứng Chuẩn hóa Xác suất & `IV Grade`

```text
FUNCTION resolveBreeding2_0(parentA, parentB, technique, catalyst, bossItem, misses):
  // Bước 1: Tính phân phối Species đầu ra (luôn chuẩn hóa sum = 1.0)
  IF matchesBasicRecipe(parentA, parentB):
    pHit = min(0.99, (catalyst ? 0.88..0.92 : 0.72) + techBonus + butlerAndFriendBonus)
    distSpecies = { childSpecies: pHit, parentA: (1 - pHit) * fallbackA, parentB: (1 - pHit) * fallbackB }
  ELSE IF matchesSecretOrBossRule(parentA, parentB, bossItem):
    pSecret = min(0.72, baseSecret + misses * 0.10)   // Soft-Pity, reset misses=0 khi trúng
    distSpecies = normalize({ secretChild: pSecret, parentA: remA, parentB: remB })
  ELSE:
    distSpecies = fallbackByRarityGap(parentA, parentB) // Theo shared/retention.ts

  // Bước 2: Phân phối Bộ Gen (Fixed + Recessive + Passive + Mutation)
  distGene = normalizeGenePool(parentA, parentB, technique, catalyst, bossItem)

  // Bước 3: Phân phối IV Grade (C=1..SS=5) với trần cứng SS <= 15%
  mean = min(4.60, (scoreIV(parentA) + scoreIV(parentB)) / 2 + min(0.25, catalystBoost))
  FOR x IN 1..5: raw[x] = exp(-0.5 * ((x - mean) / 0.72)^2)
  IF (parentAvg < 3.0): raw[5] *= 0.25
  norm = raw / sum(raw)
  IF norm[5] > 0.15:
    scaleRest = 0.85 / sum(norm[1..4])
    norm[1..4] *= scaleRest
    norm[5] = 0.15

  RETURN sample(distSpecies), sample(distGene), sample(norm)
```

---

## 2. Mô phỏng Chi tiết 5 Tình huống Bắt buộc (Từ Đầu Đến Cuối)

### CASE 01 — Người chơi mới (Hai giống Common: `heo_hong` + `heo_vang`)

* **Bối cảnh & Ngõ vào:** Tân thủ sở hữu `heo_hong` (`common`, `[Giả định HDEX: Neutral]`, `IV: B`, không có Gen Lặn/Passive) và `heo_vang` (`common`, `[Giả định HDEX: Neutral]`, `IV: B`). Cặp này khớp công thức **`BF-004` (`heo_hong + heo_vang → heo_nong_dan (rare)`)** hiện có trong `SEED_RECIPES`.
* **Quy trình thực hiện:**
  1. Người chơi mở tab *Lai Nhanh*, chọn `heo_hong` + `heo_vang`, phương pháp *Cơ Bản*, **không dùng vật phẩm** (`useCatalyst = false`), tốn `150G` phí ổ ấp (`BREED_NEST_FEE_GOLD['rare']`).
  2. UI hiện trực quan thanh tỷ lệ **`72% Heo Bác Nông Dân (Rare) | 14% Heo Hồng | 14% Heo Vàng`** (vì gap Rarity giữa 2 bố mẹ `= 0` nên phần `28%` chia đều `50/50 = 14% / 14%`).
* **Thừa hưởng Gen & Kết quả:**
  - *Lượt mô phỏng tiêu biểu:* Ra **`heo_nong_dan` (`rare`, `IV: B` hoặc `A`)** với thời gian ấp `120s` (`shared/hatchery.ts`). Do `heo_hong` và `heo_vang` đều là phôi sạch, đời con giữ `78%` Gen sạch thuần / `16%` mang hạt mầm `Earth` tiềm ẩn / `6%` đột biến Passive nhẹ (*Chăm Chỉ +Vàng quà*).
* **Cách giải thích cho người chơi trên UI (Bước 9):**
  > *"Tuyệt vời! Bé Hồng + Bé Mơ Vàng hợp sức tạo thành **Heo Bác Nông Dân (Rare)** — Chỉ số **IV: A** nhỉnh hơn bố mẹ một bậc nhờ phối hợp khỏe mạnh!"*

---

### CASE 02 — Lai tạo Giống hiếm Khác gia tộc (`heo_thien_than` + `heo_phi_hanh_gia`)

* **Bối cảnh & Ngõ vào:** Người chơi ghép `heo_thien_than` (`epic`, `[Giả định HDEX: RADIANT_HEAVEN / Light]`, `IV: A`) + `heo_phi_hanh_gia` (`epic`, `[Giả định HDEX: COSMIC_ORDER / Lightning]`, `IV: A`). Cặp này khớp **`BF-018` (`→ heo_cau_vong (legendary)`)** trong `SEED_RECIPES`.
* **So sánh 2 phương án trên UI:**
  - **Nhánh A (Không dùng vật phẩm):** Tỷ lệ **`72% heo_cau_vong | 14% heo_thien_than | 14% heo_phi_hanh_gia`**. Đời con mang **`55%` Gen Lặn Giao Thoa (`Light` + `Lightning` giữ dấu ấn cả 2 tộc)**, `37%` chỉ giữ 1 hệ trội, `8%` đột biến Trait hiếm; `IV SS` chỉ ở mức `1.17%`.
  - **Nhánh B (Dùng `catalyst_mutation` `400G` + Kỹ thuật *Tập Trung Giống*):** Tỷ lệ vọt lên **`88% heo_cau_vong | 6% heo_thien_than | 6% heo_phi_hanh_gia`** (luôn `< 100%`). Nhờ Catalyst + Kỹ thuật, Gen Giao Thoa tăng lên **`62%`**, đột biến Trait hiếm tăng gấp đôi lên **`16%`**, và `IV S` nhảy từ `21.12%` → **`32.22%`** (`IV SS` đạt `2.89%`).
* **Các kết quả khác nhau có thể nhận được:** Dù cùng ra `heo_cau_vong (legendary)`, con có thể là *IV S + Gen Lặn Lôi (`Lightning`)* (hợp đội hình tốc độ) hoặc *IV A + Trait Thanh Tẩy* (hợp đội hình hỗ trợ), hoặc trượt về bản sao của 1 trong 2 bố mẹ (`12%` hoặc `28%`).

---

### CASE 03 — Boss Dungeon & Vật phẩm Di truyền (*Dragon Scale*)

* **Chuỗi Gameplay Liên Kết (`Combat → Dungeon → Boss Drop → Breeding`):**
  1. Người chơi mang `heo_rong_lua` (`legendary`, `IV: A/S`, sẵn **Dragon Bloodline Gene**) cùng đồng đội vào **Dragon Dungeon** `[Concept Stage 4+]`.
  2. Đánh bại Boss Hang Rồng, nhận phần thưởng **`Dragon Scale`** (`[Ví dụ định hướng]`).
  3. Mở Phòng Thí Nghiệm Gen: ghép `heo_rong_lua` (`IV: S` / `score=4`) + `heo_thien_su` (`celestial`, `[Giả định: RADIANT_HEAVEN / Light]`, `IV: A/S` → `parentAvg = 3.8`) và gắn **`Dragon Scale`**.
* **Tính toán Khả năng Di truyền & Mô phỏng Kết quả:**
  - *Xác suất Loài:* Không có sẵn công thức trong `60` cặp cũ, nên bình thường cặp này chỉ Fallback (`heo_rong_lua` / `heo_thien_su`). Khi gắn **`Dragon Scale`**, Rule Engine mở khóa cửa **Huyết thống Rồng Thức Tỉnh (`26%`)** bên cạnh Fallback ổn định (`49% heo_rong_lua` / `25% heo_thien_su`).
  - *Xác suất Gen:* `Dragon Scale` đẩy xác suất truyền **`Dragon Gene Dominant` lên `52%`**, **`Dragon Gene Recessive` lên `30%`**, và **`Ancient Flame Mutation` lên `18%`** (`ivBoost = +0.25`, đẩy `IV S = 62.33%`, `IV SS = 15.00%` chạm trần kiểm soát).
* **Giải thích vì sao kết quả xuất hiện:**
  - *"Nhờ **`heo_rong_lua`** mang sẵn huyết thống Rồng gặp vật dẫn **`Dragon Scale`** từ Boss Hang Rồng, dòng máu Long Tộc được khuếch đại và truyền sang cá thể con mang **Gen Lửa Cổ Đại** cùng **Dấu ấn Long Tộc**, làm cầu nối bước vào nhánh bí mật tiếp theo!"*

---

### CASE 04 — Khám phá Giống Bí mật (`Holy Dragon Pig` — `[Concept Mô phỏng]`)

* **Lưu ý:** *Holy Dragon Pig* là **ví dụ định hướng** chưa tồn tại trong `66` loài gốc (không sửa DB), dùng để kiểm chứng trọn vẹn vòng lặp khám phá **KHÔNG cần chờ thời tiết hay giờ thực tế**:
  1. **Thu thập Manh mối:** Khi khám phá Dungeon Thiên Giới & Hang Rồng, người chơi nhặt được **Manh mối Cấp 1**: *"Khi huyết thống Rồng Cổ chạm ánh sáng thuần khiết dưới sự dẫn dắt của Vảy Rồng & Thánh Ấn, một linh thú mới sẽ chào đời."*
  2. **Phân tích Bố/Mẹ:** Người chơi kiểm tra Chuồng/Kho: chọn 1 cá thể có **`Dragon Bloodline Tag`** (từ `CASE 03` hoặc `heo_hoang_dao_rong`) + 1 cá thể hệ **`Light`** (`heo_thien_su` hoặc `heo_nu_than_anh_sang`).
  3. **Xem Vòng Cộng Hưởng (Manh mối Cấp 2):** UI phát sáng `66%` kèm cảnh báo: *"Đã khớp Dòng máu Rồng + Ánh Sáng! Hãy gắn thêm vật dẫn từ Boss Rồng (`Dragon Scale`)."*
  4. **Thử nghiệm với Soft-Pity:** Lần đầu thử, tỷ lệ cơ sở của Secret là **`22%`** (bên cạnh `42%` ra dạng Rồng mang Gen Quang, `36%` ra dạng Quang mang Gen Rồng). Nếu lần 1 & 2 chưa ra, **Soft-Pity Cộng hưởng (`+10%/miss`)** tự đẩy tỷ lệ lên `32%` → `42%` → `52%` (tối đa `72%`) — **100% có sẵn quanh năm, không bắt chờ `night` hay `snow`**.
  5. **Phát hiện & Phần thưởng:** Khi nở trứng **`Holy Dragon Pig (Celestial)`**, Sổ Tay HeoDex khắc công thức mới, tặng thưởng Gems khám phá lần đầu + Huy hiệu *Nhà Giả Kim Long Tộc*.

---

### CASE 05 — Hai Cá thể Cùng Một Giống Nhưng Bộ Gen Khác Nhau (`heo_rong_lua`)

Chứng minh **2 chú `heo_rong_lua` (`legendary`)** cùng chung ngoại hình gốc có thể tạo ra thế hệ con **khác hẳn nhau**:

| Chỉ tiêu | Cặp 5A: 2× `heo_rong_lua` Nền Thường | Cặp 5B: 2× `heo_rong_lua` Tuyển Chọn Gen |
| :--- | :--- | :--- |
| **Bộ Gen Bố Mẹ** | `IV: B + IV: B` (`avg=2.0`), không có Gen Lặn, không Passive quý, không `Shiny`. | `IV: S + IV: S` (`avg=4.0`), mang **`Gen Lặn: Ice`**, **`Passive: Long Ấn (+ATK)`**, 1 bố/mẹ có **`Shiny Aura`**, dùng Kỹ thuật *Kích Hoạt Đột Biến* (`ivBoost=+0.20`). |
| **Giống đời con** | `100%` `heo_rong_lua` | `100%` `heo_rong_lua` |
| **Phân phối Gen Đời Con (Lý thuyết)** | - `88.00%` Hỏa Chuẩn (thường)<br>- `9.00%` Gen Lặn Tia Lửa nhẹ<br>- **`3.00%`** Đột biến `Shiny` / Passive | - `25.00%` Hỏa Chuẩn<br>- **`58.00%`** Mang cặp **Gen Lặn `Ice` + Passive *Long Ấn***<br>- **`17.00%`** **Đột biến kép (`Shiny` + Dual Trait)** |
| **Phân phối `IV Grade` (Lý thuyết)** | `C: 21.37% | B: 56.07% | A: 21.37% | S: 1.18% | SS: 0.00%` | `C: 0.00% | B: 0.65% | A: 17.36% | S: 66.98% | SS: 15.00%` |
| **Giá trị thực tế** | Heo thuần, dùng làm nguyên liệu cơ bản hoặc nuôi lấy điểm. | Đẻ ra **Siêu Hỏa Long IV S/SS mang Gen Băng + Long Ấn**, tạo khác biệt rõ rệt trong Combat & làm phôi đắt giá cho thế hệ sau! |

---

## 3. Kết quả Mô phỏng Monte Carlo Thực tế (`N = 1.000` & `N = 10.000`)

Toàn bộ bảng dưới đây ghi nguyên bản kết quả xuất ra từ `node scratch/simulate_breeding_2_0.mjs`:

### 3.1. Bảng Đối chiếu 5 Tình huống: Lý thuyết vs `1.000` Lượt vs `10.000` Lượt

| Case & Phân bổ | Lý thuyết (`Theo %`) | Mô phỏng `1.000` lượt | Mô phỏng `10.000` lượt | Sai lệch `10K` vs `Theo` |
| :--- | :--- | :--- | :--- | :---: |
| **CASE 01 (`BF-004`) — Species** | `nong_dan`: `72.00%` / `hong`: `14.00%` / `vang`: `14.00%` | `72.50%` / `13.40%` / `14.10%` | `72.22%` / `14.06%` / `13.72%` | `≤ 0.28%` |
| **CASE 01 — Genes** | `clean`: `78.00%` / `earth_seed`: `16.00%` / `passive`: `6.00%` | `79.40%` / `15.10%` / `5.50%` | `77.86%` / `16.06%` / `6.08%` | `≤ 0.14%` |
| **CASE 01 — `IV` (`C/B/A/S/SS`)** | `21.37 / 56.07 / 21.37 / 1.18 / 0.00` | `22.30 / 55.10 / 21.20 / 1.40 / 0.00` | `21.91 / 55.59 / 21.33 / 1.17 / 0.00` | `≤ 0.54%` |
| **CASE 02 (No Item) — Species** | `cau_vong`: `72.00%` / `thien_than`: `14.00%` / `phi_hanh_gia`: `14.00%` | `72.50%` / `13.40%` / `14.10%` | `72.22%` / `13.72%` / `14.06%` | `≤ 0.28%` |
| **CASE 02 (No Item) — Genes** | `dual_rec`: `55.00%` / `single`: `37.00%` / `rare_mut`: `8.00%` | `57.60%` / `35.20%` / `7.20%` | `55.30%` / `36.38%` / `8.32%` | `≤ 0.62%` |
| **CASE 02 (No Item) — `IV`** | `1.17 / 21.12 / 55.42 / 21.12 / 1.17` | `2.00 / 20.70 / 55.00 / 21.00 / 1.30` | `1.06 / 21.98 / 54.70 / 21.10 / 1.16` | `≤ 0.86%` |
| **CASE 02 (+Catalyst) — Species** | `cau_vong`: `88.00%` / `thien_than`: `6.00%` / `phi_hanh_gia`: `6.00%` | `88.40%` / `5.60%` / `6.00%` | `88.45%` / `5.68%` / `5.87%` | `≤ 0.45%` |
| **CASE 02 (+Catalyst) — Genes** | `dual_rec`: `62.00%` / `single`: `22.00%` / `rare_mut`: `16.00%` | `64.30%` / `19.70%` / `16.00%` | `62.35%` / `21.54%` / `16.11%` | `≤ 0.46%` |
| **CASE 02 (+Catalyst) — `IV`** | `0.42 / 12.28 / 52.19 / 32.22 / 2.89` | `0.70 / 12.40 / 50.90 / 32.10 / 3.90` | `0.48 / 12.13 / 52.51 / 32.17 / 2.71` | `≤ 0.32%` |
| **CASE 03 (`Dragon Scale`) — Species** | `awakened`: `26.00%` / `rong_lua`: `49.00%` / `thien_su`: `25.00%` | `25.40%` / `50.00%` / `24.60%` | `26.79%` / `48.23%` / `24.98%` | `≤ 0.79%` |
| **CASE 03 — Genes** | `dom`: `52.00%` / `rec`: `30.00%` / `flame_mut`: `18.00%` | `54.20%` / `27.80%` / `18.00%` | `52.45%` / `29.33%` / `18.22%` | `≤ 0.67%` |
| **CASE 03 — `IV` (`C/B/A/S/SS`)** | `0.01 / 1.08 / 21.57 / 62.33 / 15.00` | `0.00 / 1.90 / 21.60 / 61.90 / 14.60` | `0.03 / 1.02 / 22.37 / 61.36 / 15.22` | `≤ 0.97%` |
| **CASE 04 (Try 1 Secret) — Species** | `secret`: `22.00%` / `dragon`: `42.00%` / `light`: `36.00%` | `21.70%` / `43.20%` / `35.10%` | `22.35%` / `42.50%` / `35.15%` | `≤ 0.85%` |
| **CASE 04 — Genes** | `dual`: `28.00%` / `single`: `57.00%` / `rad_mut`: `15.00%` | `27.30%` / `57.60%` / `15.10%` | `28.35%` / `56.50%` / `15.15%` | `≤ 0.50%` |
| **CASE 04 — `IV` (`C/B/A/S/SS`)** | `0.00 / 0.55 / 16.09 / 68.36 / 15.00` | `0.00 / 1.20 / 15.70 / 68.50 / 14.60` | `0.01 / 0.61 / 16.30 / 67.86 / 15.22` | `≤ 0.50%` |
| **CASE 05A (Base Same-Sp) — Genes** | `std`: `88.00%` / `spark`: `9.00%` / `shiny_pas`: `3.00%` | `88.30%` / `9.30%` / `2.40%` | `87.82%` / `8.98%` / `3.20%` | `≤ 0.20%` |
| **CASE 05B (Elite Same-Sp) — Genes** | `std`: `25.00%` / `rec_ice+pas`: `58.00%` / `shiny_dual`: `17.00%` | `23.80%` / `59.00%` / `17.20%` | `25.48%` / `57.35%` / `17.17%` | `≤ 0.65%` |

### 3.2. Kiểm chứng Mô hình Khám phá `Soft-Pity` (`CASE 04`: `Base 22%`, `+10%/miss`, `Cap 72%`)

| Quy mô mô phỏng | Tổng số lượt lai phát sinh | Số lượt TB để mở khóa | Tỷ lệ trúng hiệu dụng | Trúng trong `≤ 3` lượt | Trúng trong `≤ 5` lượt | Trúng trong `≤ 8` lượt | Tỷ lệ vượt `10` lượt | Kỷ lục xui nhất (`Max Tries`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.000` lần khám phá** | `2.867` lượt | **`2.867`** | `34.88%` | `67.70%` | `94.10%` | `99.80%` | `0.10%` | `11` lượt |
| **`10.000` lần khám phá** | `28.252` lượt | **`2.825`** | `35.40%` | `69.79%` | `94.70%` | `99.90%` | `0.00%` | `10` lượt |

**Nhận xét kiểm chứng:** Cơ chế *Soft-Pity Cộng hưởng* giải quyết xuất sắc yêu cầu Mục 5: người chơi **không bao giờ gặp tình trạng bị ép chắc chắn `100%` giả tạo**, nhưng `99.90%` khám phá đều thành công trong `≤ 8` lần thử (kỳ vọng `~2.83` lần), triệt tiêu hoàn toàn cảnh thử mò 50–100 lần.

### 3.3. Mô phỏng Phân phối Hệ sinh thái (`1.000` & `10.000` Lượt Lai Hỗn Hợp)
Giả lập hành vi toàn server *(tỷ trọng người chơi chọn: `35%` Cơ bản Common/Rare, `35%` Trung cấp Epic/Leg, `20%` Cao cấp dùng Catalyst, `10%` Boss/Secret dùng `Dragon Scale` + Catalyst)* ở kịch bản cân bằng khuyến nghị (`Scenario B`):

| Chỉ số Hệ Sinh Thái | Mô phỏng `1.000` lượt (`B_1K`) | Mô phỏng `10.000` lượt (`B_10K`) | Đánh giá Ngưỡng An Toàn |
| :--- | :---: | :---: | :--- |
| **Phân bổ Rarity (`Common + Uncommon`)** | `6.40% + 2.90% = 9.30%` | `7.18% + 2.33% = 9.51%` | Ổn định làm Phôi Sạch & Fallback tân thủ. |
| **Phân bổ `Rare / Epic / Legendary`** | `30.50% / 23.00% / 23.40%` | `30.98% / 23.03% / 22.17%` | Trục xương sống đa dạng giữa game. |
| **`Mythic` + `Celestial` + `Secret Celestial`** | `7.00% + 2.50% + 4.30% = 13.80%` | `8.09% + 2.82% + 3.40% = 14.31%` | Không vượt ngưỡng kiểm soát nhờ Boss Gate & Cooldown dài. |
| **Tỷ lệ xuất hiện `Rare Gene / Đột biến Gen`** | `15.00%` | `16.45%` | Đủ hấp dẫn để người chơi săn Gen mà không bị bão hòa sau 1 ngày. |
| **Tỷ lệ xuất hiện Ngoại hình `Shiny / Variant`** | `2.20%` | `2.13%` | Giữ đúng độ quý hiếm sưu tầm (~1/47 lượt). |
| **Giá trị Xúc tác (`catalyst_mutation`) trong CASE 02** | Tăng thành công loài chính `+15.9%` (`72.5% → 88.4%`), gấp `2.2x` đột biến hiếm (`7.2% → 16.0%`), `IV S` tăng `+11.1%` | Tăng thành công loài chính `+16.23%` (`72.22% → 88.45%`), gấp `1.94x` đột biến hiếm (`8.32% → 16.11%`), `IV S` tăng `+11.07%` | Đúng vai trò nâng chất lượng nhưng không biến thành `100%` thắng tuyệt đối. |

---

> **KẾT LUẬN MÔ PHỎNG:** Mô hình xác suất và `IV Grade` trần `SS <= 15%` hội tụ ổn định giữa `1.000` và `10.000` lượt (sai lệch mẫu `< 1%`), bảo đảm `∑ P = 100%`, không sinh lạm phát giống hiếm. Xem phân tích tài chính & rủi ro lạm phát Vàng chi tiết ở [`BREEDING_2.0_ECONOMY_ANALYSIS.md`](BREEDING_2.0_ECONOMY_ANALYSIS.md).
