# 13. ĐÁNH GIÁ TỔNG THỂ & ĐỊNH HƯỚNG TÁI THIẾT KẾ (MASTER ASSESSMENT)

> Tài liệu đúc kết thẳng thắn, không tô hồng, làm cơ sở ra quyết định cho Reviewer (ChatGPT) và Chủ dự án khi thiết kế **GDD 2.0**.

---

## 1. Top 10 Điểm Mạnh Lớn Nhất của PIGORA WORLD

1. **Tài sản 3D Nhân vật & Thế giới Đạt Chuẩn Thương Mại Cao:** 66 loài heo phân cấp thị giác rõ ràng 7 bậc độ hiếm (`53` outfit Draco GLB `<= 217 KB`, 66 HD SVG, nổi bật là **Thanh Long Hoàng Kim V5.2 Option A** `0.63 MiB` biến hình 4 pha). Bản đồ `72m × 56m` Concept A rất ấm áp, có bản sắc riêng.
2. **Tối ưu Hóa Đồ họa & WebGL Rất Tốt trên Benchmark:** `60 FPS` ổn định tới `40` heo cùng lúc (`252.4` draw calls ở `BENCH-40`), pipeline Draco + KTX2/BasisU + `AdaptiveFpsGovernor` + Portrait `390x844` hoạt động trơn tru không tràn màn hình (`23/23` checks).
3. **Hệ thống Backend Server-Authoritative Chắc chắn & An toàn:** 26 router / 129 endpoint, SQLite WAL `57` bảng, transaction nguyên tử `changes === 1` đã vượt qua bài test race-condition `15x` song song trên Hatchery, Crops, Aqua, Sanctuary.
4. **Cây Lai Tạo 60 Công thức Rõ ràng & An toàn Kinh tế:** 60 công thức đã kiểm chứng khớp `100%` giữa JSON, DB và ảnh minh họa SVG (`T12`); cơ chế fallback kế thừa có kiểm soát ngăn chặn việc farm heo rẻ thành heo Celestial.
5. **Hệ thống Giữ chân & LiveOps Rất Đầy đủ về Khung Sườn:** Điểm danh 7 ngày, 5 Daily Quests + 2 rương, 12 Onboarding steps, 12 Thành tựu, Weekly Breeding Bounty, Piggy Pass 25 bậc, Fair Pity Gacha 10/50 có Token Exchange, Event Mùa + Global Co-op, Hũ Heo Đất, PhotoBooth, Hứng Táo.
6. **Cơ chế "Lai Ké" Hàng Xóm (Social Borrowing) Thông minh:** Giải quyết bài toán người chơi mới thiếu giống hiếm bằng cách mượn heo tại chuồng hàng xóm/GM (tối đa 3 lần/ngày), đồng thời chia 30% phí qua Hòm Thư cho chủ heo.
7. **Quy hoạch Bản đồ 6 Zone Có Tầm Nhìn Mở rộng Dài hạn:** Không phải đập làm lại khi bổ sung Trồng trọt, Thủy sản, Thánh Địa hay Zone 6.
8. **Hệ sinh thái Kiểm thử Tự động (QA Automation) Xuất sắc:** `verify:all` 7 cổng (`32s`), `test:e2e` `19/19`, `verify-multi-viewport-ui` `23/23` đảm bảo mọi thay đổi ít gây vỡ hệ thống cũ.
9. **Hỗ trợ Đa nền tảng từ Một Codebase:** Web Desktop, Mobile Browser (Landscape + Portrait), PWA offline shell (`sw.js`), và CI build Android AAB / iOS IPA qua Capacitor.
10. **Đã Sớm Nhận diện & Khắc phục Nhanh Vấn đề Playtest (Wave 219):** Wave 219 Uncommitted đã xử lý trúng đích các điểm nghẽn do Chủ dự án phát hiện (trạm 3D 3 bậc, bỏ loophole QC 15p Quản Gia, Táo Vàng 3D, GM Top 20, toggle tên heo).

---

## 2. Top 10 Điểm Yếu Lớn Nhất Hiện Nay

