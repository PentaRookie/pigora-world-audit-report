# PIGORA WORLD — CREATURE SYSTEM 3.0: HỆ THỐNG KỸ NĂNG (`SKILL SYSTEM` — HỆ THỐNG C)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống C (`10 Kỹ năng × 5 Cấp = 50 Cấp Kỹ năng`)  
**Chế độ:** `READ-ONLY / DESIGN ONLY`

---

## 1. Danh mục 10 Kỹ năng Cơ bản × 5 Cấp độ (`50 Cấp Toàn Hệ Thống`)

| # | Kỹ năng | Huyết tộc Gắn kết *(Ưu đãi)* | Vai trò Chiến thuật | Tiến triển theo 5 Cấp (`Lv.1 → Lv.5`) — Không chỉ tăng sát thương thô |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`Fireball`** | `Fire` / `Dragon` | Burst DPS Đơn/Nhóm | `Lv.1`: Đánh lửa đơn · `Lv.2`: Gây Bỏng nhẹ · `Lv.3`: Nổ lan 2 mục tiêu · `Lv.4`: Xuyên 15% Giáp · `Lv.5`: Bùng nổ Thiêu Đốt khi địch đang có Giáp |
| **2** | **`Water Magic`** | `Water` | Control / AoE Thủy | `Lv.1`: Sóng nước đơn · `Lv.2`: Xóa 1 buff địch · `Lv.3`: Giảm tốc 2 mục tiêu · `Lv.4`: Sóng lan 3 mục tiêu · `Lv.5`: Gây Ẩm Ướt tăng sát thương Lôi/Băng |
| **3** | **`Earthquake`** | `Earth` | Frontline Stun / Phá đội | `Lv.1`: Rung chấn hàng trước · `Lv.2`: Phá 15% Giáp · `Lv.3`: Tỷ lệ Choáng 20% · `Lv.4`: Đánh toàn sân nhẹ · `Lv.5`: Tăng Choáng lên 35% lên mục tiêu nhiều Buff |
| **4** | **`Wind Blade`** | `Wind` | High-SPD Slash | `Lv.1`: Chém nhanh ưu tiên lượt · `Lv.2`: +10% Tốc · `Lv.3`: Bỏ qua né tránh · `Lv.4`: Đánh 2 nhát nếu nhanh hơn địch · `Lv.5`: Giảm cooldown chiêu khác |
| **5** | **`Healing`** | `Light` / `Water` / `Nature` | Healer Duy trì | `Lv.1`: Hồi HP 1 đồng đội · `Lv.2`: Hồi thêm theo % tối đa · `Lv.3`: Giải 1 hiệu ứng xấu · `Lv.4`: Hồi lan đồng đội yếu nhất · `Lv.5`: Tạo hồi phục kéo dài 2 lượt |
| **6** | **`Shield`** | `Earth` / `Light` | Tank Barrier | `Lv.1`: Tạo khiên cá nhân · `Lv.2`: Khiêu khích nhẹ · `Lv.3`: Chia 30% khiên sang đồng đội kế bên · `Lv.4`: Phản sát thương nhỏ · `Lv.5`: Miễn Choáng 1 lần |
| **7** | **`Teleport`** | `Wind` / `Dark` | Dodge / Reposition | `Lv.1`: Đổi chỗ tuyến trước/sau · `Lv.2`: +Né tránh 1 lượt · `Lv.3`: Tránh 1 kỹ năng AoE · `Lv.4`: Kèm phản công sau né · `Lv.5`: Cứu 1 đồng đội sắp gục lùi hàng sau |
| **8** | **`Poison`** | `Dark` | DoT / Anti-Heal | `Lv.1`: Độc rút máu 2 lượt · `Lv.2`: Giảm 25% Hồi máu địch · `Lv.3`: Độc cộng dồn 2 tầng · `Lv.4`: Giảm hồi máu 45% (khắc cứng Boss Healer) · `Lv.5`: Nổ độc khi địch dùng Heal |
| **9** | **`Enhancement`** | `Fire` / `Dragon` | Team Buffer | `Lv.1`: +ATK 1 đồng đội · `Lv.2`: +SPD nhẹ · `Lv.3`: +ATK 2 đồng đội · `Lv.4`: Tăng 15% Tỷ lệ kích hoạt hiệu ứng · `Lv.5`: Buff toàn đội 2 lượt |
| **10** | **`Summoning`** | `Nature` / `Dragon` | Companion Assist | `Lv.1`: Triệu hồi tiểu linh thú cắn nhẹ · `Lv.2`: Hút 1 đòn thay chủ · `Lv.3`: Tiểu linh thú kèm hiệu ứng hệ · `Lv.4`: Cộng hưởng đòn đánh theo chủ · `Lv.5`: Để lại buff khi linh thú tan biến |

