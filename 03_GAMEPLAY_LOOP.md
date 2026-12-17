# 03. VÒNG LẶP GAMEPLAY (GAMEPLAY LOOP ANALYSIS)

> Tài liệu này phân tích vòng lặp thực tế dựa trên tốc độ tụt chỉ số, thời gian ấp/lớn, phần thưởng, và trải nghiệm đối chiếu trực tiếp từ mã nguồn (`server/src/simulation.ts`, `shared/retention.ts`, `shared/hatchery.ts`, `shared/crops.ts`, `shared/aqua.ts`) cũng như ghi nhận playtest 10 phút thực tế của Chủ dự án.

---

## 1. Sơ đồ Core Gameplay Loop & Meta Gameplay Loop

### 1.1. Core Gameplay Loop (Vòng lặp Phút–Giờ)

```mermaid
flowchart LR
  Enter["Vào Chuồng 3D<br/>(Tải 3–20 Heo + Quick Badges)"] --> Observe["Quan sát / Tương tác Chuồng<br/>(Heo Đói/Dơ, Quà Vàng, Táo Vàng 3D*)"]
  Observe --> Care["Cho Ăn / Tắm / Nựng 5x Fever<br/>(+Growth, +XP, +Hũ Heo Đất)"]
  Care --> SubLoops["Hoạt động xen kẽ (Chờ lớn/ấp)<br/>Crop (45s–10p) / Aqua (60s–12p)<br/>Mini-game Hứng Táo (30s) / Hàng xóm"]
  SubLoops --> Harvest["Thu Hoạch & Tích Lũy<br/>(Quà Cảm Ơn, Đập Hũ, Thu Nông Sản/Cá)"]
  Harvest --> Breed["Lai Tạo 2 Heo Trưởng Thành<br/>(Chọn công thức + Thuốc Đột Biến / Lai Ké)"]
  Breed --> Hatch["Ấp Trứng (8s – 2h)<br/>(Hoặc Nở Thẳng nếu tắt Incubate)"]
  Hatch --> Outcome{"Mở Loài Mới / Bán Heo?<br/>(Hoặc Nâng Chuồng/Trạm)"}
  Outcome -->|"Loài mới"| Dex["Ghi Sổ Tay HeoDex (+Gems) & Đặt Zone 5"]
  Outcome -->|"Trùng / Dư chỗ"| Sell["Bán Heo (+Vàng) / Mua Vật Phẩm"]
  Dex --> Enter
  Sell --> Enter
```
*\*Ghi chú: Táo Vàng 3D (`Lucky Drop`) đang nằm ở Wave 219 Uncommitted.*

### 1.2. Meta Gameplay Loop (Vòng lặp Ngày–Tháng)

```mermaid
flowchart TB
  Daily["Nhịp Hằng Ngày (UTC+7)<br/>Điểm danh 7 ngày + 5 Daily Quests + Event Cap + Share"] --> Weekly["Nhịp Hằng Tuần (Thứ Hai)<br/>Breeding Bounty (3 loài) + Piggy Pass Weekly<br/>Fashion Show Vote + Guild Weekly Chest + Vé Gacha 2.500G"]
  Weekly --> Season["Nhịp Mùa (28 Ngày)<br/>Piggy Pass 25 Bậc + Gacha Pity 10/50 + Event Lễ Hội"]
  Season --> Mastery["Mục tiêu Dài hạn (Endgame)<br/>Sưu tầm 66/66 Loài HeoDex<br/>Chuồng 20 ô + 3 Trạm Lv.5 + Crop 6 ô + Aqua 4 hồ<br/>4 Bục Sanctuary (Epic→Celestial) + Level 50"]
  Mastery --> Gap{"Khoảng trống Sau 66/66 Loài"}
  Gap -->|"Chưa có chuỗi chế biến/giao thương"| Churn["Nguy cơ Cạn Nội dung<br/>(Nếu không có Multi-Domain Farming 3D)"]
```

---

## 2. Phân tích Chi tiết theo 3 Khung Thời Gian

### 4.1. Một phiên chơi 5–15 phút

#### Người chơi vào game sẽ làm gì?
1. **Giây 0–30:** Đăng nhập/Guest → Load màn hình 3D Concept A → Tắt (hoặc nhận) Điểm danh ngày + xem OnboardingWidget.
2. **Phút 1–4 (Chăm sóc cơ bản):**
   - Trong baseline `c23285d`: 3 heo mới có `hunger ~85–88`, `hygiene ~82–90` → chưa cần cho ăn/tắm gấp! Người chơi nựng 5 lần lấy Petting Fever (`10s`), mở Hứng Táo chơi 1–2 ván (`30s/ván`), có thể thu vài đồng từ Hũ Heo Đất hoặc ghé thăm `GM`/hàng xóm.
   - Trong **Wave 219 (Uncommitted)**: 1 bé hơi đói (`52`) và 1 bé hơi bẩn (`40`), nên người chơi bấm thẳng bong bóng trên đầu heo để Cho Ăn / Tắm ngay, sau đó nhặt Táo Vàng 3D xuất hiện mỗi `20–38s`.