1. **Z3 Crop, Z4 Aqua & Z5 Sanctuary Bị "Nhốt" Trong Modal (Đứt gãy 3D):** Có cảnh quan 3D rất đẹp nhưng người chơi lại phải thao tác trồng cây, thả cá, đặt heo Thánh Địa hoàn toàn trong bảng popup 2D.
2. **Nền Kinh tế Mất Cân bằng Nghiêm trọng ở Mid–Late Game:** Tổng Gold Sink cố định toàn game chỉ `~54.100G`, quá nhỏ so với nguồn Vàng từ bán heo Celestial (`~12.000G` lãi/con) và Quà Cảm Ơn. Dư thừa Gem F2P (`~60–130 Gems/ngày`) triệt tiêu động lực nạp tiền.
3. **Thiếu Vòng lặp Liên kết Giữa Các Lĩnh vực (Không có Chế biến & Đơn hàng):** Trồng trọt và Thủy sản chỉ in thêm Vàng/Cám/Xà bông, không liên kết thành chuỗi nguyên liệu → nấu/chế biến → hoàn thành đơn hàng hay nuôi thú cấp cao.
4. **Thanh toán Thật, Quảng cáo SDK & OAuth Chưa Kích hoạt Production:** Toàn bộ dòng doanh thu IAP (`VNPay/MoMo/Stripe`), Rewarded Video Ads và OAuth xã hội mới chạy sandbox/mock.
5. **Chưa có Guided Interactive Tutorial (Hướng dẫn Chỉ tay lên màn hình):** Người mới phải tự đoán icon hoặc đọc bảng chữ (`QuickGuideModal`), dễ nhầm lẫn ở 5 phút đầu.
6. **Âm thanh Synth 100% (Manifest Rỗng):** Thiếu toàn bộ file BGM và SFX thật, làm giảm cảm xúc thư giãn ("cozy vibe") khi chơi quá 10 phút.
7. **Lệch Phiên bản Giữa Live Production (`13/12`), Git `c23285d` và Working Tree Wave 219:** Tạo ra 3 trạng thái khác nhau; bản live mà người chơi thấy vẫn mang nhiều lỗi UX cũ.
8. **Chưa Kiểm thử Trên Thiết bị Di động Vật lý (`UNTESTED`):** Cảnh `2.25M triangles`, `434MB` JS Heap (ở 40 heo) và `150–186 textures` trên iPhone Safari / Android tầm trung là ẩn số lớn.
9. **Level 1–50 & Giới tính Heo Vô nghĩa về Cơ chế:** Lên Level không mở khóa đất/công trình/công thức; Giới tính `M/F` không ràng buộc lai tạo hay có vai trò đặc trưng.
10. **Social Thiếu Kênh Giao tiếp & Trao đổi Thực sự:** Không có Friend list 2 chiều, không có Chat (kể cả trong Bang hội), không có Chợ giao dịch P2P.

---

## 3. Top 10 Vấn đề Gameplay Cần Sửa Trước (Ưu tiên Theo Thứ tự Tác động)

1. **Chuyển đổi Tương tác Z3 Crop, Z4 Aqua & Z5 Sanctuary từ "Modal-only" ra "Chạm trực tiếp trên thế giới 3D"** (thấy cây mọc, cá bơi, heo đứng trên 4 bục Thánh Địa thật).
2. **Thiết kế lại Kinh tế (Economy Rebalance):** Giảm bớt lạm phát Vàng/Gem từ bán heo hiếm & lai hiếm; bổ sung Sink tuần hoàn có ý nghĩa (Chế biến, Thuế chợ, Nâng cấp cá thể/Trang trại mở rộng, Vé sự kiện).
3. **Nối Chuỗi Sản xuất Khép kín (Closed-Loop Farming):** Crop + Aqua sản xuất **Nguyên liệu thô** → Nhà bếp/Xưởng chế biến tạo **Thức ăn/Thuốc/Bánh đặc sản** & giao **Bảng Đơn Hàng** (thay vì in thẳng tiền mặt).
4. **Làm lại Onboarding bằng Spotlight Chỉ tay Từng Bước (Guided FTUE):** Dẫn thẳng từ Cho ăn → Tắm → Nựng Fever → Sinh sản → Ấp trứng trong 3 phút đầu mà không cần mở nhiều bảng chữ.
5. **Đưa Sức sống Cho Âm thanh:** Nạp bộ BGM Acoustic/Cozy + SFX chân thực (heo ụt ịt, tiếng nước, xu rơi, mở trứng) vào `client/public/audio/manifest.json`.
6. **Gắn Ý nghĩa Thực tế cho Player Level (1→50):** Mỗi mốc Level (`5, 10, 15, 20...`) mở khóa ô đất, tính năng, công thức mới hoặc bậc Trạm Chuồng thay vì chỉ cho vài đồng Vàng.
7. **Hợp nhất & Phân vai Rõ ràng Giữa `Heo Quản Gia` và `Helper Pass`:** Hiện tại cả 2 đều bán quyền lợi chăm/tự động cho chuồng heo gây chồng chéo nhận thức; nên tách rạch ròi (ví dụ: Quản Gia = Tự thu/Quản lý chuồng + Buff kinh tế; hoặc gộp thành 1 gói VIP sạch sẽ) và đồng bộ 1 bảng giá Gem duy nhất (`shared/cosmetics.ts` vs `shared/payments.ts`).
8. **Chốt & Triển khai Wave 219 + Đồng bộ Production Build:** Đưa ngay Táo Vàng 3D, Trạm 3D 3 bậc, Butler VIP mới & GM Top 20 lên bản live sau khi test kỹ.
9. **Giảm Khối lượng UI/Text trên HUD & Modals:** Thay text mô tả dài dòng bằng icon, thanh tiến độ trực quan và gom nhóm các nút phụ hợp lý hơn cho màn hình dọc `390x844`.
10. **Bổ sung Endgame Loop sau 66/66 Loài:** Nâng cấp Sao/Phẩm chất cá thể heo, Guild Order/Boss, hoặc Chợ giao dịch P2P.

