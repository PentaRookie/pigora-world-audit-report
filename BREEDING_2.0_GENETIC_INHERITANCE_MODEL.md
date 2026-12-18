# PIGORA WORLD — BREEDING-002: MÔ HÌNH DI TRUYỀN THỰC SỰ (`GENETIC INHERITANCE MODEL`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ A (Phản biện & Tái thiết kế Mô hình Di truyền từ `BREEDING-001`)  
**Chế độ:** `READ-ONLY RESEARCH & DESIGN VALIDATION` *(Không sửa code/DB/60 công thức gốc)*  
**Cấu hình kiểm chứng:** [`sim/config/genetics_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/genetics_config.json)

---

## 1. Phê bình Mô hình `BREEDING-001` & Yêu cầu Sửa đổi

Trong `BREEDING-001`, dù đã nêu ý tưởng "3 tầng gen", phần xác suất thực tế lại mô tả theo kiểu **tung bảng xác suất độc lập rời rạc** (ví dụ: bốc ngẫu nhiên `55% dual_recessive / 37% single / 8% mutation` mà **không kiểm tra cặp alen thực sự của bố mẹ**). Hệ quả là:
1. Hai cá thể không thể **truyền và giấu một alen lặn qua nhiều đời** theo đúng logic di truyền sinh học (Mendel).
2. Nhập nhằng giữa **kết quả loài (`speciesId`)**, **chỉ số `IV`**, **ngoại hình `Shiny`**, và **đột biến vật phẩm**.

**Giải pháp của `BREEDING-002`:** Chuyển sang **Mô hình Di truyền Lưỡng bội Rút gọn (`Diploid-Inspired 4-Locus + Quantitative IV Model`)** tách bạch hoàn toàn **6 lớp độc lập**.

---

## 2. Kiến trúc 6 Lớp Tách Biệt Hoàn Toàn

```mermaid
flowchart TD
  PA["Bố (Parent A): Species + 4 Locus (dom,rec) + IV_A"] --> GAM_A["Giao tử Bố: 1 Alen / Locus"]
  PB["Mẹ (Parent B): Species + 4 Locus (dom,rec) + IV_B"] --> GAM_B["Giao tử Mẹ: 1 Alen / Locus"]

  GAM_A --> L1["Lớp 1: Species Resolution (60 SEED_RECIPES + Rule Engine + Fallback)"]
  GAM_B --> L1

  GAM_A --> L2["Lớp 2: Kiểu Gen Con (4 Locus lưỡng bội: Element, Bloodline, Passive, Coat)"]
  GAM_B --> L2

  PA --> L3["Lớp 3: Chỉ số IV Định lượng (Falconer h^2 = 0.70 + Item Delta)"]
  PB --> L3

  L2 --> L4["Lớp 4: Ngoại hình & Biểu hiện Shiny (35% Carrier Ss / 100% ss)"]
  L2 --> L5["Lớp 5: Kỹ năng & Compound Traits (VD: SOLAR_DRAGON, THERMAL_SHOCK)"]
  ITEMS["Vật phẩm Boss / Tự nhiên"] --> L6["Lớp 6: Đột biến (De Novo hoặc Item-Induced)"]
  L6 --> L2
```

| Lớp | Vai trò & Bản chất | Có phụ thuộc lớp khác không? | Ghi chú ràng buộc |
| :--- | :--- | :--- | :--- |
| **1. Kết quả Loài Con (`speciesId`)** | Xác định bé heo thuộc loài nào trong `66` loài (qua `60` công thức `SEED_RECIPES`, Rule Engine Secret, hoặc Fallback `shared/retention.ts`). | Đọc Tag/Bloodline từ Bố/Mẹ, **KHÔNG quyết định `IV` hay `Shiny`**. | Bảo toàn `100%` `60` công thức gốc. |
| **2. Kiểu Gen Cá Thể (`Genotype — 4 Locus`)** | Gồm 4 cặp alen `(dominant, recessive)` kế thừa từ 1 giao tử của Bố + 1 giao tử của Mẹ: **(1) `Element`**, **(2) `Bloodline`**, **(3) `Passive`**, **(4) `Coat/Shiny`**. | Chỉ thừa hưởng **trực tiếp từ alen bố mẹ** (hoặc đột biến Lớp 6). | Mỗi locus tối đa **2 alen (`dom`, `rec`)** — tổng tối đa `8` giá trị lưu trữ cực nhẹ. |
| **3. Chỉ số `IV` (`0–100` / `C–SS`)** | Xác định độ khỏe bẩm sinh bằng mô hình Di truyền Định lượng Falconer: $IV_{\text{con}} = 50 + 0.70(\overline{IV}_{\text{bố mẹ}} - 50) + \Delta_{\text{item}} + \varepsilon$. | Độc lập với `speciesId`; `IV SS` bị kẹp trần kiểm soát **`<= 15.00%`**. | Không cho phép `Common` hay `Celestial` khác công thức IV nhau. |
| **4. Ngoại hình (`Phenotype`)** | Loài cố định (`GLB/SVG` đã duyệt) + biểu hiện lớp phủ **`Shiny/Variant Aura`**. | Do Locus `Coat (S/s)` quy định theo **Độ thâm nhập không hoàn toàn (`Incomplete Penetrance`)**. | Không đẻ hàng loạt shader nặng vượt ngân sách `BENCH-40`. |
| **5. Kỹ năng & Passive** | Kỹ năng loài (cố định) + `1` Passive biểu hiện từ Locus `Passive` + **`Compound Trait`** nếu hội tụ đủ 2 alen đặc biệt. | Kích hoạt tự động từ kiểu gen ở Lớp 2. | Chỉ kích hoạt `Compound Trait` khi đủ cặp alen tổ hợp. |
| **6. Đột biến (`Mutation`)** | Thay đổi ngẫu nhiên 1 alen sang dạng mới (`Natural`) hoặc kích hoạt alen ẩn nhờ Vật phẩm Boss (`Item-Induced`). | Tác động trực tiếp lên Locus ở Lớp 2 **sau khi chọn giao tử**. | Phân biệt rạch ròi với xác suất ra loài mới ở Lớp 1. |

---

## 3. Giải đáp 9 Câu hỏi Thiết kế Mô hình Di truyền (Nhiệm vụ A)

### 3.1. Gene Trội và Gene Lặn hoạt động như thế nào?
- Mỗi cá thể sở hữu **2 bản sao (alen)** tại mỗi Locus: `(allele_1, allele_2)`.
- **Quy tắc Trội / Lặn phân cấp (`Dominance Hierarchy`):**
  - *Ví dụ Locus Bloodline:* Alen dòng máu thật (`DRG`, `LIGHT_BLOOD`) **đồng trội / trội hơn** alen rỗng (`none`), nhưng khi đứng cạnh nhau tạo trạng thái **Dị hợp tử mang gen (`DRG/none`)**: cá thể mang hình hài/biểu hiện bên ngoài là `DRG (ẩn nhẹ)` hoặc chưa thức tỉnh toàn phần, nhưng **giữ `50%` xác suất truyền `DRG` sang giao tử cho đời sau**.
  - *Ví dụ Locus Element:* Alen nguyên tố của loài con vừa sinh đóng vai trò **Trội biểu hiện (`dom`)**, còn alen nguyên tố còn lại nhận từ bố/mẹ khác hệ nằm ở vị trí **Lặn (`rec`)**.
  - *Ví dụ Locus Coat (`Shiny`):* `S` (Thường) **trội không hoàn toàn** trước `s` (Shiny): `SS` = `0%` Shiny, `Ss` = `35%` hiện Shiny / `65%` trông như heo thường nhưng vẫn là người mang gen ẩn (**Hidden Carrier**), `ss` = `100%` Shiny thuần chủng!

### 3.2. Cơ chế truyền Gene qua nhiều thế hệ
- Trong mỗi lần lai, Bố gửi **1 alen ngẫu nhiên (`50%` từ vị trí `1`, `50%` từ vị trí `2`)** ở từng Locus; Mẹ gửi **1 alen ngẫu nhiên (`50% / 50%`)**.
- **Hệ quả thực tế:** Không còn chuyện "tạo gen bằng bảng % chung chung". Nếu Bố có `(DRG, none)` và Mẹ có `(none, none)`, xác suất đời con giữ được `DRG` chính xác là **`50%`**, còn **`50%`** mất hẳn nếu không chọn lọc — buộc người chơi phải biết **giữ lại đúng đứa con mang gen** để nuôi dòng giống (`Chain 1` vs `Chain 5`).

### 3.3. Gene ẩn có thể xuất hiện trở lại như thế nào?
- Nếu **Cả Bố và Mẹ** đều là người mang gen ẩn dị hợp tử (`DRG/none × DRG/none` hoặc `Ss × Ss`):
  - **`25%`** đời con nhận cả 2 alen lặn từ bố và mẹ → **Đồng hợp tử (`DRG/DRG` hoặc `ss`)**, khiến đặc tính ẩn từ ông/bà **bùng phát trở lại hoàn toàn ở đời F3 (`Resurfacing`)**, ngay cả khi F2 ở giữa hoàn toàn không biểu hiện ra ngoài!
  - **`50%`** tiếp tục làm người mang gen ẩn (`DRG/none`), **`25%`** mất sạch gen (`none/none`).

### 3.4. Cơ chế Đột biến Tự nhiên vs Đột biến Tác động từ Vật phẩm
- **Đột biến Tự nhiên (`De Novo Mutation`):** Rất thấp để giữ giá trị gia phả:
  - Locus `Element`: `1.5%` phát sinh 1 alen nguyên tố phụ ngẫu nhiên.
  - Locus `Bloodline`: `0.5%` thức tỉnh hạt mầm huyết thống hiếm.
  - Locus `Coat (s)`: `1.5%` xuất hiện alen `s` đột biến tự nhiên.
- **Đột biến Tác động từ Vật phẩm (`Item-Induced`):**
  - *Bùa Khóa Gen (`Gen Lock Charm`):* Thay đổi cách bốc giao tử từ `50/50` thành **`100%` lấy đúng alen đã chọn từ bố hoặc mẹ** (chỉ tác động lên quá trình phân ly giao tử, không đẻ ra alen không có!).
  - *Vật phẩm Boss (`Dragon Scale`, `Phoenix Feather`, `Dragon Heart`):* Khi gắn vào ổ lai, **`Dragon Scale`** cộng **`+20%` tỷ lệ ép giao tử `DRG` trội/lặn** và khóa biến đổi thành alen Long Tộc; **`Phoenix Feather`** tăng độ thâm nhập hiển thị của carrier `Ss` từ `35% → 50%`.

### 3.5. Cách kế thừa Element, Passive, Bloodline và Ngoại hình
- **Element:** Nhận 1 alen hệ từ loài bố (hoặc `rec` của bố) và 1 alen hệ từ loài mẹ; biểu hiện tối đa `1` hệ chính + `1` hệ lặn (`2` slot).
- **Passive:** Mỗi bố/mẹ truyền `1` alen trong 2 alen Passive của mình; tối đa **`1` Passive chủ lực hoạt động** ở trạng thái biểu hiện, Passive thứ 2 nằm ở ngăn dự bị/di truyền cho đời con.
- **Bloodline:** Truyền theo cơ chế alen lưỡng bội `(dom, rec)`, giúp một con `heo_hong` thường mang `DRG/none` vẫn có giá trị làm bố/mẹ tạo dòng Rồng.
- **Ngoại hình (`Phenotype`):** Khung 3D/2D giữ nguyên **100% theo `speciesId` đã phê duyệt**; gen chỉ điều chỉnh lớp **Variant/Shiny rim-tint & biểu tượng huy hiệu** theo Locus `Coat`.

### 3.6. Cách truyền `Shiny` và `Coat Variants`
- Sử dụng quy luật **`S / s` với Độ thâm nhập không hoàn toàn (`35%` ở `Ss`, `100%` ở `ss`)**:
  - Giúp **ngay cả những cá thể nhìn bề ngoài bình thường (`Ss` ẩn)** vẫn có giá trị cực lớn nếu người chơi soi ra được alen `s` trong Hồ sơ Di truyền!
  - Khi lai `Ss × Ss`, tỷ lệ con trông thấy Shiny = `25% (ss) + 50% × 35% (Ss) = 42.50%` (kiểm chứng `10.000` lần đạt **`42.54%`**).

### 3.7. Cơ chế `IV` được kế thừa và biến đổi
- Bỏ hoàn toàn cách random phẳng vô lý; áp dụng **Phương trình Hồi quy Di truyền Định lượng Falconer** (`genetics_config.json`):
  $$IV_{\text{con}} = \text{clamp}_{[0,100]}\!\left(50 + 0.70 \cdot \left(\frac{IV_A + IV_B}{2} - 50\right) + \Delta_{\text{item}} + \varepsilon\right),\quad \varepsilon \sim \mathcal{N}(0, 10^2)$$
- Phân hạng: `C (<40)`, `B (40–54.99)`, `A (55–69.99)`, `S (70–84.99)`, `SS (≥85)`.
- Tính chất **Regression to the Mean (`h² = 0.70`)**: Con của cặp IV thấp vẫn có cơ hội bứt phá lên `A/S` nếu được ghép với bạn đời IV cao (`Chain 2`: `48 → 71.36` sau 5 đời), đồng thời muốn giữ đỉnh `S/SS` cần chọn lọc liên tục và bị giới hạn trần **`SS <= 15%`** ở tầng xác suất.

### 3.8. Gene có thể kết hợp thành Đặc điểm Mới (`Compound Traits`) không?
- **Có — Có kiểm soát (`Compound Traits`):** Khi 2 alen đặc thù từ 2 gia tộc/hệ khác nhau hội tụ đúng cặp trong cùng 1 cá thể con (ở trạng thái Dị hợp tử cộng hưởng hoặc Đồng hợp tử sau khi dùng Boss Catalyst), chúng **mở khóa 1 Đặc điểm Kép mới** mà cả bố lẫn mẹ đơn lẻ đều không có:
  - **`SOLAR_DRAGON_RESONANCE`:** Hội tụ `DRAGON_BLOOD` + `LIGHT_ESSENCE` (với `IV >= 70`) → Sát thương kép Hỏa–Quang + Thanh tẩy Thiêu Đốt đồng đội.
  - **`THERMAL_SHOCK`:** Hội tụ alen `FIRE` + `ICE` tại Locus Element → Bỏ qua `15%` kháng nguyên tố khi mục tiêu đang dính Bỏng/Băng.

### 3.9. Giới hạn Số lượng Gene để Tránh Quá Phức Tạp
- Áp dụng trần cứng **"4 Loci × 2 Alleles"** (`8` trường dữ liệu nhỏ gọn trong DB) nhưng **chỉ hiển thị tối đa `4` Huy hiệu biểu tượng trên thẻ UI**:
  1. `IV Badge` (`C/B/A/S/SS`)
  2. `Gen Nguyên tố Lặn` (`1` icon nhỏ cạnh hệ chính — ẩn nếu trùng hệ chính)
  3. `Passive Chủ lực` (`1` icon kỹ năng)
  4. `Huy hiệu Huyết thống / Shiny` (`1` icon nếu có — ẩn nếu bình thường)
- Nhờ quy tắc này, tân thủ hoặc cá thể thường chỉ thấy `1–2` icon sạch sẽ, hoàn toàn không bị quá tải thông số.
