# 12. PHÂN TÍCH TRẢI NGHIỆM NGƯỜI CHƠI (SIMULATED PLAYER EXPERIENCE ANALYSIS)

> ⚠️ **TUYÊN BỐ MINH BẠCH (SIMULATED EVALUATION):**  
> Tài liệu này là **đánh giá giả lập (Simulated Persona Analysis)** dựa trên phân tích mã nguồn (`c23285d` + Wave 219 Uncommitted), số liệu cân bằng kinh tế (`shared/*.ts`, `server/src/simulation.ts`), ảnh chụp giao diện thực tế và nhận xét playtest nội bộ của Chủ dự án.  
> **KHÔNG phải dữ liệu khảo sát người chơi thực tế trên production** (dữ liệu hành vi người chơi thật quy mô lớn hiện có trạng thái **`UNKNOWN`**).

---

## 1. Nhóm 1: Người chơi Mới (0–30 Phút Đầu Tiên)

- **Ấn tượng ban đầu:**
  - *Điểm cộng:* Rất thiện cảm với khung cảnh nông trại 3D Concept A ấm áp (nhà gỗ kem – mái sage, hoa lá rung nhẹ, bầu trời golden-hour), 3 chú heo chibi tròn trịa chuyển động mượt `60 FPS` và màn hình loading mới.
  - *Điểm trừ:* Vừa vào game trên điện thoại dọc (`390x844`) thấy khá nhiều nút, badge số và bảng nhiệm vụ tân thủ cùng lúc; âm thanh mặc định kiểu synth thiếu tiếng nhạc nền ấm áp thư giãn.
- **Mức độ dễ hiểu / khó hiểu:**
  - Thao tác chạm trực tiếp vào heo để nựng (Combo 5x Fever) rất trực giác.
  - Tuy nhiên, nếu chưa bấm mở `QuickGuideModal`, người mới dễ **bối rối giữa các nút ở Inspector** (icon DNA Sinh Sản chưa tự nói lên chức năng; từng có phản hồi nhầm nút Bán lấy Vàng với nút Thu Quà) và không biết phải bấm vào đâu tiếp theo ngoài danh sách chữ trong `OnboardingWidget`.
- **Hoạt động hấp dẫn nhất:**
  - Bấm nựng liên tiếp bật **Petting Fever** thấy tim và vàng bay; cho heo ăn lớn vọt lên trưởng thành và **lai tạo ra bé heo mới đầu tiên** (`heo_panda` hoặc `heo_matcha`) kèm pháo hoa & mở ô Sổ Tay HeoDex.
  - *(Ở Wave 219 Uncommitted):* Táo Vàng 3D bất ngờ mọc giữa đồng cỏ để chạm nhặt giúp tay chân luôn bận rộn trong 10 phút đầu.
- **Thời điểm bắt đầu thấy nhàm chán:**
  - Khoảng **phút thứ 8–12** (đặc biệt rõ ở baseline `c23285d` nơi heo mới vào có chỉ số Đói/Sạch `~85–90`): sau khi cho ăn/tắm vài cái, chơi hết 3 ván Hứng Táo và đặt 1 quả trứng vào Ổ Ấp chờ vài phút, người chơi không còn hoạt động 3D trực tiếp nào để làm ngay trên đồng cỏ mà bị đẩy vào mở các Modal tĩnh.
- **Lý do ở lại hoặc rời bỏ:**
  - *Ở lại:* Muốn xem quả trứng đầu tiên nở ra con gì, tò mò các giống heo cosplay đẹp ở chuồng `GM • Gamemaster` (Thanh Long Hoàng Kim hóa rồng!).
  - *Rời bỏ:* Ngợp chữ & Modal trong 5 phút đầu, âm thanh nhàm tai, hoặc hụt hứng vì không có tutorial chỉ tay trực tiếp dẫn vào tính năng lai tạo.

---

## 2. Nhóm 2: Người chơi Thường xuyên (Ngày 3–14)

- **Ấn tượng giai đoạn này:**
  - Bắt đầu hiểu rõ cây công thức 60 loài, biết dùng `Thuốc Đột Biến` (`400G`) và tận dụng **3 lượt Lai Ké mỗi ngày** tại chuồng người chơi khác hoặc showroom `GM` để nhảy cóc sang dòng Epic / Legendary mà không cần tự nuôi đủ cả hai bố mẹ.