---

## 4. Top 10 Cơ hội Phát triển Lớn Nhất

1. **Biến PIGORA WORLD thành "Hay Day gặp Pokémon/Dragon City phiên bản Heo 3D":** Kết hợp chuỗi nông trại chế biến + lai tạo sưu tầm 66+ sinh vật 3D có độ hiếm cực rõ nét.
2. **Khai thác Thế mạnh Viral từ Hoạt ảnh & Concept Độc bản:** Các loài Celestial như *Thanh Long Hoàng Kim V5.2* (biến hình rồng trên nền web 60 FPS) cực kỳ hợp làm video ngắn TikTok/Reels & quảng bá trực tiếp qua tính năng PhotoBooth tích hợp sẵn.
3. **Zone 5 (Collection Sanctuary) làm Động cơ Thể hiện Đẳng cấp Xã hội (Social Flex):** Cho bạn bè đi dạo thẳng vào Thánh Địa 3D để chiêm ngưỡng dàn Mythic/Celestial trưng bày trên bục có hiệu ứng ánh sáng riêng.
4. **Mở Chợ Nông sản & Đấu giá Heo P2P (có Thuế chợ):** Vừa giải quyết lạm phát Vàng, vừa tạo nền kinh tế người chơi sống động.
5. **Mở khóa Zone 6 & Đa loài (Gà, Vịt, Bò, Cừu):** Tận dụng mặt bằng `72m × 56m` đã dựng sẵn để mở bán/mở khóa theo Level trong các mùa cập nhật lớn.
6. **Mini-game Theo Zone (Câu cá tại `h08_z4_fishing_gazebo`, Thu hoạch nhanh tại Zone 3):** Thay vì chỉ có 1 mini-game 2D Hứng Táo tách rời.
7. **Cốt truyện Nhẹ nhàng & Cá tính cho 66 Loài Heo:** Chủ dự án đã nhấn mạnh mỗi bé heo cần cá tính & cốt truyện riêng; biến HeoDex thành cuốn sách khám phá thế giới chứ không chỉ bảng thông số.
8. **Sự kiện Động & Chuỗi Đơn hàng Theo Mùa:** Tận dụng hệ thống `events` + `Global Co-op` sẵn có để chạy vòng lặp mùa 2 tuần/lần (Tết, Trung Thu, Giáng Sinh, Mùa Hoa Anh Đào).
9. **Đóng gói App Mobile Chính thức (Google Play / App Store) qua Capacitor:** CI pipeline `.aab`/`.ipa` đã có khung sẵn, chỉ cần hoàn tất tối ưu WebGL mobile thật & cổng IAP/AdMob.
10. **Tối ưu Draw-calls & BatchedMesh để Giữ Pin Mát trên Điện thoại:** Giảm `2.25M triangles` xuống dưới `400k–600k` cho mobile để mở rộng tệp máy Android/iPhone tầm trung.

