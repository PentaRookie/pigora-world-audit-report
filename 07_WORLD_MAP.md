# 07. BẢN ĐỒ & THẾ GIỚI 3D (WORLD MAP & 6 ZONES AUDIT)

> Đối chiếu trực tiếp giữa quy hoạch **Stage 3 Gate 1/Gate 3 (`Concept A – Cozy Enchanted Farm`)** và triển khai thực tế trong `client/src/game/worldV4Environment.ts` (`3.572` dòng), `client/src/components/BarnCanvas.tsx` (`ZONE_CAMERA_PRESETS`) và 24 file GLB tại `client/public/models/world_v4/`.

---

## 1. Kiến trúc Bản đồ Tổng thể

| Thông số kỹ thuật | Giá trị xác minh từ mã nguồn & tài liệu | Trạng thái |
| :--- | :--- | :--- |
| **Phong cách đóng băng** | **Concept A – Cozy Enchanted Farm** (kem – gỗ thông – mái ngói xanh sage kết hợp khu cổ tích ở Zone 5) | `Đã hoàn thành và đang hoạt động` |
| **Kích thước toàn bản đồ** | `72m × 56m`, chia lưới `9 × 7 chunks` (mỗi chunk `8m × 8m`) | `Đã hoàn thành và đang hoạt động` |
| **Phân tầng tải (Chunk Streaming)** | `P0 / P1 / P2` trong `worldV4Environment.ts` (`getStreamingState().p0Ready`) kèm 15 công trình Hero GLB (`h01` → `h15`) và InstancedMesh cho cây/hoa cỏ | `Đã hoàn thành và đang hoạt động` |
| **Giới hạn di chuyển heo** | Heo chỉ đi lại trong **Sân bát giác Zone 2 (Animal Farm)** có kiểm tra tránh va chạm & không đâm hàng rào (`collisionStats` trong `multi_viewport_audit.json`) | `Đã hoàn thành và đang hoạt động` |
| **Chế độ chuyển góc nhìn (Zone Camera Tour)** | 5 preset camera trong `BarnCanvas.tsx`: `barn` (Trung tâm), `crop` (`-19.5, -0.5`), `aqua` (`+19.0, +2.5`), `sanctuary` (`+11.5, -17.5`), `celestial` (`+21.5, -22.2`) | `Đã hoàn thành và đang hoạt động` |

---

## 2. Phân tích Chi tiết 6 Zone

### ZONE 1 – MAIN FARM (Khu Nông Trại Chính)
- **Mục đích:** Điểm neo thị giác trung tâm, tạo bản sắc Concept A ấm áp ngay khi vào game.
- **Công trình & Tài sản 3D hiện có:** `h01_z1_farmhouse` (Nhà chính tường kem, mái ngói sage, skylight, hiên gỗ), `h02_z1_barn_silo` (Nhà kho & Silo), sân lát đá, xe đẩy hàng, đèn lồng, cây ăn quả `h13_tree_apple_oak` & hoa anh đào `h14_tree_cherry_blossom`.
- **Gameplay gắn vào:** Trang trí **Barn Themes** (9 nền trời/ánh sáng/thời tiết) và **Barn Props** (14 vật phẩm bật/tắt preset quanh khu vực).
- **Vật thể tương tác:** Không có nút tương tác gameplay trực tiếp trên Nhà chính `h01` (chỉ mang tính thẩm mỹ; trừ Props/Themes đổi kiểu toàn cảnh).
- **Trạng thái:** `Đã hoàn thành và đang hoạt động` (mặt hình ảnh & ambiance); `Chưa triển khai` (vào bên trong nhà hay tương tác trực tiếp với Silo/Nhà chính).

