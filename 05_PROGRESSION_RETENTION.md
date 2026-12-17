# 05. HỆ THỐNG TIẾN TRÌNH VÀ GIỮ CHÂN NGƯỜI CHƠI (PROGRESSION & RETENTION)

---

## 1. Các Trục Tiến trình Hiện tại

| Trục tiến trình | Cơ chế trong mã nguồn (`shared/`, `server/src/`) | Trạng thái | Giá trị gameplay thực tế |
| :--- | :--- | :--- | :--- |
| **1. Cấp độ người chơi (Level 1 → 50)** | `awardXp()` (`server/src/simulation.ts:168`): cần `level * 100` XP để lên cấp tiếp theo (từ Lv.1→2 cần `100 XP`, Lv.49→50 cần `4.900 XP`; tổng cộng `122.500 XP` để đạt Lv.50). Mỗi lần lên cấp thưởng `100 + level * 20` Vàng và `+3` Kim Cương. | `Đã hoàn thành và đang hoạt động` | **Rất yếu:** Level chỉ là con số thể hiện thâm niên & mở rộng dung lượng Hũ Heo Đất (`+50G` mỗi 5 cấp theo `getPiggyBankCapacityForLevel`), **không mở khóa khu vực mới, công thức mới hay tính năng mới**. |
| **2. Sức chứa Chuồng & Trạm 3D** | Mở rộng Chuồng từ `8 → 20` chỗ (`+2` từ Helper Pass = `22`). Nâng 3 Trạm Chuồng (Máng Ăn, Bồn Tắm, Ổ Ấp) từ Lv.1 → Lv.5 (`-5%/cấp`). Wave 219 bổ sung tiến hóa 3D 3 mốc (`Lv.1 / Lv.3 / Lv.5`). | `Đã hoàn thành và đang hoạt động` *(Tiến hóa 3 bậc ở Wave 219 Uncommitted)* | **Trung bình:** Tạo động lực tiêu Vàng ban đầu, nhưng mốc `5%` mỗi cấp hơi nhỏ nên khó cảm nhận rõ nếu không nhìn hình thái 3D. |
| **3. Sổ Tay Sưu Tầm (`HeoDex` 66 loài)** | Bảng `user_collection` lưu `first_discovered_at` và `count_owned_total`. Mở khóa loài mới lần đầu thưởng `3–50 Gems` + mở khóa Thành tựu (`10/20/32` loài) + Danh hiệu `Bậc Thầy Pigora`. | `Đã hoàn thành và đang hoạt động` | **Mạnh nhất game:** Đây là xương sống giữ chân cốt lõi hiện tại. |
| **4. Danh hiệu & Thời trang (`7` Titles)** | `shared/fashion.ts`: Tân Thủ, Đầu Bếp Tận Tâm, Nhà Di Truyền Học Heo, Bậc Thầy Pigora, Tri Kỷ Nông Trại, Nhà Tạo Mẫu Chibi, Ngôi Sao Sàn Diễn. Trang bị hiển thị cạnh tên người chơi. | `Đã hoàn thành và đang hoạt động` | Tốt cho khoe thành tích xã hội, nhưng số lượng 7 danh hiệu còn hơi ít cho game 66 loài. |
| **5. Thánh Địa Sưu Tầm (Zone 5)** | `shared/sanctuary.ts`: 4 bục theo ngưỡng hiếm tăng dần (`Epic → Legendary → Mythic → Celestial`), đặt heo vào để nhận Vàng/XP/Gem mỗi 4 giờ. | `Đã hoàn thành và đang hoạt động` | Tốt về ý tưởng trưng bày, nhưng hiện tại chỉ thao tác qua Modal, chưa thấy bục trưng bày tương tác động trên map 3D. |
| **6. Nâng cấp cá thể Heo (Sao / Đột phá / Gen / Kỹ năng)** | Không có hệ thống nâng sao, level riêng cho từng bé heo, hay lai tạo gen chỉ số ẩn. | `Chưa triển khai` (`NOT IMPLEMENTED`) | Thiếu chiều sâu cho người chơi thích nuôi gắn bó 1 bé heo "tủ" thay vì đẻ xong bán. |

---

## 2. Các Cơ chế Giữ chân (Retention Mechanics)

