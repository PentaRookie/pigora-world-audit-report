# PIGORA WORLD — BREEDING-002: MÔ PHỎNG DI TRUYỀN QUA 5 THẾ HỆ (`MULTI-GENERATION SIMULATION`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ B (`5` Chuỗi lai tạo × `5` Thế hệ, mỗi chuỗi chạy `10.000` dòng dõi)  
**Nguồn số liệu thực nghiệm:** `docs/game_audit/breeding_002/sim/output/sim_results.json` (Chạy từ `run_breeding_002_sim.mjs`)

---

## 1. Sơ đồ Tổng quan 5 Chuỗi Gia phả (Thế hệ `Gen 1 → Gen 5`)

```mermaid
flowchart TD
  G0["Gen 1 (Founders): heo_rong_lua (DRG/DRG, Fire/Fire, IV 72) + heo_thien_su (none/none, Light/Light, IV 78)"]
  G1["Gen 2 (F1): 100% Carrier (DRG/none, Fire/Light, IV TB 67.55) -> Outcross voi heo_hoang_tu (none/none)"]
  G2["Gen 3 (F2): 49.43% giu DRG/none | 50.57% Mat sach DRG -> Chon 2 Carrier lai nhau"]
  G3["Gen 4 (F3): 24.25% Tai xuat DRG/DRG | 50.98% Carrier | 24.77% Mat gen"]
  G4["Gen 5 (F4 + Dragon Scale): 41.54% Thuc tinh Dong hop tu DRG/DRG -> Lai Light Celestial"]
  G5["Gen 5 Ket qua: 44.57% mo khoa dong mau moi SOLAR_DRAGON_RESONANCE (IV TB 70.70)"]

  G0 --> G1 --> G2 --> G3 --> G4 --> G5
```

---

## 2. Chi tiết 5 Chuỗi Lai tạo Đa Thế Hệ (`N = 10.000` Dòng dõi / Chuỗi)

### Chuỗi 1: Tái xuất hiện Gen Rồng Ẩn & Hình thành Dòng máu Mới (`SOLAR_DRAGON`)
*Mục tiêu: Kiểm chứng đúng kịch bản Heo Rồng Lửa + Heo Thiên Sứ qua 5 thế hệ.*

| Thế hệ | Cặp Bố Mẹ & Điều kiện | Kiểu gen Con nhận được | Lý thuyết vs Thực nghiệm (`10.000` dòng) | Giải thích cơ chế & Trường hợp thất bại |
| :--- | :--- | :--- | :--- | :--- |
| **Thế hệ 1 (F1)** | `heo_rong_lua` (`DRG/DRG`, `FIRE/FIRE`, `IV 72`) × `heo_thien_su` (`none/none`, `LIGHT/LIGHT`, `IV 78`) | `DRG/none` (Carrier Rồng ẩn), `LIGHT/FIRE`, `IV TB = 67.55` | `100%` mang `DRG/none` (Thực nghiệm: **`100.00%`**) | Do bố thuần chủng `DRG/DRG`, toàn bộ F1 chắc chắn mang 1 alen Rồng ẩn. |
| **Thế hệ 2 (Outcross)** | Chọn 1 F1 (`DRG/none`) × `heo_hoang_tu` (`none/none`, `LIGHT/none`, `IV 62`) | `50%` `DRG/none` / `50%` `none/none`; `IV TB = 60.33` | Lý thuyết giữ `DRG`: `50.00%` → Thực nghiệm: **`49.43%`** | **Thất bại mất gen:** `50.57%` F2 mất vĩnh viễn alen `DRG`. Người chơi phải soi Gen để chọn đúng con giữ `DRG/none`. |
| **Thế hệ 3 (Tái xuất)** | Chọn 2 F2 mang gen (`DRG/none` × `DRG/none`) lai với nhau | `DRG/DRG` (Trỗi dậy), `DRG/none` (Ẩn), `none/none` (Mất); `IV TB = 59.38` | `25% / 50% / 25%` → Thực nghiệm: **`24.25%` `DRG/DRG` \| `50.98%` `DRG/none` \| `24.77%` mất gen** | **Chứng minh gen ẩn xuất hiện lại:** Tỷ lệ `24.25%` khôi phục hoàn toàn `DRG/DRG` đồng hợp tử từ 2 bố mẹ chỉ mang gen ẩn! |
| **Thế hệ 4 (`Dragon Scale`)** | F3 Carrier `DRG/none` × đối tác `DRG/none` + **`Dragon Scale`** (`lock 70%`, `ivDelta +3.5`) | Đẩy mạnh tái hợp `DRG/DRG` & `LIGHT/FIRE`, `IV TB = 65.79` | Lý thuyết `DRG/DRG`: `42.50%` → Thực nghiệm: **`41.54%`** | Vật phẩm Boss giúp tăng gần gấp đôi tỷ lệ khóa lại dòng máu thuần Rồng và kéo IV tăng vọt (`59.38 → 65.79`). |
| **Thế hệ 5 (Dòng máu mới)** | F4 thức tỉnh lai cùng dòng `LIGHT_BLOOD` (`IV 82`, `ivDelta +4.0`) | `DRG/LIGHT_BLOOD` + `IV >= 70` kích hoạt **`SOLAR_DRAGON_RESONANCE`** | Thực nghiệm mở khóa dòng máu mới: **`44.57%`**, `IV TB = 70.70` | **Hình thành dòng máu mới:** Kết hợp thành công Huyết thống Long Tộc + Quang Minh thành đặc điểm kép mới không có ở Gen 1. |