### ZONE 2 – ANIMAL FARM (Khu Chăn Nuôi Heo — Trung tâm Gameplay)
- **Mục đích:** Nơi sinh sống, chăm sóc và trưng bày tối đa 20–40 heo 3D.
- **Công trình & Tài sản 3D hiện có:** Sân cỏ bát giác rào gỗ thông rộng thoáng (đủ `40` heo không đè nhau ở `BENCH-40`), 3 Trạm Chuồng tương tác: `h03_z2_feeder` (Máng Ăn), `h04_z2_nest` (Ổ Ấp), `h05_z2_spa` (Bồn Tắm), nhân vật NPC **Heo Quản Gia 3D** (`butler3d.ts`), và **Táo Vàng May Mắn 3D** (`luckyDropGroup` — *Wave 219 Uncommitted*).
- **Gameplay gắn vào:** Cho ăn, tắm, nựng/Fever, thu Quà Cảm Ơn, chọn heo xem chi tiết/bán/lai, nhấp vào Trạm Chuồng để mở nâng cấp, nhấp Quản Gia để mở ButlerModal, nhấp Táo Vàng nhặt thưởng (*Wave 219*).
- **Điểm thiếu:** Chuồng chưa hỗ trợ nuôi loài động vật khác ngoài heo; heo chưa tự đi lại tới máng ăn hay nhảy vào bồn tắm theo AI hành vi phức tạp (mới di chuyển tuần tra/tìm chỗ ngẫu nhiên).
- **Trạng thái:** `Đã hoàn thành và đang hoạt động` *(tiến hóa Trạm 3 bậc & Táo Vàng đang ở Wave 219 Uncommitted)*.

### ZONE 3 – CROP FARM (Khu Trồng Trọt — Tọa độ Camera `-19.5, -0.5`)
- **Mục đích:** Mở rộng sang trồng rau, hoa màu, cây ăn trái và nhà kính nông nghiệp.
- **Công trình & Tài sản 3D hiện có:** `h06_z3_greenhouse` (Nhà kính), `h07_z3_harvest_shed` (Kho thu hoạch), các luống đất tạo hình sẵn trên terrain bên trái bản đồ (`worldV4Environment.ts`).
- **Gameplay gắn vào:** Hệ thống `CropFarmModal` + API `/api/crops/*`: `4` ô miễn phí + `2` ô mở bằng Vàng (`350G`, `900G`), `4` loại cây (Cà Rốt, Bắp Vàng, Dâu Tây, Táo Vàng), trồng, tưới nước (`-25%` thời gian), thu hoạch ra Vàng + XP + Cám/Tiệc Trái Cây.
- **Khoảng cách lớn nhất (Audit Gap):** **Chưa có đồng bộ trạng thái 3D trực tiếp!** Khi người chơi trồng Cà Rốt hay Táo Vàng trong `CropFarmModal`, các luống đất 3D tại Zone 3 vẫn giữ hình dáng trang trí tĩnh, chưa mọc cây theo giai đoạn hoặc cho bấm thẳng vào luống đất 3D để tưới/thu hoạch (mới chỉ bấm vào nhóm `zone3_crop` để mở Modal).
- **Trạng thái:** Logic & Modal `Đã hoàn thành và đang hoạt động`; Cảnh quan 3D tĩnh `Đã hoàn thành và đang hoạt động`; **Tương tác & Trạng thái cây mọc 3D trực tiếp trên địa hình = `Chưa triển khai` (`NOT IMPLEMENTED`)**.

### ZONE 4 – AQUA FARM (Khu Thủy Sản — Tọa độ Camera `+19.0, +2.5`)
- **Mục đích:** Nuôi thủy sản, hồ sen cảnh quan, cầu gỗ và chòi câu cá.
- **Công trình & Tài sản 3D hiện có:** `h08_z4_fishing_gazebo` (Chòi câu cá gỗ bên hồ), cầu gỗ, mặt hồ sen có hiệu ứng nước & cây thủy sinh.
- **Gameplay gắn vào:** `AquaFarmModal` + API `/api/aqua/*`: `2` hồ miễn phí + `2` hồ mở bằng Vàng (`450G`, `1.100G`), `4` loài thủy sản (Cá Koi Vàng, Tôm Hồ Sen, Cá Chép Ngọc, Trai Ngọc), thả giống, cho ăn (`-25%` thời gian), thu hoạch Vàng + XP + Xà Bông/Thần Dược.
- **Khoảng cách lớn nhất:** Giống Zone 3, việc thả/cho ăn/thu hoạch mới nằm trong Modal; chưa có cá/tôm/trai bơi động thực tế theo hồ đã thả hoặc mini-game câu cá 3D tại chòi `h08_z4_fishing_gazebo`.
- **Trạng thái:** Logic & Modal `Đã hoàn thành và đang hoạt động`; **Cá bơi & Câu cá trực tiếp trên mặt hồ 3D = `Chưa triển khai` (`NOT IMPLEMENTED`)**.