3. **Phút 4–8 (Vòng lặp phụ qua Modal):**
   - Mở `CropFarmModal` trồng 4 ô Cà Rốt (`45s` chín, tưới nước giảm `25%` còn ~`34s`) hoặc Bắp (`120s`), mở `AquaFarmModal` thả Cá Koi (`60s`).
   - Kiểm tra `Quests`, nhận thưởng `Onboarding`, mua thêm Cám/Sữa tắm ở `Shop`.
4. **Phút 8–15 (Đỉnh cao cảm xúc đầu phiên):**
   - Chờ heo Common/Uncommon lớn (`120s`–`240s`, hoặc dùng Cám/Thần dược) → Lai tạo 2 bé đầu tiên → Đón trứng hoặc heo con mới (`heo_panda`, `heo_matcha`, `heo_tieu_thu`...) → Mở khóa ô mới trong `HeoDex` (+Kim Cương) và nhận thưởng nhiệm vụ.

#### Phiên 5–15 phút có bao nhiêu hoạt động?
- **9 nhóm hành động khả dụng:** (1) Nựng + Fever, (2) Cho ăn/Tắm, (3) Nhặt Táo Vàng 3D *(Wave 219)* / Quà Cảm Ơn, (4) Đập Hũ Heo Đất, (5) Lai tạo & Ấp trứng, (6) Chơi Mini-game Hứng Táo (`3+2` lượt/ngày), (7) Trồng cây Z3 & Nuôi cá Z4 qua Modal, (8) Thăm hàng xóm & Lai Ké, (9) Tham gia Fashion Show / Gacha / Mua sắm.

#### Hoạt động nào tạo cảm giác vui vẻ?
- **Lai tạo ra loài mới (Aha! moment):** Chờ xem công thức ra bé heo cosplay mới + hiệu ứng ăn mừng `CelebrateBurst` + nhảy số HeoDex + thưởng Kim Cương.
- **Petting Fever 5 chạm & Chạm bong bóng trực tiếp trên heo 3D:** Phản hồi tức thì (tim bay, xoay đầu về phía camera, tiếng pop, vàng rơi vào hũ).
- **Ngắm thế giới 3D & Camera Tour các khu vực:** Đặc biệt xem Thanh Long Hoàng Kim V5.2 hóa rồng tại Celestial Realm hoặc phóng to xoay heo 3D.

#### Hoạt động nào nhàm chán hoặc gây khựng?
- **Chờ đợi "trắng" khi chưa có việc làm:** Tốc độ tụt chỉ số `8.5/giờ` (Đói) và `8.0/giờ` (Sạch) rất chậm (~2 lần chăm/ngày). Sau khi hết 3 lượt Hứng Táo và đang chờ trứng Epic/Legendary (20–45 phút) hay hồi chiêu sinh sản (8–30 phút), trong chuồng 3D **không có gì để làm** ngoài nhìn heo đi lại và bấm mở hàng loạt Modal.
- **Lạm phát thao tác Modal (Menu-hopping fatigue):** Muốn trồng cây phải mở `CropFarmModal`, nuôi cá mở `AquaFarmModal`, trưng bày mở `SanctuaryModal`, kiểm tra ấp trứng mở `HatcheryModal`, nhận quà mở `Onboarding` / `DailyQuest` / `PiggyPass` / `Event` / `Achievements` / `Mail`. Người chơi chơi một game 3D nhưng **70% thời gian phiên lại thao tác trên bảng UI 2D**.
- **Nhịp độ ban đầu ở `c23285d` bị phẳng:** Chủ dự án playtest 10 phút nhận xét *"nhịp độ game hơi chán"*: heo khởi đầu quá no/sạch, âm thanh synth mặc định đơn điệu, thiếu hướng dẫn trực quan dẫn tay ở các nút dễ nhầm (`Bán` vs `Nhận Quà`, icon `Sinh Sản`), nâng cấp trạm không thấy khác biệt rõ.

---

### 4.2. Một ngày chơi (Daily Loop)

