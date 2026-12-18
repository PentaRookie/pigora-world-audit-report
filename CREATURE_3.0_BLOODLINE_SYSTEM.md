# PIGORA WORLD — CREATURE SYSTEM 3.0: HỆ THỐNG HUYẾT TỘC (`BLOODLINE SYSTEM` — HỆ THỐNG B)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống B (`Bloodline`)  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE ONLY`

---

## 1. Bảng 8 Hệ thống Huyết tộc Ban đầu (`Initial 8 Bloodlines`)

Mỗi Huyết tộc đại diện cho dòng chảy năng lượng bẩm sinh bên trong cá thể, độc lập hoàn toàn với việc sinh vật đó trông giống Heo, Rồng, Thỏ hay Thiên Sứ:

| # | Huyết tộc | Màu đặc trưng (`Pedestal/VFX`) | Hiệu ứng Hình ảnh (`VFX`) | Đặc tính Gameplay | Nhóm Kỹ năng Phù hợp | Tương tác Huyết tộc khác | Vật phẩm Liên quan & Điều kiện Biến đổi |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **`Earth` (Đất)** | `#c98b4b` *(Nâu hổ phách)* | Bụi đá & Khiên thạch bảo vệ | Kháng Choáng, tăng Giáp tuyến đầu & giữ ổn định sản lượng nông trại | `Earthquake`, `Shield` | Cộng hưởng `Fire` (Nham thạch), `Nature` (Rừng rậm) | *Đá Hổ Phách* — mở nhánh *Ancient Stone Form* *(định hướng)* |
| **2** | **`Water` (Nước)** | `#3ca9f0` *(Xanh biển sâu)* | Gợn sóng nước & giọt sương | Hồi phục theo lượt, thanh tẩy Thiêu Đốt | `Water Magic`, `Healing` | Cộng hưởng `Nature`, `Wind` (Bão biển); khắc `Fire` | *Ngọc Biển* — tăng tốc sản xuất Zone 4 Aqua |
| **3** | **`Fire` (Lửa)** | `#f05a36` *(Đỏ cam rực)* | Hạt lửa lơ lửng (`ember_aura`) | Sát thương bùng nổ, gây Thiêu Đốt (`Burn`) | `Fireball`, `Enhancement` | Cộng hưởng `Dragon` (Long Hỏa), `Wind` (Lửa lan); yếu trước `Water` | *Trái Tim Rồng Lửa* — mở khóa hiệu ứng Hỏa Diệm |
| **4** | **`Wind` (Gió)** | `#6ce0b8` *(Xanh ngọc gió)* | Vòng xoáy khí (`zephyr_swirl`) | Đánh trước (`+SPD`), tăng Né tránh & di chuyển nhanh | `Wind Blade`, `Teleport` | Cộng hưởng `Fire`, `Light` | *Lông Vũ Phong Thần* — giảm Cooldown kỹ năng |
| **5** | **`Light` (Ánh sáng)** | `#ffe26a` *(Vàng rực rỡ)* | Hào quang thánh (`radiant_halo`) | Hồi sinh/Thanh tẩy hiệu ứng xấu, Buff đồng đội | `Healing`, `Shield` | Đối trọng `Dark`; kết hợp `Dragon` mở **`Infinity Form`** *(định hướng)* | *Thánh Ấn Ánh Sáng* — tăng tỷ lệ thuần khiết |
| **6** | **`Dark` (Bóng tối)** | `#8b4ce6` *(Tím huyền bí)* | Sương tím đêm (`shadow_mist`) | Gây Độc / Nguyền rủa cấm hồi máu, Sát thương chí mạng | `Poison`, `Teleport` | Đối trọng `Light`; kết hợp `Fire` (Địa Ngục Hỏa) | *Tinh Thể Hư Không* — kích hoạt hiệu ứng bóng đêm |
| **7** | **`Nature` (Tự nhiên)** | `#5ec962` *(Xanh lục diệp)* | Cánh hoa / Lá bay (`leaf_bloom`) | Hồi phục bền bỉ & triệu hồi trợ chiến | `Healing`, `Summoning` | Cộng hưởng `Water`, `Earth` | *Hạt Giống Cổ Thụ* — tăng sản lượng Zone 3 Crop |
| **8** | **`Dragon` (Rồng)** | `#f5b82e` *(Vàng kim vương giả)* | Ấn Long Tộc (`dragon_crest`) | Khuếch đại toàn bộ kỹ năng, dẫn đường vào **Forms cấp cao** | `Fireball`, `Enhancement`, `Summoning` | Cộng hưởng mọi hệ tự nhiên; kết hợp `Light`/`Fire` mở **`Dragon Form`** | *Dragon Scale* (Boss Hang Rồng) — mở khóa `Dragon Form` |

---

## 2. Nguyên tắc Bắt buộc: Huyết tộc Độc lập Tuyệt đối với Ngoại hình (Mục 3.1)

Để người chơi không bị đóng khung ("Thân Rồng bắt buộc là Dragon Bloodline"), kiến trúc lưu tách rời hai trường:
- `bodyParts` quyết định **trông như thế nào**.
- `bloodlines` quyết định **dòng máu chảy bên trong là gì**.