- **Mức độ dễ hiểu / khó hiểu:**
  - Nắm rõ quy trình Chuồng ↔ Ổ Ấp ↔ Bounty Tuần ↔ Daily Quests.
  - Đôi khi vẫn nhầm lẫn giữa **3 nơi mua/nâng cấp khác nhau** (Shop Chuồng `ShopModal` vs Cửa Hàng Nạp `StoreModal` vs Gacha Đổi Token `GachaModal`) và giữa `Heo Quản Gia` với `Helper Pass` (hai gói trợ giúp chồng chéo chức năng tự động chăm/thu gom).
- **Hoạt động hấp dẫn nhất:**
  - Canh săn đúng 3 loài trong **Breeding Bounty Tuần** để ăn thưởng lớn Kim Cương.
  - Mở khóa dần các loài Epic/Legendary có phụ kiện – hào quang 3D đẹp mắt, thay khung cảnh (`Sakura`, `Đêm Sao`, `Tết`) và gửi bé heo cưng đi thi **Fashion Show**.
- **Thời điểm bắt đầu thấy nhàm chán:**
  - Từ **Ngày 7–10 trở đi**:
    - 5 Nhiệm vụ Ngày lặp lại đúng 5 việc y hệt mỗi ngày.
    - Zone 3 Trồng trọt & Zone 4 Thủy sản mang lại Vàng và nguyên liệu chăm heo rất đều, nhưng **phải mở Modal bấm trồng/tưới/thu như bảng tính Excel**, cây cá không hiện động trên 3D nên mất dần cảm giác hào hứng khám phá vùng đất mới.
    - Nâng cấp 3 Trạm Chuồng ở bản `c23285d` tốn hàng nghìn Vàng nhưng không thấy thay đổi hình dáng đáng kể (điểm này đã được cải thiện trong Wave 219 Uncommitted).
- **Lý do ở lại hoặc rời bỏ:**
  - *Ở lại:* Mục tiêu hoàn thành bộ sưu tập `66` loài HeoDex, chạm mốc Ngày 7 Điểm danh, hoàn thành Piggy Pass 25 bậc.
  - *Rời bỏ:* Cảm giác vòng lặp "vào bấm Modal Crop/Aqua → bấm Lai → đóng app chờ trứng 45–75 phút" trở nên máy móc; Bang hội không có chat nên chơi cảm giác cô độc dù có bảng xếp hạng.

---

## 3. Nhóm 3: Người chơi Lâu năm / Collector (Ngày 30+)

- **Ấn tượng giai đoạn này:**
  - Đã sở hữu từ `50–66/66` loài HeoDex, có trong chuồng hàng loạt heo **Mythic & Celestial** (bao gồm **Thanh Long Hoàng Kim V5.2** hóa rồng mỗi chu kỳ), mở tối đa `20–22` ô chuồng và nâng hết 3 Trạm Chuồng lên `Lv.5`.
- **Mức độ dễ hiểu / khó hiểu:**
  - Hiểu toàn bộ hệ thống không còn vướng mắc, nhưng nhận ra ngay **sự đứt gãy về cân bằng kinh tế** và trần phát triển.
- **Hoạt động hấp dẫn nhất:**
  - Ngắm dàn heo Mythic/Celestial diễu hành trên đồng cỏ 3D, phối phụ kiện/hào quang chụp ảnh PhotoBooth, săn nốt 1–2 loài sự kiện/Gacha còn thiếu và giữ vị trí trong Thánh Địa Zone 5.
- **Thời điểm bắt đầu thấy nhàm chán (CỰC RÕ RỆT):**
  - Ngay sau khi chạm mốc **66/66 loài** hoặc đạt **Level 30–50**:
    - Trong túi có hàng chục nghìn **Vàng không còn gì để mua** (vì tổng sink cố định toàn game chỉ `~54.100G`).
    - Kim Cương miễn phí từ lai hiếm (`100 Gems/ngày`) + Sanctuary + Share tích lũy dư dả nhưng không có món Endgame mới để tiêu.
    - Zone 6 (`h15_z6_unlock_gate`) vẫn khóa cứng chưa có nội dung.
    - Không có Chợ giao dịch P2P để giúp người mới hoặc buôn bán cá thể heo cân nặng kỷ lục (`900kg`).
- **Lý do ở lại hoặc rời bỏ:**
  - *Ở lại:* Thi Fashion Show tuần, góp quỹ Bang hội giữ hạng, chờ bản cập nhật lớn tiếp theo (Chế biến / Đa loài / Zone 6).
  - *Rời bỏ:* Hết mục tiêu sưu tầm và kinh tế bão hòa hoàn toàn (**Endgame Content Wall**).
