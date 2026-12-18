# PIGORA WORLD — BREEDING-001: BREEDING 2.0 DECISION LOG

**Dự án:** PIGORA WORLD  
**Nhiệm vụ:** `BREEDING-001` – Thiết kế Gameplay & Mô phỏng Breeding 2.0  
**Chế độ:** `READ-ONLY` *(Không tự phê duyệt thay Chủ dự án, không sửa code/DB/production)*  
**Tài liệu liên quan:**
- [`BREEDING_2.0_GAMEPLAY_DESIGN.md`](BREEDING_2.0_GAMEPLAY_DESIGN.md)
- [`BREEDING_2.0_SIMULATION_REPORT.md`](BREEDING_2.0_SIMULATION_REPORT.md)
- [`BREEDING_2.0_ECONOMY_ANALYSIS.md`](BREEDING_2.0_ECONOMY_ANALYSIS.md)

**Trạng thái:** Chờ Chủ dự án phê duyệt (`PENDING OWNER APPROVAL`)

---

## Bảng Tổng Hợp 12 Quyết Định Chờ Phê Duyệt (`BDEC-01` → `BDEC-12`)

| Mã | Chủ đề | Phụ thuộc `HDEX`? | Khuyến nghị kỹ thuật | Trạng thái |
| :--- | :--- | :---: | :--- | :---: |
| **BDEC-01** | Phạm vi giữ `60` công thức `SEED_RECIPES` + mở `Rule Engine` cho Secret/Boss | Không | Phương án A | `PENDING` |
| **BDEC-02** | Xử lý sai lệch `catalyst_mutation` (`+35%` chữ vs `+20%` code `simulation.ts`) | Không | Phương án B | `PENDING` |
| **BDEC-03** | Phạm vi Bộ Gen 3 Tầng (IV `C–SS`, tối đa 1 Gen Lặn + 1 Passive + 1 Bloodline) | Có (`DEC-03/07`) | Phương án A | `PENDING` |
| **BDEC-04** | Trần xác suất `IV Grade SS <= 15%` để chống lạm phát chỉ số hoàn hảo | Không | Phương án A | `PENDING` |
| **BDEC-05** | Cơ chế `Soft-Pity Cộng hưởng` (`+10%/miss`, trần `72%`, không ép `100%` cứng) | Không | Phương án A | `PENDING` |
| **BDEC-06** | Cấm khóa công thức theo thời tiết/giờ thực (chỉ dùng làm `Soft Bonus +15%`) | Không | Phương án A | `PENDING` |
| **BDEC-07** | Nguồn Vật phẩm Đột biến (Dungeon/Boss & Z3–Z4) — Cấm bán độc quyền Shop | Có (`DEC-12`) | Phương án A | `PENDING` |
| **BDEC-08** | Cơ chế Bùa Khóa Gen (`Gen Lock Charm`) & Bù đắp khi trượt công thức | Không | Phương án B | `PENDING` |
| **BDEC-09** | Giải quyết Heo Trùng lặp: Kho Lưu Trữ `150–200` chỗ + `Heritage Points` (không ép hy sinh) | Có (`HDEX DEC-10`) | Phương án A | `PENDING` |
| **BDEC-10** | Chọn Kịch bản Kinh tế Chống Lạm phát (`Kịch bản A / B / C`) | Không | Phương án B *(Kịch bản B)* | `PENDING` |
| **BDEC-11** | Tách 2 Tab UI (`Lai Nhanh` cho tân thủ / `Phòng Thí Nghiệm Gen` từ Lv.4–5) | Không | Phương án A | `PENDING` |
| **BDEC-12** | Điều kiện Mở khóa Triển khai (Chỉ mở sau khi duyệt `HDEX` + `BREEDING-001`) | Có (`HDEX-001/002`) | Phương án A | `PENDING` |

---

## Chi Tiết Các Quyết Định (`BDEC-01` → `BDEC-12`)

### BDEC-01 — Cấu trúc Song hành `60` Công thức Gốc & `Tag-Based Rule Engine`
* **Bối cảnh thực tế:** `server/src/simulation.ts` đang tra cứng cặp `(parentA, parentB)` trên `60` dòng `breeding_recipes`. Để mở rộng Secret, Boss Item và hàng trăm loài tương lai mà không đẻ ra hàng nghìn dòng bảng cứng, cần thêm lớp Rule Engine theo Tag (`Clan + Element + Bloodline + Item`).
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Giữ nguyên `100%` `60` công thức `SEED_RECIPES` ở lớp ưu tiên 1; chạy `Rule Engine` ở lớp kế tiếp cho công thức Secret / Boss Mutation / Gen kế thừa.
  * **Phương án B:** Chỉ thêm từng cặp cứng `(parentA, parentB)` mới vào bảng `breeding_recipes`, không xây Rule Engine theo Tag.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-02 — Chuẩn hóa Mô tả & Hiệu lực `catalyst_mutation` (`B-DISC-01`)