---

### Chuỗi 2: Luyện Phôi `Common` Lên Chiến Binh `IV S` + Passive (`heo_hong` `IV 48`)
*Mục tiêu: Chứng minh người chơi có thể nâng cấp dần dòng heo khởi đầu qua 5 thế hệ.*

* **Lộ trình 5 thế hệ:** Bắt đầu từ `heo_hong` (`common`, `IV 48`, không Passive) lần lượt ghép chọn lọc với các đối tác có IV tăng dần (`62 → 70 → 76 → 82 → 86`), bắt đầu ghép alen Passive `LONG_AN` từ Thế hệ 2 và dùng *Bùa Khóa Gen* giữ `LONG_AN` từ Thế hệ 4 (`seed = 3002000`).
* **Kết quả thực nghiệm (`10.000` dòng dõi):**
  - **Thế hệ 1:** `IV TB = 53.60` (`4.81%` đạt hạng `S+`)
  - **Thế hệ 2:** `IV TB = 58.21` (`13.23%` đạt `S+`)
  - **Thế hệ 3:** `IV TB = 62.05` (`23.16%` đạt `S+`)
  - **Thế hệ 4:** `IV TB = 67.82` (`41.98%` đạt `S+`)
  - **Thế hệ 5:** **`IV TB = 71.36`** (**`55.68%` đạt hạng `S/SS`**) và **`91.11%` giữ vững Passive `LONG_AN`**.
* **Ý nghĩa:** Một chú `heo_hong` bình thường khởi điểm hoàn toàn có thể trở thành **giống nòi `IV S/SS` mang Passive quý** nếu được lai tạo có chiến lược, thay vì bị vứt bỏ sau 10 phút đầu game.

---

### Chuỗi 3: Biểu hiện `Shiny` Độ Thâm Nhập Không Hoàn Toàn (`35%` ở `Ss`, `100%` ở `ss`)
*Mục tiêu: Chứng minh cá thể nhìn bình thường (`Ss` ẩn) vẫn đáng giữ giá trị cao.*

