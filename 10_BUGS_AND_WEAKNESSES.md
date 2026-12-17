# 10. TỔNG HỢP LỖI, ĐIỂM YẾU & RỦI RO (BUGS, WEAKNESSES & CHURN RISKS)

> Bảng tổng hợp khách quan từ kiểm tra mã nguồn (`c23285d` + Wave 219 Uncommitted), số liệu benchmark và phản hồi playtest thực tế của Chủ dự án. Phân loại mức độ: **`CRITICAL`** | **`HIGH`** | **`MEDIUM`** | **`LOW`**.

---

## 1. Bảng Danh mục Vấn đề Kỹ thuật, Gameplay & UX

| ID | Mức độ | Phân loại | Mô tả vấn đề & Bằng chứng | Trạng thái hiện tại |
| :--- | :---: | :--- | :--- | :--- |
| **AUD-01** | **`CRITICAL`** | Deployment / Ops | **Độ lệch phiên bản giữa Live Production (`PID 22972`) và Repo (`c23285d` + Wave 219):** Server live khởi động từ `13/12/2026`, chưa chứa bản vá UX/Gameplay mới nhất (Portrait polish, Quick-Ready Badges, Audio 2.0, Wave 219 stations/butler/GM). Người chơi vào link live vẫn gặp bug cũ. | `Đang có lỗi` *(chờ chu kỳ deploy/restart an toàn sau audit)* |
| **AUD-02** | **`CRITICAL`** | Gameplay / Retention | **Z3 Crop, Z4 Aqua & Z5 Sanctuary chỉ tương tác qua Modal (Mất kết nối 3D):** Trong `worldV4Environment.ts`, luống rau, hồ cá và 4 bục Thánh địa đều là cảnh quan tĩnh; người chơi phải bấm vào bảng 2D (`CropFarmModal`, `AquaFarmModal`, `SanctuaryModal`) để chơi, khiến 70% thời gian phiên chơi biến thành bấm menu thay vì chơi trong thế giới 3D. | `Chưa triển khai` |
| **AUD-03** | **`CRITICAL`** | Economy / Retention | **Lạm phát Vàng cực mạnh & Không có vòng lặp tiêu thụ cuối game:** Tổng mọi Gold Sink cố định cả game chỉ `~54.100G`. Bán 1 bé Celestial trưởng thành lời `~12.000G`; Quà Cảm Ơn thụ động thu hàng nghìn Vàng/ngày. Không có chế biến nông sản, đơn hàng NPC, hay nâng cấp heo dài hạn nên người chơi ngày 15–30 hết động lực tiêu tiền. | `Đang có lỗi` *(lỗi thiết kế cân bằng)* |
| **AUD-04** | **`HIGH`** | Gameplay Pacing | **10 phút đầu game nhịp độ chậm & thiếu mục tiêu vi mô (trong `c23285d`):** Heo mới vào đã no/sạch (`~85–90`), tụt Đói/Sạch rất chậm (`8.5/h`, `8.0/h`), khiến người chơi không biết làm gì ngoài chờ. *(Wave 219 đã hạ starter hunger=52, hygiene=40 và thêm Táo Vàng 3D mỗi 20–38s, nhưng chưa lên Production).* | `Đang phát triển` (Wave 219 Uncommitted) |
| **AUD-05** | **`HIGH`** | Monetization / Billing | **Thanh toán tiền thật & Quảng cáo mới là Sandbox/Mock:** `VNPay`, `MoMo`, `Stripe` (`server/src/payments.ts`), OAuth (`Google/FB/Apple`) và nút Xem QC (`Hatchery`, `AppleCatch`) đều chưa gắn key/SDK thật. Ngoài ra bảng giá Gem ở `shared/cosmetics.ts` (`95/260/560/1200`) bị lệch với `shared/payments.ts` (`120/350/800`). | `Đã hoàn thành nhưng chưa tích hợp` + `Đang có lỗi` (lệch 2 bảng giá) |
| **AUD-06** | **`HIGH`** | Monetization Fairness | **Lỗ hổng Heo Quản Gia 15 phút qua QC miễn phí ở `c23285d`:** Người chơi xem QC 15 phút là có thể đem heo đi lai với buff cooldown `-30%` mà không cần mua gói `290 Gems / 49k`. *(Wave 219 đã chặn HTTP 410 và đổi thành dùng thử 3 ngày 1 lần duy nhất, nhưng chưa lên Live).* | `Đang phát triển` (Wave 219 Uncommitted) |
| **AUD-07** | **`HIGH`** | UI/UX & Onboarding | **HUD nhiều chữ/nút, thiếu hướng dẫn chỉ tay (Guided Spotlight):** Người mới khó phân biệt icon `Sinh Sản` vs `Quà`, dễ nhầm khi chưa đọc `QuickGuideModal`. Các Modal còn quá nhiều text so với chuẩn game casual ưu tiên icon trực quan. | `Đang có lỗi` *(một phần đã vá bằng QuickGuideModal, chưa có spotlight chỉ tay)* |
| **AUD-08** | **`HIGH`** | Audio | **Âm thanh 100% Synth đơn điệu:** `client/public/audio/manifest.json` đang rỗng (`{ "bgm": {}, "sfx": {} }`), chưa có BGM & SFX thu âm/royalty-free `.mp3/.ogg`, khiến trải nghiệm âm thanh bị đánh giá "hơi chán". | `Chưa triển khai` (tài nguyên âm thanh) |
| **AUD-09** | **`HIGH`** | QA / Mobile Perf | **Chưa test thiết bị di động vật lý (`UNTESTED`):** Toàn bộ benchmark FPS (`60 FPS`) chỉ đo trên Chrome PC GPU `RTX 3070`. Cảnh hiện tại tới `2.25M triangles`, `150–186 textures`, `434MB JS Heap` ở 40 heo và `batchedSlots=0` — tiềm ẩn rủi ro nóng máy/giật/out-of-memory trên iPhone/Android tầm trung. | `UNKNOWN` *(chưa kiểm thử thực tế)* |
| **AUD-10** | **`HIGH`** | Economy / Monetization | **Dư thừa Kim Cương F2P:** Tổng nguồn Gem miễn phí (`HeoDex` + cap `100 Gems/ngày` lai hiếm + `10/ngày` Share + Daily + Bounty + Pass + Checkin) cho phép người chơi mua hết gói VIP/Pass bằng Gem cày chay chỉ sau 1 tuần → giảm mạnh động lực nạp IAP. | `Đang có lỗi` *(cần cân bằng lại vòi Gem)* |
| **AUD-11** | **`MEDIUM`** | Social Gameplay | **Thiếu Kết bạn 2 chiều, Chat Bang hội & Giao dịch P2P:** Không có chat trong Guild hay giao lưu trao đổi heo/vật phẩm giữa người chơi; Guild chỉ là nơi góp Vàng im lặng nhận rương tuần. | `Chưa triển khai` |
| **AUD-12** | **`MEDIUM`** | Progression | **Level người chơi (1→50) & Trạm Chuồng Lv.1–4 thiếu phần thưởng mở khóa ý nghĩa:** Lên cấp chỉ thưởng ít Vàng + 3 Gems, không mở khóa đất mới, giống mới hay cơ chế mới. Trạm chuồng ở `c23285d` không đổi hình 3D rõ rệt cho tới Wave 219. | `Đang có lỗi` (thiết kế Level) / `Đang phát triển` (Trạm 3D ở Wave 219) |
| **AUD-13** | **`MEDIUM`** | Architecture / Scale | **Single-node SQLite & In-memory Cooldown:** `luckyDropCooldownMap` lưu trên RAM Node.js (mất khi restart), và `node:sqlite` chạy 1 node không scale ngang nhiều server. Khi mở rộng lượng người chơi đồng thời cao, cần cơ chế tách DB/cache hoặc VPS đủ mạnh. | Rủi ro kỹ thuật |
| **AUD-14** | **`MEDIUM`** | Breeding Design | **Thiếu vai trò của Giới tính & Cây gia phả:** Heo có thuộc tính `M`/`F` nhưng 2 con cùng giới vẫn lai bình thường; không xem được cây phả hệ đời trước (chỉ có 2 chuỗi `parentA/B`). | Hạn chế thiết kế |
| **AUD-15** | **`LOW`** | Tech Debt & Docs | **Nợ kỹ thuật nhỏ:** `pixi.js ^8.8.1` vẫn còn trong `client/package.json` dù đã bỏ hoàn toàn; `server/uploads/skins/` là nơi chứa 66 SVG chứ không phải `client/public/`; các file doc cũ (`GAME_DESIGN_DOCUMENT.md`, `PROJECT_STATUS.md`, `QA_REPORT.md`) chưa cập nhật theo `c23285d`. | Nợ kỹ thuật |