* **Bối cảnh thực tế:** `shared/items.ts` ghi *"mở khóa sinh sản hiếm & `+35%` tỉ lệ đột biến"*, nhưng `simulation.ts:L331` chạy `+20%` trúng công thức (`72% → 92%`) và `mutated: false`.
* **Phương án:**
  * **Phương án A:** Sửa mô tả Shop `shared/items.ts` về đúng `+20%` tỷ lệ công thức (giữ logic cũ).
  * **Phương án B (Khuyến nghị):** Giữ tỷ lệ công thức `88%–92%` (`< 100%`), đồng thời kích hoạt thật tính năng **`mutated` tăng tỷ lệ xuất hiện Gen Lặn/Passive hiếm lên gấp đôi (`8% → 16%` như mô phỏng `CASE 02`)** để khớp đúng tên gọi *Thuốc Đột Biến Huyền Bí*.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-03 — Giới hạn Số lượng Slot Gen Trên Mỗi Cá Thể (Chống Rối Chữ)
* **Bối cảnh thực tế:** `user_pigs` hiện có `0` cột di truyền. Nếu thêm quá nhiều lớp chỉ số, màn hình dọc mobile `390×844` sẽ ngập chữ.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Khóa chặt mỗi cá thể chỉ hiển thị tối đa **4 huy hiệu trực quan**: `1 IV Grade (C–SS)` + `1 Personality` + tối đa `1 Recessive Element` + tối đa `1 Inherited Passive / Bloodline Tag`.
  * **Phương án B:** Cho phép 1 cá thể tích lũy 3–4 Passive và 2–3 nguyên tố lặn cùng lúc.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-04 — Trần Xác suất `IV Grade SS <= 15%`
* **Bối cảnh thực tế:** Trong mô phỏng `CASE 03` / `CASE 04` / `CASE 05B`, khi dùng bố mẹ `IV S` + vật phẩm Boss, phân phối tự nhiên có thể đẩy `IV SS` lên cao nếu không khống chế.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Đặt trần lý thuyết cứng **`IV SS <= 15.00%`** dù dùng bố mẹ và vật phẩm tốt nhất (đã kiểm chứng bằng Monte Carlo `10K` cho tỷ lệ thực `15.22%`), giữ độ khan hiếm cho `IV SS`.
  * **Phương án B:** Không đặt trần `SS` (cho phép lên `30–40%` nếu cả 2 bố mẹ đều `SS`).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-05 — Cơ chế `Soft-Pity Cộng hưởng` Cho Secret/Rare Discovery
* **Bối cảnh thực tế:** Đáp ứng yêu cầu: không để thử mò hàng trăm lần, nhưng không biến kết quả thành chắc chắn `100%` sau số lần cố định nếu không có lý do.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Áp dụng **`P_k = min(72%, Base + 10% * số lần trượt liên tiếp)`** (đã mô phỏng `10.000` khám phá tại `CASE 04`: trung bình `2.825` lượt, `99.90%` trúng trong `≤ 8` lượt, `max = 10` lượt).
  * **Phương án B:** Dùng Pity cứng `100%` sau đúng `N` lần thử (VD: lần 5 chắc chắn 100%).
  * **Phương án C:** Thuần ngẫu nhiên không có Pity.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-06 — Điều kiện Môi trường & Thời gian Thực Khi Lai
* **Bối cảnh thực tế:** Đáp ứng yêu cầu không để người chơi chờ thời tiết hay thời gian thực quá lâu.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Cấm khóa cứng bất kỳ công thức nào theo giờ thực (`night/sunset`) hay thời tiết (`snow`). Môi trường chỉ cộng **`Soft Bonus +10%–15%`** nếu tình cờ trùng, còn công thức luôn mở 24/7.
  * **Phương án B:** Cho phép 2–3 công thức bí mật khóa cứng theo giờ đêm hoặc thời tiết tuyết.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-07 — Nguồn Gốc Vật Phẩm Đột Biến (`Dragon Scale`, `Z3/Z4 Catalyst`, ...)
* **Bối cảnh thực tế:** Yêu cầu vật phẩm phải có nguồn gốc gameplay rõ ràng, không tạo vật phẩm chỉ để bán Shop.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** 100% vật phẩm đột biến mới chỉ nhận từ **Dungeon/Boss Drops**, **Chế biến nông sản/thủy sản Zone 3–4**, và **Guild Shop/Bounty Tuần**; giới hạn tồn kho chống tích trữ (`Stack Cap`). Tuyệt đối không bán độc quyền bằng Gem/Tiền thật.
  * **Phương án B:** Cho phép bán thêm 1 phần giới hạn trong Cash Shop / Gem Shop bên cạnh Dungeon.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-08 — Cơ chế `Bùa Khóa Gen` & Xử lý Tiêu hao Khi Trượt