* **Kết quả thực nghiệm (`10.000` dòng dõi, `seed = 3003000`):**
  1. **Thế hệ 1 (`SS × ss`):** `100%` con mang kiểu gen `Ss`, nhưng chỉ **`34.98%`** hiện lấp lánh Shiny bên ngoài; **`65.02%` nhìn như heo thường** dù mang alen `s`.
  2. **Thế hệ 2 (Lấy con F1 nhìn bình thường `Ss` × `SS`):** **`32.80%`** con F2 tiếp tục trở thành **Người mang gen ẩn `Ss` không lộ diện**.
  3. **Thế hệ 3 (Ghép 2 người mang gen ẩn `Ss × Ss`):** Xuất hiện **`24.52%` `ss` Shiny Thuần Chủng (`100%` sáng)** + **`18.02%` `Ss` biểu hiện** → Tổng cộng **`42.54%` đời con lấp lánh Shiny** (lý thuyết `25% + 50%×35% = 42.50%`) sinh ra từ cặp bố mẹ **cả hai đều nhìn bình thường**!
  4. **Thế hệ 4 (Carrier `Ss × Ss` + `Phoenix Feather` `+15%` độ thâm nhập):** Tỷ lệ con biểu hiện Shiny tăng lên **`49.80%`**.

---

### Chuỗi 4: Lai chéo Hệ `Fire / Ice` Phục hồi Đặc điểm Kép `THERMAL_SHOCK`
* **Kết quả thực nghiệm (`10.000` dòng dõi, `seed = 3004000`):**
  - **Thế hệ 1 (`FIRE/FIRE × ICE/ICE`):** `100.00%` con là `FIRE/ICE`.
  - **Thế hệ 2 (Outcross với `FIRE/FIRE`):** **`50.59%`** giữ được alen lặn `ICE` (gần sát `50%` lý thuyết), `49.41%` mất hẳn `ICE`.
  - **Thế hệ 3 (Ghép 2 cá thể giữ `FIRE/ICE`):** **`49.95%`** tái lập cặp dị hợp tử `FIRE/ICE` mở khóa **`THERMAL_SHOCK`** (`25%` rơi về `FIRE/FIRE`, `25%` `ICE/ICE`).
  - **Thế hệ 5 (Kết hợp `Bùa Khóa Gen` giữ giao tử `ICE` khi ghép với `FIRE/FIRE`):** **`100.00%`** con mang `FIRE/ICE` chuẩn hóa dây chuyền.

---

### Chuỗi 5: Pha Loãng Gen Khi Lai Bừa Bãi (`Careless Outcrossing Dilution`)
* **Bối cảnh:** Lấy cá thể thuần `DRG/DRG` (`100%`) rồi liên tiếp lai bừa bãi với các đối tác bình thường (`none/none`) qua `5` thế hệ mà **không chọn lọc** hay dùng vật phẩm giữ gen (`seed = 3005000`).
* **Kết quả Lý thuyết vs Thực nghiệm (`10.000` dòng):**

| Thế hệ | `Gen 1` | `Gen 2` | `Gen 3` | `Gen 4` | `Gen 5` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Lý thuyết giữ được alen `DRG` (`0.5^(k-1)`)** | `100.00%` | `50.00%` | `25.00%` | `12.50%` | `6.25%` |
| **Thực nghiệm (`10.000` dòng dõi)** | **`100.00%`** | **`50.00%`** | **`24.44%`** | **`12.17%`** | **`6.29%`** |

---

## 3. Kết luận Nghiệm thu Đa Thế Hệ
So sánh trực tiếp **Chuỗi 1–4** (có chọn lọc & dùng cá thể giữ gen tốt) với **Chuỗi 5** (mất `93.71%` alen quý sau 5 đời lai bừa):
- **Khẳng định 100%:** Mô hình lưỡng bội 4-Locus + Falconer IV tạo ra **giá trị tích lũy dài hạn thực sự** cho việc lưu giữ và tuyển chọn cá thể bố mẹ mang gen ẩn (`Ss`, `DRG/none`, `FIRE/ICE`, `IV S`).
- Không có bất kỳ sự nhập nhằng nào giữa `speciesId`, `genotype`, `IV`, và `mutations`.