---

## 2. Những Nguyên nhân Chính Khiến Người chơi Dễ Bỏ Game (Churn Drivers)

1. **Choáng ngợp phút đầu (First-10-Minute Friction):** Quá nhiều icon/modal hiện sẵn mà thiếu tutorial dẫn tay từng bước (chỉ thẳng vào chỗ Cho ăn → Tắm → Lai tạo).
2. **Đứt gãy giữa thế giới 3D và trải nghiệm Modal:** Thế giới 3D đẹp (Concept A) nhưng các tính năng mới nhất (Trồng cây Z3, Nuôi cá Z4, Thánh địa Z5) lại bắt người chơi đóng khung trong cửa sổ 2D, làm mất cảm giác nhập vai nông trại sống động.
3. **Vòng lặp thiếu chiều sâu & thiếu nhịp ngắn liên hoàn:** Không có chuỗi *Trồng trọt → Thu nguyên liệu → Chế biến thức ăn/bánh → Nuôi heo/giao đơn hàng*, khiến Z3/Z4 chỉ là công cụ in thêm Vàng/Cám rời rạc.
4. **Hụt động lực sau khi sưu tầm đủ 66 loài (Endgame Cliff):** Vàng dư thừa, Level 50 vô thưởng vô phạt, không có chợ P2P hay hoạt động Bang hội tương tác thực sự.
5. **Âm thanh đơn điệu:** Nhạc nền & SFX synth lặp lại dễ gây mệt tai khi chơi quá 10 phút.