Trong Prototype (`creatures_24.json`) đã tạo và kiểm chứng thực tế 4 trường hợp chứng minh:
- **`CR-003` (`Heo Nông Dân Long Huyết`):** `10/10` ngoại hình Heo Nông Dân (`Common`), nhưng huyết tộc là **`Dragon 80% · Earth 20%`**.
- **`CR-012` (`Thỏ Ngọc Hắc Ám`):** Ngoại hình Thỏ trắng dễ thương (`head_rabbit`, `ears_rabbit`, `body_rabbit`), nhưng huyết tộc là **`Dark 80% · Nature 20%`**.
- **`CR-013` (`Ngọc Long Thủy Triều`):** Ngoại hình Rồng xanh biển, nhưng huyết tộc là **`Water 85% · Dragon 15%`**.
- **`CR-014` (`Thiên Sứ Lửa Đỏ`):** Ngoại hình Thiên Sứ có hào quang, nhưng huyết tộc là **`Fire 75% · Light 25%`**.

---

## 3. Công thức Xác suất Kế thừa Huyết tộc (Đơn giản, Chuẩn hóa `100%`, Không Cồng kềnh)

Thay vì hàng chục bảng phân tử phức tạp, sử dụng **Công thức Pha trộn Có Ngưỡng Cắt (`Normalized Weighted Mix`)**:

1. **Bước 1 — Lấy trung bình cộng Bố & Mẹ:** Với mỗi huyết tộc $b$:
   $$W_b = 0.5 \cdot B_A(b) + 0.5 \cdot B_B(b)$$
   *(Ví dụ: Bố `100% Fire`, Mẹ `100% Dragon` → khởi đầu $W_{\text{Fire}} = 50, W_{\text{Dragon}} = 50$).*
2. **Bước 2 — Dao động tự nhiên (`Genetic Drift`) & Tác động Vật phẩm:**
   - Cộng dao động ngẫu nhiên trong khoảng `[-8%, +8%]` cho mỗi huyết tộc hiện diện (tạo ra `60% Fire / 40% Dragon` như ví dụ Mục 3.2, hoặc `52% / 48%`).
   - Nếu gắn **Vật phẩm Huyết tộc** (VD: *Dragon Scale*), cộng `+15` điểm trọng số vào huyết tộc tương ứng trước khi chuẩn hóa.
3. **Bước 3 — Giới hạn tối đa & Chuẩn hóa về `100.00%`:**
   - **Tối đa `3` Huyết tộc trên 1 cá thể** (chọn 3 tỷ lệ cao nhất).
   - **Ngưỡng cắt loãng `< 10%`:** Mọi huyết tộc bị rớt xuống dưới **`10%`** sẽ tự động bị loại bỏ (trừ huyết tộc đứng #1) để tránh cá thể mang danh sách 8 hệ mỗi thứ `2%` vô nghĩa.
   - **Chuẩn hóa bắt buộc:** Chia phần còn lại cho tổng sao cho $\sum B_{\text{con}}(b) = 100\%$ chính xác từng đơn vị.

### 3.1. Vai trò của Huyết tộc Phụ & Truyền qua Nhiều Thế hệ
- **Huyết tộc Chính (tỷ lệ cao nhất):** Mở khóa nhóm kỹ năng ưu tiên (giảm chi phí học/nâng cấp) + quyết định màu Vòng Hào Quang bệ đứng.
- **Huyết tộc Phụ (`>= 15%`):**
  1. Cho phép cá thể **học thêm kỹ năng thuộc Huyết tộc phụ** mà không bị phạt tốc độ luyện.
  2. Kích hoạt điều kiện mở khóa **Form lai** (VD: cần đồng thời `Dragon >= 30%` và `Light >= 25%` để mở `Infinity Form`).
  3. **Truyền qua nhiều thế hệ:** Một cá thể `F1` mang `40% Dragon` khi lai tiếp với `Dark` ở `F2` vẫn truyền `~20% Dragon` xuống `F2`, và nếu `F2` lai lại với dòng có `Dragon` hoặc dùng *Dragon Scale* ở `F3/F4` (`CR-011` trong Prototype), Long Huyết sẽ **trỗi dậy ngược lên >50%**!

### 3.2. Chuỗi Truyền Huyết tộc Thực tế Từ Prototype (`creatures_24.json`)
- **Gen 0:** `CR-001` (`Fire 100%`) × `CR-002` (`Dragon 100%`)
- **Gen 1 (`CR-006`):** **`Fire 60% · Dragon 40%`** *(Tổng = `100%`)*
- **Gen 2 (`CR-009` = `CR-006 × CR-004 [Dark 70% / Wind 30%]`):** Truyền giữ lại **`Dark 38% · Fire 32% · Dragon 30%`** *(Wind bị pha loãng `< 10%` tự động cắt gọn, tổng = `100%`)*
- **Gen 3 (`CR-010` = `CR-009 × CR-005 [Water 85% / Light 15%]`):** **`Water 45% · Fire 28% · Dark 27%`**
- **Gen 4 (`CR-011` = `CR-010 × CR-001` + Bonus `Dragon`):** Long Huyết hồi sinh đạt **`Fire 59% · Dragon 21% · Water 20%`** *(Tổng = `100%`)*!