- **Mục tiêu trong ngày của người chơi:**
  1. Điểm danh 1 lần (7-day streak).
  2. Hoàn thành **5 Nhiệm vụ Ngày** để mở đủ **Rương Bạc (3/5)** và **Rương Vàng (5/5)**: Cho ăn 3, Tắm 2, Nựng 5, Giúp hàng xóm 3, Sinh sản 1.
  3. Tiêu hết `3` lượt miễn phí (+`2` lượt QC nếu muốn) ở **Hứng Táo & Mochi**.
  4. Tận dụng **3 lượt Lai Ké** với hàng xóm & **10 tim + 5 cho ăn + 5 tắm hộ** ở chuồng bạn bè.
  5. Thu hoạch **Thánh Địa Zone 5 (mỗi 4 giờ)**, gom `30 Lồng Đèn/ngày` (sự kiện), thu `Quà Cảm Ơn` (đầy sau `12 giờ`), và cày **Trồng trọt / Thủy sản** (45s–12 phút/lứa).
  6. Chia sẻ 1 lần để nhận `10 Kim Cương + 50 Vàng`, và kiếm đủ `100 Kim Cương/ngày` từ cap lai hiếm (`BREED_GEM_DAILY_CAP`).

- **Số hoạt động lặp lại:** Khoảng **10–12 checklist hằng ngày**, tập trung theo 2 nhịp chính (sáng và tối ~12 tiếng khớp với `GIFT_MAX_HOURS = 12` và `OFFLINE_SIMULATION_CAP_SEC = 12h`), cộng thêm nhịp kiểm tra **4 tiếng/lần** nếu tối ưu Sanctuary & Eggs.
- **Phần thưởng đăng nhập:** Có (`CHECKIN_REWARDS` 7 ngày trong `shared/retention.ts`, ngày 7 tặng heo hiếm ngẫu nhiên).
- **Lý do quay lại nhiều lần trong ngày:**
  - *Mạnh:* Chờ trứng nở (`20p–2h`), chờ hồi chiêu sinh sản (`8p–30p`), chờ 4h thu Sanctuary, thu hoạch Crop/Aqua (`1–12p`), nhặt Quà Cảm Ơn sau `6–12h`.
  - *Yếu:* Thiếu sự kiện theo khung giờ cố định (Flash Order / Thương nhân ghé thăm theo giờ) hoặc đơn hàng phải giao đúng hạn nên không tạo cảm giác "cần vào ngay lúc 12h trưa".

---

### 4.3. Tiến trình 7–30 ngày (Mid & Long-term Progression)

| Giai đoạn | Người chơi làm gì & mở khóa gì? | Vấn đề & Nguy cơ |
| :--- | :--- | :--- |
| **Ngày 1–3** | Hoàn thành 12 bước Tân Thủ; mở hết các giống Common/Uncommon/Rare (14 loài đầu); mở chuồng từ `8 → 10–12` chỗ; thử nghiệm Crop/Aqua cơ bản và Lai Ké hàng xóm. | Rất dễ bị ngợp bởi **quá nhiều nút & icon** trên HUD/Menu trong khi chưa có mũi tên hướng dẫn tận tay. |
| **Ngày 4–14** | Săn các loài Epic (20 loài) & Legendary (12 loài); cày Weekly Breeding Bounty; nâng cấp Trạm Máng/Bồn/Ổ lên Lv.3–4; mua Theme/Prop trang trí; gom Token Gacha; tham gia Guild & Fashion Show. | Bắt đầu thấy **lặp lại công thức**: chỉ mở Modal Lai → chờ Ấp → Bán heo thừa → vào Crop/Aqua bấm trồng/thu lấy Vàng mua Thuốc Đột Biến (`400G`). Lượng Vàng dư nhanh nếu nuôi nhiều Legendary/Mythic. |
| **Ngày 15–30+** | Săn nốt 10 Mythic + 10 Celestial (yêu cầu nhiều cặp trung gian + Thuốc Đột Biến); nâng tối đa Chuồng `20` chỗ, 3 Trạm `Lv.5`, Crop `6` ô, Aqua `4` hồ; đặt 4 heo xịn vào Zone 5 Sanctuary; hoàn tất Piggy Pass 25 bậc (`28 ngày`). | **Nguy cơ cạn mục tiêu (Content Wall):** Khi đạt ~55–66/66 loài và nâng xong trạm/chuồng, **không có cơ chế Endgame kinh tế** (như chế biến nông sản, cạnh tranh bang hội sâu, hay nâng sao/tiến hóa cá thể heo). Level 50 chỉ tăng mỗi cấp `+100 + Lv*20` Vàng + `3` Kim Cương, **không mở khóa thêm công trình hay công thức mới theo cấp độ người chơi**. |