* **Bối cảnh thực tế:** Người chơi sợ nhất việc dùng vật phẩm đắt đỏ nhưng trượt về bố/mẹ và mất sạch bùa.
* **Phương án:**
  * **Phương án A:** Dùng bùa là mất 100% ngay khi bấm lai dù ra loài gì.
  * **Phương án B (Khuyến nghị):** Nếu người chơi gắn *Bùa Khóa Gen* (`1` slot Passive hoặc `1` Gen Lặn) mà kết quả Fallback rơi về bố/mẹ, cá thể con Fallback **vẫn được giữ lại Gen đã khóa đó**, đảm bảo không bao giờ mất trắng.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-09 — Giải quyết Heo Trùng lặp: Kho Lưu Trữ `150–200` Chỗ & `Heritage Points`
* **Bối cảnh thực tế:** Chuồng 3D hiện giới hạn `20–40` chỗ; Breeding 2.0 cần chỗ giữ phôi IV/Gen nhưng không ép người chơi hy sinh/hợp nhất heo trùng.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Giữ nguyên quyền sở hữu từng cá thể: bổ sung **Kho Lưu Trữ Di Truyền (`Sanctuary Vault` `150–200` slot không render 3D)**, **Khóa Bảo Vệ (`Heart Lock`)**, **Slot Hỗ Trợ Nông Trại (`Farm Assist`)**, và tùy chọn tự nguyện **Thả Thảo Nguyên nhận `Heritage Points`** (không ép hy sinh).
  * **Phương án B:** Giữ nguyên tối đa `20–40` chỗ, buộc người chơi tự bán bớt hoặc hợp nhất heo trùng.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-10 — Lựa chọn Kịch bản Kinh tế Chống Lạm phát Vàng (`AUD-03`)
* **Bối cảnh thực tế:** Ở Kịch bản A hiện tại (`sellMult=1.0`), mô phỏng `10.000` lượt lai cho thấy Breeding in thêm **`2.236x`** lượng Vàng so với chi phí bỏ ra!
* **Phương án:**
  * **Phương án A (Kịch bản A):** Giữ nguyên phí & giá bán Vàng `100%` (rủi ro lạm phát nặng).
  * **Phương án B (Kịch bản B — Khuyến nghị):** Giảm giá bán Vàng heo sinh sản còn **`65%`** (khuyến khích đổi `Heritage Points` thay vì bán lấy Vàng) + thêm Phí Khóa Gen (`+600G`) / Nghi thức (`+1.500G`), đưa hệ số Vàng thực tế về **`0.70x`** (hút ròng `-30%` Vàng an toàn).
  * **Phương án C (Kịch bản C):** Áp phí nặng hơn & bán Vàng `50%` (`0.349x`).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-11 — Lộ trình UI Lũy tiến (`Lai Nhanh` vs `Phòng Thí Nghiệm Gen`)
* **Bối cảnh thực tế:** Để người chơi mới không choáng ngợp bởi Gen Lặn, Passive, Boss Item ngay 10 phút đầu.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Tách 2 Tab: từ Lv.1–3 chỉ mở **Tab Lai Nhanh** (`Basic Breeding` 1 chạm + huy hiệu `IV` đơn giản); từ Lv.4–5 trở lên tự động mở **Tab Phòng Thí Nghiệm Gen** (`Genetic`, `Secret Clues`, `Boss Catalysts`).
  * **Phương án B:** Mở toàn bộ tính năng Gen và Secret ngay từ Lv.1.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

### BDEC-12 — Điều kiện Tiên quyết Trước Khi Bắt đầu Lập trình Breeding 2.0
* **Bối cảnh thực tế:** Thiết kế Breeding 2.0 phụ thuộc vào danh mục `Clan`, `Element`, `Role` của `HDEX-001/002` và giải pháp chống lạm phát `AUD-03`.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Chỉ chuyển sang lập trình khi Chủ dự án đã phê duyệt đồng bộ **cả `DEC-01..12` (`HDEX`) và `BDEC-01..12` (`BREEDING-001`)**; triển khai theo trình tự an toàn: *Schema phụ `user_pig_genetics` + Kho Lưu Trữ → Basic & IV + Pity → Tag Engine + Manh mối → Boss Catalysts cùng Stage 4 Dungeon*.
  * **Phương án B:** Triển khai ngay cơ chế IV & Soft-Pity độc lập trước khi chốt `HDEX`.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

> **GHI CHÚ DỪNG (`READ-ONLY`):** Toàn bộ `12` quyết định `BDEC-01` → `BDEC-12` đang giữ nguyên trạng thái **`PENDING`**. Đội ngũ Agent dừng hoàn toàn ở giai đoạn thiết kế & mô phỏng và chờ phê duyệt chính thức từ Chủ dự án.