---

## 5. Phân loại Hành động Cho GDD Mới

### 5.1. NÊN GIỮ NGUYÊN (Keep — Core Identity)
- Toàn bộ **66 loài heo** hiện tại, **6 bậc độ hiếm** và **Thanh Long Hoàng Kim V5.2 Option A** (`sculptedPig3d.ts` + `outfits/*.glb`).
- Phong cách **Concept A – Cozy Enchanted Farm** (`72m × 56m`, `9 × 7 chunks`, 6 Zone kiến trúc kem – gỗ thông – mái ngói sage).
- Cơ chế **Lai Ké hàng xóm (30% chia sẻ)**, **Petting Fever 5 chạm**, **Hũ Heo Đất**, **Breeding Bounty Tuần**, **Fair Pity Gacha 10/50 + Đổi Token**.
- Kiến trúc **Server-authoritative SQLite Transactions** chống race condition và bộ **QA tự động (`verify:all`, `test:e2e`, `verify-multi-viewport-ui`)**.

### 5.2. NÊN CẢI THIỆN (Improve)
- **Z3 Crop, Z4 Aqua, Z5 Sanctuary:** Đưa từ Modal ra tương tác 3D trực tiếp + liên kết nguyên liệu vào chuỗi chế biến/nuôi heo.
- **Onboarding & UI:** Làm Guided Spotlight chỉ tay cho người mới; tinh giản chữ trên Portrait HUD.
- **Kinh tế & Cân bằng:** Giảm nguồn Gem/Vàng dư thừa ở mid-late game; hợp nhất bảng giá IAP; đồng bộ giá trị của Level 1–50.
- **Âm thanh:** Đưa BGM/SFX thật (royalty-free hoặc sản xuất riêng) vào `manifest.json`.
- **Bang hội & Social:** Thêm Friend List 2 chiều, Guild Chat, và nhiệm vụ đóng góp hợp tác (không chỉ nộp Vàng).
- **Hiệu năng Mobile:** Giảm triangle/texture count, bật `BatchedMesh`, và kiểm thử trên iPhone/Android thật.

### 5.3. NÊN CÂN NHẮC LOẠI BỎ HOẶC GỘP (Consider Removing or Merging)
- **Gộp `Heo Quản Gia` và `Helper Pass` (hoặc phân tách tuyệt đối):** Hai hệ thống trả phí cùng bán tiện ích "tự động hóa & buff chuồng" làm rối người chơi và chia loãng chuyển đổi IAP.
- **Loại bỏ sự phụ thuộc `pixi.js` còn sót trong `client/package.json`** và dọn các tài liệu GDD/QA lỗi thời.
- **Loại bỏ sự trùng lặp bảng giá Gem giữa `shared/cosmetics.ts` và `shared/payments.ts`**.
- **Gộp bớt các Modal rời rạc:** Cân nhắc gộp `DailyQuest`, `WeeklyQuest`, `Onboarding`, `Achievements`, `Bounty` vào ít màn hình tập trung theo tab (ví dụ 1 sổ Nhiệm Vụ thống nhất thay vì nhiều nút rải rác).
- **Cơ chế trả thẳng Vàng vô hạn từ Crop/Aqua & Nút Bán Heo dễ bấm nhầm ở `c23285d`:** Cần thay đổi bằng thu nguyên liệu/đơn hàng và giữ xác nhận an toàn khi bán heo hiếm.

### 5.4. CÒN THIẾU QUAN TRỌNG NHẤT (Critical Missing Pieces)
1. **Xưởng Chế Biến Nông Sản & Kho Lưu Trữ (Processing + Silo/Warehouse)** làm cầu nối giữa Trồng trọt/Thủy sản và Nuôi heo.
2. **Bảng Đơn Hàng / Giao thương (NPC Order Board & Chợ P2P)** tạo Gold Sink và vòng lặp kinh tế sống động.
3. **Hướng dẫn Tân thủ Tương tác Trực tiếp (Interactive FTUE Spotlight).**
4. **Cổng Thanh Toán Thật, SDK Quảng cáo Thật & Hạ tầng VPS Chính thức (`OWNER-L3-003`).**
5. **Hệ thống Cốt truyện Thế giới & Nâng cấp Chiều sâu Cá thể Heo** cho giai đoạn Endgame sau khi đủ 66/66 loài.