### ZONE 5 – COLLECTION SANCTUARY (Thánh Địa Sưu Tầm — Tọa độ `+11.5, -17.5` & `+21.5, -22.2`)
- **Mục đích:** Không gian cổ tích cao cấp (kế thừa Option 2) trưng bày các loài quý hiếm nhất của người chơi.
- **Công trình & Tài sản 3D hiện có:** 4 phân khu cảnh quan tách biệt rõ:
  1. **5A Blossom Garden (Epic):** Cầu hoa hồng `h09_z5_rose_bridge` và vườn hoa pastel.
  2. **5B Enchanted Meadow (Legendary):** Vọng lâu cổ tích `h10_z5b_enchanted_gazebo` và thảm hoa kỳ ảo.
  3. **5C Moonstone Sanctuary (Mythic):** Cổng vòm đá trăng `h11_z5c_moonstone_arch`.
  4. **5D Celestial Realm (Celestial):** Đàn tế Thiên Đỉnh `h12_z5d_celestial_altar` (bục `CELESTIAL_ALTAR_DAIS_Y = 0.747`) đang trưng bày mẫu **Thanh Long Hoàng Kim V5.2 Option A**.
- **Gameplay gắn vào:** `SanctuaryModal` + API `/api/sanctuary/*`: gán tối đa 4 bé heo đủ chuẩn độ hiếm vào 4 bục để nhận triều cống mỗi `4` giờ (`45G` → `280G + 1 Gem`).
- **Khoảng cách lớn nhất:** Chức năng `POST /api/sanctuary/assign` hiện chỉ cập nhật bảng DB `sanctuary_slots` để tính thưởng triều cống, **chưa đồng bộ thay đổi model heo thực tế của người chơi đứng lên 4 bục 3D tương ứng** (và chưa có tương tác chạm thẳng vào bục trưng bày từng phân khu để gán/xem heo).
- **Trạng thái:** Địa hình 4 tiểu khu 3D & Logic Modal triều cống `Đã hoàn thành và đang hoạt động`; **Hiển thị động đúng cá thể heo đã gán lên từng bục 3D = `Chưa triển khai` / `Chưa tích hợp đồng bộ`**.

### ZONE 6 – EXPANSION TERRITORY (Vùng Đất Mở Rộng)
- **Mục đích:** Dự phòng không gian kết nối lâu dài (Chế biến, Chợ giao dịch, Vườn thú khác...).
- **Công trình & Tài sản 3D hiện có:** `h15_z6_unlock_gate` (Cổng khóa ranh giới mở rộng) và mảng địa hình chuyển tiếp ven bản đồ.
- **Gameplay gắn vào:** Chưa có API hay nút mở khóa gameplay nào cho Zone 6.
- **Trạng thái:** Hạ tầng cảnh quan rào cổng 3D `Đã hoàn thành và đang hoạt động`; Gameplay Zone 6 `Chưa triển khai` (`NOT IMPLEMENTED`).

---

## 3. Đánh giá Khả năng Mở rộng Dài hạn của Bản đồ
- **Điểm tốt:** Bố cục lưới `9 × 7 chunks` (`72m × 56m`) cùng cơ chế `P0/P1/P2` streaming và Camera Tour `focusZoneSmooth()` giúp bản đồ hiện tại **không phải đập bỏ** khi phát triển thêm tính năng ở Zone 3, 4, 5, 6.
- **Điểm nghẽn cần lưu ý:** Tổng khối lượng hình học cảnh quan tĩnh và nhân vật hiện khá nặng trên Desktop (`~2.25 triệu triangles`, `150–186 textures` ở `multi_viewport_audit.json`). Nếu tiếp tục nhồi thêm công trình 3D chi tiết cao vào Zone 3–6 mà không chia chunk culling/LOD chặt hơn, các thiết bị mobile RAM thấp có thể gặp áp lực VRAM hoặc tụt FPS.