---

## 2. Cơ chế Học, Mở khóa & Phát triển Kỹ năng (Mục 4.1)

*Không mặc định mọi cá thể đều học sẵn toàn bộ kỹ năng từ Lv.1:*
1. **Số Ô Kỹ năng Theo Phát triển Cá thể:** Khi mới nở, cá thể chỉ có **`1` Kỹ năng Khởi đầu** (theo Huyết tộc chính). Khi trưởng thành + Huấn luyện (`Baby → Teen → Adult → Mastery`), mở dần tối đa **`3` Ô Kỹ năng Active + `1` Ô Passive**.
2. **6 Con đường Phát triển Kỹ năng (`Lv.1 → Lv.5`):**
   - *Huấn luyện tại Trại Huấn Luyện* (tiêu tốn Gold + nông sản Z3).
   - *Thực chiến & Dùng Kỹ năng* (tích lũy Skill Mastery XP theo số trận).
   - *Hoàn thành Nhiệm vụ cá nhân của Cá thể* (VD: đỡ đòn 20 lần mở khóa `Shield Lv.3`).
   - *Sử dụng Sách Kỹ Năng (`Skill Tome`)* chế tạo hoặc rớt từ Dungeon.
   - *Kỹ năng Đặc biệt từ Boss/Sự kiện* (mở khóa nhánh biến thể hoặc lên mốc `Lv.5`).
3. **Vai trò của Huyết tộc — "Ưu đãi Mềm, Không Khóa Cứng Build":**
   - Nếu Huyết tộc của cá thể khớp với kỹ năng (`Fire >= 30%` học `Fireball`), chi phí nâng cấp giảm **`30%`** và hiệu ứng phụ kích hoạt dễ hơn.
   - **Không khóa cứng:** Một cá thể mang Huyết tộc `Earth` **vẫn có thể học `Healing` hoặc `Teleport`** thông qua *Sách Kỹ Năng* để tạo các build bất ngờ (VD: *Heo Đất Chuyên Né & Hồi Máu*), chỉ tốn thêm chút tài nguyên rèn luyện.

---

## 3. Cơ chế Chống Power Creep & Tương khắc Chiến thuật (Mục 4.2)

Tách sức mạnh thực chiến thành **5 trục độc lập**, đảm bảo kỹ năng `Lv.5` không mặc định đè bẹp mọi kỹ năng `Lv.1–2` trong mọi tình huống:

1. **Cấp Kỹ năng (`Lv.1 → Lv.5`):** Mở khóa **tiện ích chiến thuật & điều kiện phản công** (giải độc, phá khiên, cấm hồi máu) chứ không nhân sát thương lên gấp 5 lần! Một kỹ năng `Lv.5` chỉ mạnh hơn `Lv.1` khoảng `1.35x` về số thô nhưng có hiệu ứng phụ sắc bén hơn.
2. **Chi phí Năng lượng / Cooldown (`Mana & Turn CD`):** Kỹ năng cấp cao hoặc kỹ năng uy lực lớn (`Earthquake Lv.5`, `Summoning Lv.5`) tốn nhiều Mana/Cooldown dài (`3–4 lượt`), trong khi `Wind Blade Lv.2` hay `Shield Lv.1` **dùng liên tục mỗi lượt** với chi phí rẻ — giữ giá trị không thể thay thế cho kỹ năng cấp thấp ở trận đánh nhanh.
3. **Tương khắc Vai trò (Rock-Paper-Scissors Chiến thuật):**
   - `Poison` khắc cứng đội hình dùng `Healing` nặng (cấm hồi máu).
   - `Water Magic Lv.2` xóa sạch buff của `Enhancement`.
   - `Teleport` né được đòn `Earthquake` tốn nhiều cooldown của địch.
4. **Sức mạnh Cơ bản (`IV` & Cấp Trưởng Thành):** Quyết định nền HP/ATK/DEF.
5. **Huyết tộc + Trang bị + Kinh nghiệm Huấn luyện (`Bond`):** Quyết định độ tương thích nguyên tố và độ nhuần nhuyễn của riêng cá thể đó.
