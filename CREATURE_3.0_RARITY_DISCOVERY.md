# PIGORA WORLD — CREATURE SYSTEM 3.0: ĐỘ HIẾM & KHÁM PHÁ (`RARITY & DISCOVERY` — HỆ THỐNG G)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống G (`7 Bậc Rarity & Tách Biệt Giá Trị`)  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE VALIDATED`

---

## 1. Nguyên tắc Tối thượng: Không Đánh Đồng Số Tổ Hợp với Độ Hiếm

Với `44` bộ phận ở prototype đã tạo ra `6×5×4×4×6×10×4×5×5×5 = 14.400.000` tổ hợp lý thuyết *(Errata từ `CREATURE-002`: đã đính chính lỗi đánh máy `144.000.000` cũ thành đúng `14.400.000`; đây là trần tổ hợp lý thuyết, không phải số lượng tổ hợp hợp lệ hoặc đã sinh thực tế)*. Nếu gọi mọi tổ hợp lạ là "Siêu Hiếm", độ hiếm sẽ mất toàn bộ giá trị. Vì vậy hệ thống **tách bạch tuyệt đối 4 khái niệm**:

| Khái niệm | Bản chất & Cách Xác Định | Có tự động quyết định thắng thua Combat không? |
| :--- | :--- | :---: |
| **1. Rarity của từng Bộ phận (`Part Rarity`)** | Độ quý hiếm nguồn gốc của riêng từng mảnh ngoại hình (`head_pig = Common`, `head_dragon = Epic`, `horns_halo = Celestial`). | **KHÔNG** (`0%` cộng trực tiếp chỉ số chiến đấu chỉ vì đeo đầu Rồng hay hào quang). |
| **2. Rarity của Cá thể (`Creature Rarity`)** | Phân loại tổng thể (`Common → Celestial`) dựa trên sự hội tụ của **nhiều bộ phận hiếm + điều kiện khám phá + Form đã thức tỉnh** (khớp hàm `classifyRarity()` trong `creature_engine.mjs`). | Chỉ mở khóa tính chất sưu tầm/thời gian ấp; chênh lệch chỉ số nền được nén chặt (`1.35x–1.55x`). |
| **3. Giá trị Sưu tầm (`Collectible Value`)** | Dựa trên tính độc bản: *Tổ hợp đẹp / Mốc Thế hệ (`Gen 5+`) / `Shiny` / Mở khóa lần đầu / Phả hệ thuần chủng*. Một con `Common` mang bộ phận `10/10` đồng bộ hoặc *Heo Hồng Shiny IV S* có giá trị sưu tầm rất cao. | Độc lập với sức mạnh Dungeon. |
| **4. Giá trị Gameplay (`Gameplay Value`)** | Dựa trên **Huyết tộc % + Kỹ năng (`Lv.1–5`) + Vai trò đội hình + `Bond` + Chỉ số `IV`**. | Đây mới là yếu tố quyết định thắng thua chiến thuật. |

---

## 2. Quy chuẩn 7 Bậc Phân Loại (`Common → Celestial`)

| Bậc Rarity | Tiêu chuẩn Phân loại Trong Hệ thống Modular 3.0 | Ví dụ Minh họa Từ Prototype (`creatures_24.json`) | Vai trò Không Thể Thay Thế |
| :--- | :--- | :--- | :--- |
| **`Common`** | Các bộ phận chuẩn phổ thông (`maxPartScore = 1`), không Form nâng cao | `CR-003` (`Heo Nông Dân Long Huyết`) | **Chi phí triển khai cực thấp, Cooldown nhanh nhất, Lò rèn Kỹ năng/Huyết tộc**, vẫn mang được `Dragon 80%`! |
| **`Uncommon`** | Có `>= 1` bộ phận bậc `Uncommon` (`ears_lion`, `tail_rabbit`, `coat_emerald`...) | Các biến thể đồng cỏ / thú cưng cơ bản | Bệ phóng trung gian dễ nuôi |
| **`Rare`** | Có `>= 1` bộ phận `Rare` (`head_rabbit`, `coat_white`, `spec_water_fins`...) | Các cá thể chủ đề Thỏ, Biển sơ cấp | Chủ lực đội hình tầm trung, giữ gen ẩn |
| **`Epic`** | Có `>= 1` bộ phận `Epic` (`head_dragon`, `body_dragon`, `coat_jade_scale`...) | `CR-015` (`Bạch Sư Đuôi Cáo`) | Bắt đầu xuất hiện kỹ năng & bộ phận chuyên biệt |
| **`Legendary`** | Có `>= 1` bộ phận `Legendary` kết hợp `>= 2` bộ phận cao cấp hoặc đa huyết tộc | `CR-006` (`Thanh Thiên Long Mẫu 2.2`), `CR-012`, `CR-013` | Cột mốc lai tạo lớn đầu tiên |
| **`Mythic`** | Đã mở khóa **`Dragon Form`** HOẶC sở hữu `>= 3` bộ phận bậc `Mythic+` | `CR-001`, `CR-004`, `CR-009` | Chủ lực kết hợp biến hình & đội hình đa hệ |
| **`Celestial`** | Đã mở khóa **`Infinity Form`** HOẶC đạt đỉnh hội tụ (`>= 4` bộ phận `Legendary+` có mảnh `Celestial` như `coat_aurora`/`horns_halo`) | `CR-014` (`Thiên Sứ Lửa Đỏ`), `CR-006` sau khi bật `Infinity Form` | Đỉnh cao sưu tầm & mở khóa hình thái đặc biệt |

---

## 3. Chứng minh Chống Vô Dụng Cho `Common` & Chống P2W Cho Bộ Phận Hiếm

1. **Một bộ phận hiếm KHÔNG tự động làm cá thể mạnh hơn:** Trong `creature_engine.mjs`, cá thể `CR-012` có bộ phận Thỏ nhưng mang **`Dark 80%`**; còn `CR-003` dù là **`Common` (`10/10` Pig)** vẫn giữ **`Dragon 80%`** và `IV` độc lập. Trong chiến đấu, `CR-003` được học kỹ năng Dragon (`Fireball`/`Enhancement`) và hưởng ưu đãi chi phí đội hình (`Team Cost Cap`), hoàn toàn không bị phế bỏ!
2. **Không khóa kỹ năng vào Rarity:** Mọi cá thể từ `Common` đến `Celestial` đều sử dụng chung hệ **10 Kỹ năng × 5 cấp** dựa trên Huyết tộc & Quá trình huấn luyện.
3. **Giá trị khám phá:** Mỗi tổ hợp bộ phận + Huyết tộc mới được khám phá lần đầu ghi nhận vào **Lịch sử Khám phá Thế giới** của người chơi, tạo động lực thử nghiệm bất tận mà không cần tạo P2W.