| Cơ chế | Chi tiết vận hành (`shared/retention.ts`, `shared/liveops.ts`, `shared/events.ts`) | Đánh giá sức hút |
| :--- | :--- | :--- |
| **Điểm danh 7 ngày (`CheckinModal`)** | Chu kỳ 7 ngày lặp lại (`cycleCount`, `streakBroken` nếu bỏ ngày). Ngày 7 thưởng `25 Gems + Thuốc Đột Biến + 2 Tiệc Trái Cây + 1 Heo Hiếm` (hoặc `+20 Gems` nếu chuồng đầy). Reset `00:00 UTC+7`. | **Khá tốt** — phần thưởng Ngày 7 là động lực D7 rõ rệt. |
| **Nhiệm vụ Ngày (`DailyQuestModal`)** | 5 nhiệm vụ cố định mỗi ngày + 2 rương mốc (3/5 và 5/5). | **Ổn định** nhưng danh sách 5 nhiệm vụ cố định lặp lại giống hệt nhau mỗi ngày dễ gây chán sau tuần đầu. |
| **Piggy Pass Mùa 1 (28 ngày, 25 bậc)** | Track Free & VIP, XP từ điểm danh/daily/weekly/nựng/lai/hàng xóm. Bậc 25 VIP tặng loài độc quyền `Heo Nữ Hoàng Trân Châu Vàng`. | **Tốt** — tạo mục tiêu 4 tuần rõ ràng. |
| **Breeding Bounty (Hằng tuần)** | Mỗi tuần (reset Thứ Hai `00:00 UTC+7`) chọn 3 loài mục tiêu (Standard, Epic, Legendary) — ai lai ra đúng loài tuần đó được thưởng lớn (`120/260/500G` + `8/18/35 Gems`). | **Rất hay** — buộc người chơi dùng lại cây công thức cũ thay vì chỉ đẻ 1 cặp Celestial để bán. |
| **Event Mùa (`EventModal`)** | `Lễ Hội Trăng Rằm & Tết Sum Vầy`, cày token cap `30/ngày`, đổi 2 loài hiếm + đồ trang trí + Global Co-op 3 mốc. | **Tốt nhưng tĩnh** — chỉ mới có 1 event cứng trong code, hết phần thưởng là dừng. |
| **Hũ Heo Đất (`PiggyBank`)** | Tích vàng mỗi lần cho ăn (`5G`), tắm (`5G`), nựng (`2G`/`4G`), lai (`15G`). Đập đầy bình thưởng thêm `+15%`. | **Khá tốt** — tạo cảm giác "làm việc nhỏ cũng có tiền bỏ ống". |
| **Comeback Bonus / Push Notification / Streak Shield** | Không có thưởng chào mừng quay lại sau `3/7/14` ngày nghỉ (`Comeback Reward`); không có Push Notification nhắc trứng nở/heo đói trên Web/Capacitor; không có khiên bảo vệ chuỗi điểm danh. | `Chưa triển khai` (`NOT IMPLEMENTED`) |

---

## 3. Đánh giá Trung thực Lý do Quay lại (D1 / D7 / D30)

- **D1 (Ngày 1 → Ngày 2):**
  - *Động lực:* Hoàn thành 12 bước Onboarding, nhận quà Điểm danh Ngày 2, ấp nốt quả trứng Rare/Epic đầu tiên, khám phá Gacha miễn phí và Crop/Aqua.
  - *Rủi ro rớt D1:* Quá nhiều Modal ngay từ phút đầu, thiếu hướng dẫn chỉ tay tương tác, 10 phút đầu ở `c23285d` nhịp chậm và âm thanh synth đơn điệu.
- **D7 (Ngày 7):**
  - *Động lực:* Chạm mốc Điểm danh Ngày 7 nhận heo hiếm; hoàn thành Weekly Bounty & Guild Weekly Chest; sưu tầm khoảng 20–30/66 loài.
  - *Rủi ro rớt D7:* Các hoạt động hằng ngày (5 Daily Quests + Z3/Z4 bấm trong Modal) lặp y hệt nhau; không có cốt truyện, sự kiện bất ngờ hay nhiệm vụ chuỗi dài theo cốt truyện từng vùng đất.
- **D30 (Ngày 30+):**
  - *Động lực:* Hoàn tất 66/66 loài HeoDex, chạm Tier 25 Piggy Pass, giữ hạng Fashion Show / Guild Leaderboard.
  - *Rủi ro rớt D30 (Rất cao):* Khi đã gần đủ 66/66 loài và nâng xong chuồng/trạm, Vàng thừa không còn chỗ tiêu, Level 50 không mở thêm gameplay mới, Crop/Aqua vẫn tách rời khỏi hệ thống chuồng nuôi theo chuỗi giá trị. Người chơi hầu như **hết việc để làm**.
