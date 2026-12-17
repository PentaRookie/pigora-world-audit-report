# PIG COLLECTION REORGANIZATION AUDIT — KIỂM KÊ & TÁI TỔ CHỨC HỆ THỐNG GIỐNG HEO PIGORA WORLD

> **Loại nhiệm vụ:** `L0 – READ-ONLY AUDIT` (Tuyệt đối không sửa code, không sửa database, không xóa/thay thế giống heo hay công thức, không tác động Production `PID 22972` / `PID 9220`).  
> **Phạm vi kiểm kê:** `66/66` giống heo (`server/src/seed.ts`), `60/60` công thức lai tạo (`breeding/genetics/breeding_matrix.json` & `SEED_RECIPES`), toàn bộ tài sản 2D SVG (`server/uploads/skins/`) và 3D GLB (`client/public/models/`, `outfits/`), cùng các báo cáo duyệt mẫu (`reports/batch*`, `reports/phase_d1_2_celestial_v5_2_optA_final/`).  
> **Định hướng mục tiêu:** Tái cấu trúc PIGORA WORLD từ *Cozy Farm Game thuần túy* thành *Thế giới Sinh vật có chiều sâu*: Sưu tập giống heo → Lai tạo & Di truyền gen → Khám phá công thức bí mật → Chiến đấu, Săn Boss & Thu thập nguyên liệu → Phát triển đa dạng Gia tộc, Nguyên tố và Chủ đề.

---

## 1. TỔNG QUAN & KIỂM KÊ CHI TIẾT 66 GIỐNG HEO HIỆN CÓ

### 1.1. Tóm tắt Quy mô Hiện tại (`server/src/seed.ts`)
- **Tổng số giống đang hoạt động (`is_active = 1`):** **`66` giống**.
  - Phân bố độ hiếm: `Common` (4) | `Uncommon` (4) | `Rare` (6) | `Epic` (20) | `Legendary` (12) | `Mythic` (10) | `Celestial` (10).
- **Nguồn gốc trong game:**
  - `6` giống mua trực tiếp tại Shop (`heo_hong`, `heo_sua`, `heo_dau`, `heo_vang`, `heo_xam`, `heo_cam`).
  - `53` giống mở khóa qua 60 công thức lai tạo (`breeding_recipes`).
  - `7` giống Độc quyền bị cô lập hoàn toàn khỏi hệ thống lai (`childOf=NONE`, `parentUses=0`): `heo_nu_hoang_tra_sua` (Pass VIP), `heo_tien_hoa_anh_dao` & `heo_phi_hanh_gia_meo` (Gacha S1), `heo_lan_su_rong` & `heo_tho_ngoc` (Event), `heo_may_keo_bong` & `heo_rong_vang_hoang_hon` (Gacha S2).
- **Thực trạng Tài sản (Assets):**
  - `66/66` giống có ảnh đại diện vector sắc nét tại `server/uploads/skins/<id>.svg`.
  - `53` giống có trang phục/chi tiết 3D Draco chuẩn hóa tại `client/public/models/outfits/<id>_outfit.glb`.
  - `9` file GLB đặc biệt/root tại `client/public/models/`: `heo_hong.glb`, `heo_nong_dan_outfit.glb`, `heo_phu_thuy_outfit.glb`, `heo_than_tai_outfit.glb`, `heo_ho_ly_tinh_base.glb`, `heo_ho_ly_tinh_outfit.glb`, `heo_hoang_kim_thanh_long_base.glb`, `heo_hoang_kim_thanh_long_outfit.glb`, `heo_hoang_kim_thanh_long_dragon_form.glb` (V5.2 Option A Final).
  - `8` giống đầu (4 Common + 4 Uncommon) sử dụng thân hình điêu khắc + màu sắc/họa tiết trực tiếp trong `sculptedPig3d.ts` (chỉ riêng `heo_hong` có thêm root GLB).
- **Thực trạng Nguyên tố, Gen & Kỹ năng Chiến đấu trong Code:** **`NOT IMPLEMENTED`**. Hiện tại mỗi giống chỉ có trường nông trại (`rarity`, `visualConfig`, `buy/sellPriceGold`, `growthSeconds`, và tốc độ đẻ vàng `GIFT_RATE_PER_HOUR` + triều cống Zone 5). Chưa có thuộc tính `clan`, `element`, `theme`, `role`, `stats` (HP/ATK/DEF/SPD) hay `skills`.

### 1.2. Quy ước Trạng thái Thiết kế & Phân nhóm Kiểm kê
- **Tình trạng thiết kế (`Design Status`):**
  - `Đã duyệt (Baseline Chuẩn)`: 6 mẫu gốc Chủ dự án phê duyệt làm Design Reference (`heo_hong`, `heo_nong_dan`, `heo_phu_thuy`, `heo_than_tai`, `heo_ho_ly_tinh`, `heo_hoang_kim_thanh_long`).
  - `Đã duyệt (Cụm/Riêng)`: Batch 1 Rare (`heo_panda`, `heo_tieu_thu`, `heo_bang_gia`, `heo_banh_macaron` + `heo_shiba`), Batch 2A Epic (`fc01548`: `heo_ac_quy`, `heo_ca_phe_sua`, `heo_chim_canh_cut`, `heo_hoang_tu`, `heo_hoa_huong_duong`, `heo_ho_phach`), và 2 mẫu sửa được duyệt riêng (`heo_phuong_hoang`, `heo_thai_cuc_than_thu`). Tổng = `19` giống có xác nhận duyệt trực tiếp.
  - `Đã hoàn thiện QA (Autonomous L2 — Chờ duyệt chốt)`: 47 giống còn lại (7 Common/Uncommon + Batch 2B–5B + Pass/Event/Gacha đã hoàn chỉnh 3D/SVG & pass kiểm thử L2 nhưng chưa có quyết định duyệt lẻ từng con).
- **5 Nhóm Phân loại Theo Yêu cầu:**
  - **[1] Chủ đề rõ ràng**
  - **[2] Phát triển thành Gia tộc**
  - **[3] Phát triển thành Giống Tiến hóa**
  - **[4] Ý tưởng / Ngoại hình trùng lặp**
  - **[5] Chưa có định hướng phù hợp** *(hoặc cần tái định vị vai trò cho RPG/Combat)*

### 1.3. Bảng Kiểm Kê Đầy Đủ 66/66 Giống Heo

> *Ghi chú đọc bảng:* Cột **Nguyên tố** & **Kỹ năng / Vai trò** ghi rõ `Hiện tại: Chưa có` và phần `(Đề xuất GDD)` dựa trên ngoại hình/lore sẵn có. Asset SVG nằm tại `server/uploads/skins/<id>.svg`; nếu có `<id>_outfit.glb` nằm tại `client/public/models/outfits/`.

| # | ID (`name`) | Độ Hiếm | Asset 2D / 3D Chính | Ngoại hình & Chủ đề hiện tại | Nguyên tố & Đặc tính (Hiện có / Đề xuất) | Kỹ năng & Vai trò (Hiện có / Đề xuất) | Công thức (Con của / Bố mẹ của) | Tình trạng TK | Phân nhóm (1–5) |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | `heo_hong` (Heo Hồng Mũm Mĩm) | Common | `heo_hong.svg`, `models/heo_hong.glb` | Heo hồng cơ bản, hiền lành | *Chưa có* / **Thường (Neutral)** | *Chưa có* / Tân thủ, Đa dụng | Con: — / Mẹ: `BF-004,005,008` | **Đã duyệt (Baseline)** | [3], [5] |
| 2 | `heo_sua` (Heo Bò Sữa) | Uncommon | `heo_sua.svg`, procedural `cow` | Trắng đốm đen bò sữa | *Chưa có* / **Đất / Sữa** | *Chưa có* / Tạo sữa, Hồi HP nhẹ | Con: — / Mẹ: `BF-001,003,006,008,020,031` | QA L2 (Chờ duyệt) | [1], [5] |
| 3 | `heo_dau` (Heo Dâu Tây) | Uncommon | `heo_dau.svg`, procedural `leaf+spots` | Hồng đỏ đốm dâu, lá xanh | *Chưa có* / **Thiên nhiên (Mộc)** | *Chưa có* / Hồi phục / Nguyên liệu | Con: — / Mẹ: `BF-002,005,007,022` | QA L2 (Chờ duyệt) | [1], [4] |
| 4 | `heo_vang` (Heo Mơ Vàng) | Common | `heo_vang.svg`, procedural `flower` | Vàng kem, hoa nhỏ | *Chưa có* / **Ánh sáng / Đất** | *Chưa có* / Thu thập Vàng nhỏ | Con: — / Mẹ: `BF-002,004,020,024,033,045` | QA L2 (Chờ duyệt) | [3], [5] |
| 5 | `heo_xam` (Heo Đám Mây Xám) | Common | `heo_xam.svg`, procedural `fluffy+stripes` | Xám tròn, đuôi xù, hay ngủ | *Chưa có* / **Gió (Mây)** | *Chưa có* / Đỡ đòn chậm, Né nhẹ | Con: — / Mẹ: `BF-001,006,007` | QA L2 (Chờ duyệt) | [3], [5] |
| 6 | `heo_cam` (Heo Quýt Ngọt) | Common | `heo_cam.svg`, procedural `leaf+spots` | Cam rực, lá xanh trên đầu | *Chưa có* / **Thiên nhiên / Hỏa nhẹ** | *Chưa có* / Hồi năng lượng | Con: — / Mẹ: `BF-003,014` | QA L2 (Chờ duyệt) | [4], [5] |
| 7 | `heo_panda` (Heo Gấu Trúc) | Rare | `heo_panda.svg`, `panda_outfit.glb` | Trắng đen Gấu trúc + lá tre | *Chưa có* / **Thiên nhiên (Mộc)** | *Chưa có* / Đấu sĩ Võ thuật / Tanker | Con: `BF-001` / Mẹ: `BF-009,012` | **Đã duyệt (Batch 1)** | [1], [2] |
| 8 | `heo_matcha` (Heo Trà Xanh) | Uncommon | `heo_matcha.svg`, procedural `bow+sparkle` | Xanh matcha Nhật Bản + nơ | *Chưa có* / **Thiên nhiên (Mộc)** | *Chưa có* / Buffer / Thanh tẩy | Con: `BF-002` / Mẹ: `BF-010,014,021,024,033,042,043` | QA L2 (Chờ duyệt) | [1], [4] |
| 9 | `heo_socola` (Heo Sô-cô-la) | Uncommon | `heo_socola.svg`, procedural `hat_chef` | Nâu truffle + mũ đầu bếp | *Chưa có* / **Đất / Ẩm thực** | *Chưa có* / Chế biến / Tăng thể lực | Con: `BF-003` / Mẹ: `BF-011,015,021,025,026` | QA L2 (Chờ duyệt) | [1], [4] |
| 10 | `heo_nong_dan` (Heo Bác Nông Dân) | Rare | `heo_nong_dan.svg`, `models/heo_nong_dan_outfit.glb` | Nón rơm tuần tra chuồng | *Chưa có* / **Đất (Nông nghiệp)** | *Chưa có* / Thu hoạch + Bảo vệ chuồng | Con: `BF-004` / Mẹ: `BF-013,015,025,035` | **Đã duyệt (Baseline)** | [1], [2] |
| 11 | `heo_tieu_thu` (Heo Tiểu Thư Nơ Hồng) | Rare | `heo_tieu_thu.svg`, `tieu_thu_outfit.glb` | Nơ lụa hồng ngoại cỡ, quý tộc | *Chưa có* / **Ánh sáng** | *Chưa có* / Hồi phục / Duyên dáng | Con: `BF-005,008` / Mẹ: `BF-009,010,013,022,049` | **Đã duyệt (Batch 1)** | [1], [2] |
| 12 | `heo_bang_gia` (Heo Băng Giá) | Rare | `heo_bang_gia.svg`, `bang_gia_outfit.glb` | Pha lê xanh băng giá | *Chưa có* / **Băng (Ice)** | *Chưa có* / Làm chậm / Khống chế | Con: `BF-006,007` / Mẹ: `BF-011,012,031,032,038,041,057` | **Đã duyệt (Batch 1)** | [1], [2], [3] |
| 13 | `heo_thien_than` (Heo Thiên Thần) | Epic | `heo_thien_than.svg`, `thien_than_outfit.glb` | Cánh trắng + vòng hào quang | *Chưa có* / **Ánh sáng (Light)** | *Chưa có* / Healer / Hồi sinh | Con: `BF-009,010` / Mẹ: `BF-018,019,029,040,044` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 14 | `heo_ac_quy` (Heo Tiểu Ác Quỷ) | Epic | `heo_ac_quy.svg`, `ac_quy_outfit.glb` | Sừng quỷ + đuôi mũi tên | *Chưa có* / **Bóng tối + Lửa** | *Chưa có* / Sát thương bạo kích / Debuff | Con: `BF-011` / Mẹ: `BF-016,019,039` | **Đã duyệt (Batch 2A)** | [1], [2] |
| 15 | `heo_phi_hanh_gia` (Heo Phi Hành Gia) | Epic | `heo_phi_hanh_gia.svg`, `phi_hanh_gia_outfit.glb` | Mũ kính vũ trụ phi hành gia | *Chưa có* / **Vũ trụ / Điện** | *Chưa có* / Thám hiểm bản đồ xa / Laser | Con: `BF-012` / Mẹ: `BF-018,036,046` | QA L2 (Chờ duyệt) | [1], [2], [3], [4] |
| 16 | `heo_hoang_tu` (Heo Hoàng Tử) | Epic | `heo_hoang_tu.svg`, `hoang_tu_outfit.glb` | Vương miện vàng quý tộc | *Chưa có* / **Ánh sáng / Đất** | *Chưa có* / Buff toàn đội / Chỉ huy | Con: `BF-013` / Mẹ: `BF-017,023,027,030,035,037` | **Đã duyệt (Batch 2A)** | [1], [2], [3] |
| 17 | `heo_trung_thu` (Heo Đèn Lồng Trung Thu) | Epic | `heo_trung_thu.svg`, `trung_thu_outfit.glb` | Đèn lồng lễ hội trăng rằm | *Chưa có* / **Lửa / Ánh sáng** | *Chưa có* / Buff lễ hội / Đốt sáng | Con: `BF-014,015` / Mẹ: `BF-016,017,038,045` | QA L2 (Chờ duyệt) | [1], [4] |
| 18 | `heo_rong_lua` (Heo Hỏa Long Vương) | Legendary | `heo_rong_lua.svg`, `rong_lua_outfit.glb` | Vảy rồng rực cháy + cánh rồng | *Chưa có* / **Lửa (Fire)** | *Chưa có* / Pháp sư Hỏa / Sát thương diện rộng | Con: `BF-016` / Mẹ: `BF-034,040,043` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 19 | `heo_than_tai` (Heo Thần Tài Vàng Ròng) | Legendary | `heo_than_tai.svg`, `models/heo_than_tai_outfit.glb` | Mão Thần Tài Trung Hoa, râu, thỏi vàng | *Chưa có* / **Kim / Ánh sáng** | *Chưa có* / Tăng Vàng rơi từ Boss & Drop | Con: `BF-017` / Mẹ: `BF-034,044` | **Đã duyệt (Baseline)** | [1], [2], [4] |
| 20 | `heo_cau_vong` (Heo Kỳ Lân Cầu Vồng) | Legendary | `heo_cau_vong.svg`, `cau_vong_outfit.glb` | Kỳ lân sừng + cánh mây cầu vồng | *Chưa có* / **Ánh sáng / Gió** | *Chưa có* / Buff toàn diện / Thanh tẩy | Con: `BF-018,019` / Mẹ: `BF-032,036,052` | QA L2 (Chờ duyệt) | [1], [2], [3], [4] |
| 21 | `heo_shiba` (Heo Hóa Trang Cún Shiba) | Rare | `heo_shiba.svg`, `shiba_outfit.glb` | Cosplay Cún Shiba cam tai tam giác | *Chưa có* / **Đất** | *Chưa có* / Trinh sát nhanh / Truy tìm | Con: `BF-020` / Mẹ: `BF-023,030,051` | **Đã duyệt (Batch 1)** | [1], [2] |
| 22 | `heo_tra_sua` (Heo Trà Sữa Trân Châu) | Epic | `heo_tra_sua.svg`, `tra_sua_outfit.glb` | Đội nắp vòm + ôm ly trà sữa | *Chưa có* / **Nước / Ẩm thực** | *Chưa có* / Hồi năng lượng / Buff tốc | Con: `BF-021` / Mẹ: `BF-026` | QA L2 (Chờ duyệt) | [1], [3], [4] |
| 23 | `heo_mochi_dau` (Heo Bánh Mochi Dâu Tây) | Epic | `heo_mochi_dau.svg`, `mochi_dau_outfit.glb` | Nằm trong cốc kem mochi dâu | *Chưa có* / **Thiên nhiên / Ẩm thực** | *Chưa có* / Hồi HP / Tạo khiên mềm | Con: `BF-022` / Mẹ: `BF-027` | QA L2 (Chờ duyệt) | [1], [4] |
| 24 | `heo_meo_may_man` (Heo Mèo Thần Tài) | Legendary | `heo_meo_may_man.svg`, `meo_may_man_outfit.glb` | Maneki-neko chuông vàng + Koban | *Chưa có* / **Kim / Ánh sáng** | *Chưa có* / Tăng tỷ lệ rớt đồ hiếm | Con: `BF-023` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [4] |
| 25 | `heo_nu_hoang_tra_sua` (Heo Nữ Hoàng Trân Châu Vàng) | Legendary | `heo_nu_hoang_tra_sua.svg`, `..._outfit.glb` | Vương miện & trượng trân châu vàng | *Chưa có* / **Nước / Ẩm thực** | *Chưa có* / Hồi mana đội hình | Con: — *(Pass M1)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [4] |
| 26 | `heo_tien_hoa_anh_dao` (Heo Tiên Hoa Anh Đào) | Legendary | `heo_tien_hoa_anh_dao.svg`, `..._outfit.glb` | Cánh bướm trong suốt + vòng hoa anh đào | *Chưa có* / **Thiên nhiên / Gió** | *Chưa có* / Hồi máu diện rộng | Con: — *(Gacha S1)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 27 | `heo_phi_hanh_gia_meo` (Heo Phi Hành Gia Mèo) | Legendary | `heo_phi_hanh_gia_meo.svg`, `..._outfit.glb` | Mũ phi hành gia tai mèo ngân hà | *Chưa có* / **Vũ trụ / Điện** | *Chưa có* / Sát thương tốc độ cao | Con: — *(Gacha S1)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 28 | `heo_lan_su_rong` (Heo Lân Sư Rồng) | Epic | `heo_lan_su_rong.svg`, `lan_su_rong_outfit.glb` | Đội đầu lân đỏ vàng + trống hội | *Chưa có* / **Lửa** | *Chưa có* / Buff sĩ khí / Đánh trống choáng | Con: — *(Event)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 29 | `heo_tho_ngoc` (Heo Thỏ Ngọc Cung Trăng) | Legendary | `heo_tho_ngoc.svg`, `tho_ngoc_outfit.glb` | Tai thỏ trắng + trăng rằm bánh trung thu | *Chưa có* / **Ánh sáng (Trăng)** | *Chưa có* / Buff đêm / Giảm hồi chiêu | Con: — *(Event)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 30 | `heo_banh_macaron` (Heo Bếp Trưởng Macaron) | Rare | `heo_banh_macaron.svg`, `..._outfit.glb` | Mũ đầu bếp + bánh macaron dâu | *Chưa có* / **Đất / Ẩm thực** | *Chưa có* / Chế biến thức ăn chiến đấu | Con: `BF-024` / Mẹ: `BF-028,029` | **Đã duyệt (Batch 1)** | [1], [4] |
| 31 | `heo_ca_phe_sua` (Heo Cà Phê Sữa Đá) | Epic | `heo_ca_phe_sua.svg`, `ca_phe_sua_outfit.glb` | Lông nâu caramel + ly cà phê sữa đá | *Chưa có* / **Nước / Băng nhẹ** | *Chưa có* / Tăng tốc độ ra đòn (Haste) | Con: `BF-025,026` / Mẹ: `BF-028` | **Đã duyệt (Batch 2A)** | [1], [4] |
| 32 | `heo_hoang_de_banh_quy` (Heo Hoàng Đế Bánh Quy) | Legendary | `heo_hoang_de_banh_quy.svg`, `..._outfit.glb` | Áo choàng & vương miện bánh gừng | *Chưa có* / **Đất / Ẩm thực** | *Chưa có* / Thủ lĩnh nhánh Ẩm thực | Con: `BF-027,028` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [4] |
| 33 | `heo_may_keo_bong` (Heo Mây Kẹo Bông) | Epic | `heo_may_keo_bong.svg`, `..._outfit.glb` | Bồng bềnh như mây kẹo bông pastel | *Chưa có* / **Gió / Ẩm thực** | *Chưa có* / Giảm sát thương nhận vào | Con: — *(Gacha S2)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [4] |
| 34 | `heo_rong_vang_hoang_hon` (Heo Rồng Vàng Hoàng Hôn) | Legendary | `heo_rong_vang_hoang_hon.svg`, `..._outfit.glb` | Vảy rồng cam rực + hào quang hoàng hôn | *Chưa có* / **Lửa / Ánh sáng** | *Chưa có* / Xạ thủ Long tộc | Con: — *(Gacha S2)* / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 35 | `heo_thien_nga_trang` (Heo Thiên Nga Trắng) | Epic | `heo_thien_nga_trang.svg`, `..._outfit.glb` | Vương miện ngọc trai + cánh thiên nga | *Chưa có* / **Nước / Gió** | *Chưa có* / Né tránh & Hồi phục | Con: `BF-029` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 36 | `heo_su_tu_nho` (Heo Sư Tử Nhí) | Legendary | `heo_su_tu_nho.svg`, `su_tu_nho_outfit.glb` | Bờm sư tử cam vàng oai vệ | *Chưa có* / **Lửa / Đất** | *Chưa có* / Đấu sĩ cận chiến / Gầm | Con: `BF-030` / Mẹ: `BF-057` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 37 | `heo_chim_canh_cut` (Heo Chim Cánh Cụt) | Epic | `heo_chim_canh_cut.svg`, `..._outfit.glb` | Áo chim cánh cụt + khăn quàng cổ | *Chưa có* / **Băng / Nước** | *Chưa có* / Trượt băng gây sát thương | Con: `BF-031` / Mẹ: — | **Đã duyệt (Batch 2A)** | [1], [2] |
| 38 | `heo_ky_lan_bien` (Heo Kỳ Lân Biển Cả) | Mythic | `heo_ky_lan_bien.svg`, `ky_lan_bien_outfit.glb` | Sừng ngọc trai + vây cá tiên | *Chưa có* / **Nước (Thủy)** | *Chưa có* / Pháp sư Thủy triều | Con: `BF-032` / Mẹ: `BF-050,053` | QA L2 (Chờ duyệt) | [1], [2], [3], [4] |
| 39 | `heo_hoa_huong_duong` (Heo Hoa Hướng Dương) | Epic | `heo_hoa_huong_duong.svg`, `..._outfit.glb` | Vòng hoa hướng dương rạng rỡ | *Chưa có* / **Thiên nhiên + Ánh sáng** | *Chưa có* / Tia nắng / Hồi mana ban ngày | Con: `BF-033` / Mẹ: `BF-042,047` | **Đã duyệt (Batch 2A)** | [1], [2], [3] |
| 40 | `heo_hoang_dao_rong` (Heo Hoàng Đạo Kim Long) | Mythic | `heo_hoang_dao_rong.svg`, `..._outfit.glb` | Vảy kim long + ngọc châu | *Chưa có* / **Ánh sáng / Lửa** | *Chưa có* / Long ấn tăng bạo kích | Con: `BF-034` / Mẹ: `BF-056` | QA L2 (Chờ duyệt) | [1], [2], [3], [4] |
| 41 | `heo_tuong_quan` (Heo Tiểu Tướng Quân) | Epic | `heo_tuong_quan.svg`, `tuong_quan_outfit.glb` | Mũ giáp tướng quân + cờ chiến thắng | *Chưa có* / **Đất / Lửa** | *Chưa có* / Tiên phong / Tăng công đội | Con: `BF-035` / Mẹ: `BF-037` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 42 | `heo_vu_tru_tinh_van` (Heo Tinh Vân Vũ Trụ) | Celestial | `heo_vu_tru_tinh_van.svg`, `..._outfit.glb` | Lông tím ngân hà + tinh vân xoay | *Chưa có* / **Vũ trụ / Bóng tối nhẹ** | *Chưa có* / Khống chế trọng lực AoE | Con: `BF-036` / Mẹ: `BF-039,046,054` | QA L2 (Chờ duyệt) | [1], [2], [3], [4] |
| 43 | `heo_hiep_si` (Heo Hiệp Sĩ Hoàng Kim) | Epic | `heo_hiep_si.svg`, `hiep_si_outfit.glb` | Giáp vàng + khiên trái tim | *Chưa có* / **Ánh sáng / Đất** | *Chưa có* / Tanker bảo vệ đồng đội | Con: `BF-037` / Mẹ: `BF-041,054` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 44 | `heo_noel_tuyet` (Heo Ông Già Noel Tuyết) | Legendary | `heo_noel_tuyet.svg`, `noel_tuyet_outfit.glb` | Râu trắng + mũ Noel + túi quà | *Chưa có* / **Băng (Ice)** | *Chưa có* / Tặng buff ngẫu nhiên đồng đội | Con: `BF-038` / Mẹ: — | QA L2 (Chờ duyệt) | [1] |
| 45 | `heo_phu_thuy` (Heo Phù Thủy Bóng Đêm) | Epic | `heo_phu_thuy.svg`, `models/heo_phu_thuy_outfit.glb` | Nón phù thủy tím + đũa sao đêm | *Chưa có* / **Bóng tối (Dark)** | *Chưa có* / Pháp sư nguyền rủa & AoE | Con: `BF-039` / Mẹ: `BF-051` | **Đã duyệt (Baseline)** | [1], [2] |
| 46 | `heo_phuong_hoang` (Heo Phượng Hoàng Lửa) | Mythic | `heo_phuong_hoang.svg`, `phuong_hoang_outfit.glb` | Cánh chim lửa + đuôi phượng hoàng | *Chưa có* / **Lửa (Fire)** | *Chưa có* / Phượng Hoàng Niết Bàn (Hồi sinh) | Con: `BF-040` / Mẹ: `BF-047,059` | **Đã duyệt (Chủ DA)** | [1], [2], [3] |
| 47 | `heo_ky_si_bang` (Heo Kỵ Sĩ Băng Giá) | Epic | `heo_ky_si_bang.svg`, `ky_si_bang_outfit.glb` | Giáp pha lê băng + kiếm tuyết | *Chưa có* / **Băng (Ice)** | *Chưa có* / Đấu sĩ Đóng băng đơn mục tiêu | Con: `BF-041` / Mẹ: `BF-050,055` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 48 | `heo_than_rung` (Heo Thần Rừng Cổ Thụ) | Mythic | `heo_than_rung.svg`, `than_rung_outfit.glb` | Vương miện cành lá phát sáng | *Chưa có* / **Thiên nhiên (Mộc)** | *Chưa có* / Thủ lĩnh Rừng / Triệu hồi rễ cây | Con: `BF-042` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 49 | `heo_rong_ngoc` (Heo Rồng Ngọc Lục Bảo) | Epic | `heo_rong_ngoc.svg`, `rong_ngoc_outfit.glb` | Vảy ngọc lục bảo + sừng pha lê | *Chưa có* / **Thiên nhiên / Gió** | *Chưa có* / Chiến binh Long tộc hệ Mộc | Con: `BF-043` / Mẹ: `BF-049` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 50 | `heo_thien_su` (Heo Thiên Sứ Ánh Sáng) | Celestial | `heo_thien_su.svg`, `thien_su_outfit.glb` | Cánh thiên sứ vàng + hào quang thánh | *Chưa có* / **Ánh sáng (Light)** | *Chưa có* / Thủ lĩnh Thiên Giới / Giải trừ | Con: `BF-044` / Mẹ: `BF-048,056,058` | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 51 | `heo_ho_phach` (Heo Hổ Phách Cổ Đại) | Epic | `heo_ho_phach.svg`, `ho_phach_outfit.glb` | Lông mật ong trong suốt chứa tinh thể | *Chưa có* / **Đất (Earth)** | *Chưa có* / Hóa thạch / Khiên đá cứng | Con: `BF-045` / Mẹ: `BF-055` | **Đã duyệt (Batch 2A)** | [1], [2] |
| 52 | `heo_ngan_ha` (Heo Ngân Hà Vũ Trụ) | Celestial | `heo_ngan_ha.svg`, `ngan_ha_outfit.glb` | Dải sao tím xanh + hành tinh xoay | *Chưa có* / **Vũ trụ / Ánh sáng** | *Chưa có* / Thiên thạch AoE | Con: `BF-046` / Mẹ: `BF-048,052` | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 53 | `heo_thai_duong` (Heo Thái Dương Thần Thú) | Mythic | `heo_thai_duong.svg`, `thai_duong_outfit.glb` | Hào quang mặt trời vàng rực | *Chưa có* / **Lửa + Ánh sáng** | *Chưa có* / Thiêu đốt & Buff Công toàn đội | Con: `BF-047` / Mẹ: `BF-058,059` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 54 | `heo_chi_ton_vu_tru` (Heo Chí Tôn Khởi Nguyên) | Celestial | `heo_chi_ton_vu_tru.svg`, `..._outfit.glb` | Ngự trên ngân hà + vương miện tinh tú | *Chưa có* / **Vũ trụ / Ánh sáng** | *Chưa có* / Tuyệt kỹ Vụ Nổ Khởi Nguyên | Con: `BF-048` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 55 | `heo_ngoc_bich` (Heo Ngọc Bích Hoàng Gia) | Epic | `heo_ngoc_bich.svg`, `ngoc_bich_outfit.glb` | Lông xanh ngọc + trâm ngọc phương Đông | *Chưa có* / **Nước / Đất** | *Chưa có* / Kháng phép / Bảo hộ | Con: `BF-049` / Mẹ: `BF-053` | QA L2 (Chờ duyệt) | [1], [2] |
| 56 | `heo_huyen_thoai_rong_bang` (Heo Băng Long Chí Tôn) | Celestial | `heo_huyen_thoai_rong_bang.svg`, `..._outfit.glb` | Cánh pha lê tuyết + sừng băng long | *Chưa có* / **Băng (Ice)** | *Chưa có* / Đóng băng toàn sân | Con: `BF-050` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 57 | `heo_ho_ly_tinh` (Heo Hồ Ly Chín Đuôi) | Mythic | `heo_ho_ly_tinh.svg`, `models/heo_ho_ly_tinh_*.glb` | Tai cáo trắng hồng + 9 đuôi lửa lam | *Chưa có* / **Lửa lam / Tâm linh** | *Chưa có* / Mê hoặc Boss / Sát thương phép | Con: `BF-051` / Mẹ: — | **Đã duyệt (Baseline)** | [1], [2] |
| 58 | `heo_thien_ha_ky_lan` (Heo Thiên Hà Kỳ Lân) | Celestial | `heo_thien_ha_ky_lan.svg`, `..._outfit.glb` | Sừng pha lê ánh trăng + cánh sao băng | *Chưa có* / **Ánh sáng / Vũ trụ** | *Chưa có* / Xuyên giáp & Tốc đánh tối đa | Con: `BF-052` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 59 | `heo_tien_ca_ngoc` (Heo Tiên Cá Ngọc Trai) | Mythic | `heo_tien_ca_ngoc.svg`, `..._outfit.glb` | Đuôi tiên cá ngọc trai + vương miện san hô | *Chưa có* / **Nước (Water)** | *Chưa có* / Khúc Hát Biển Sâu (Heal + Shield) | Con: `BF-053` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 60 | `heo_chien_than_khong_gian` (Heo Chiến Thần Không Gian) | Celestial | `heo_chien_than_khong_gian.svg`, `..._outfit.glb` | Giáp năng lượng ánh sao + cánh tinh vân | *Chưa có* / **Điện / Vũ trụ** | *Chưa có* / Đấu sĩ Bùng nổ / Dịch chuyển | Con: `BF-054` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2] |
| 61 | `heo_huyen_vu` (Heo Huyền Vũ Băng Thạch) | Mythic | `heo_huyen_vu.svg`, `huyen_vu_outfit.glb` | Mai rùa ngọc bích cổ văn + băng tinh | *Chưa có* / **Nước + Đất / Băng** | *Chưa có* / Siêu Tanker Tứ Linh / Phản đòn | Con: `BF-055` / Mẹ: `BF-060` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 62 | `heo_hoang_kim_thanh_long` (Heo Hoàng Kim Thánh Long) | Celestial | `heo_hoang_kim_thanh_long.svg`, `..._dragon_form.glb` | Vảy vàng + sừng ngọc + **Biến hình Rồng V5.2** | *Chưa có* / **Gió / Lôi / Long khí** | *Chưa có* / Hóa Rồng Siêu Boss / Sát thương chuẩn | Con: `BF-056` / Mẹ: — | **Đã duyệt (Baseline V5.2)** | [1], [2] |
| 63 | `heo_bach_ho` (Heo Bạch Hổ Lôi Thần) | Mythic | `heo_bach_ho.svg`, `bach_ho_outfit.glb` | Lông bạch kim sọc sấm xanh | *Chưa có* / **Điện (Lôi) / Gió** | *Chưa có* / Sát thủ Tứ Linh / Chuỗi sét | Con: `BF-057` / Mẹ: `BF-060` | QA L2 (Chờ duyệt) | [1], [2], [3] |
| 64 | `heo_nu_than_anh_sang` (Heo Nữ Thần Ánh Sáng) | Celestial | `heo_nu_than_anh_sang.svg`, `..._outfit.glb` | Vương miện nhật quang + cánh thánh | *Chưa có* / **Ánh sáng (Light)** | *Chưa có* / Tổng buff bất tử tạm thời | Con: `BF-058` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 65 | `heo_chu_tuoc` (Heo Chu Tước Lửa Thiêng) | Mythic | `heo_chu_tuoc.svg`, `chu_tuoc_outfit.glb` | Lông cánh phượng lửa thiêng phương Nam | *Chưa có* / **Lửa (Fire)** | *Chưa có* / Pháp sư Tứ Linh / Bão lửa | Con: `BF-059` / Mẹ: — | QA L2 (Chờ duyệt) | [1], [2], [4] |
| 66 | `heo_thai_cuc_than_thu` (Heo Thái Cực Thần Thú) | Celestial | `heo_thai_cuc_than_thu.svg`, `..._outfit.glb` | Vòng Âm Dương Bát Quái Tứ Linh | *Chưa có* / **Ánh sáng + Bóng tối (Âm Dương)** | *Chưa có* / Boss cuối phe người chơi / Cân bằng | Con: `BF-060` / Mẹ: — | **Đã duyệt (Chủ DA)** | [1], [2] |

---

## 2. TỔNG QUAN & KIỂM KÊ 60 CÔNG THỨC LAI TẠO (`SEED_RECIPES` & `breeding_matrix.json`)

### 2.1. Tổng quan Cơ chế Vận hành Hiện tại (`server/src/simulation.ts:resolveBreeding`)
- **Trạng thái hoạt động:** Toàn bộ **`60/60` công thức đều đang hoạt động trong `SEED_RECIPES` (DB bảng `breeding_recipes`)** và khớp 100% với `breeding/genetics/breeding_matrix.json`.
- **Điều kiện lai tạo:** Cả 2 heo đạt giai đoạn `adult` (`growth_progress >= 100`), hết cooldown (`45s` Common → `30 phút` Celestial), đủ chỗ Chuồng hoặc Ổ Ấp. Hỗ trợ không phân biệt thứ tự A×B = B×A, **không kiểm tra giới tính (`M`/`F`)**, hỗ trợ mượn giống hàng xóm `Lai Ké` (tối đa `3` lượt/ngày).
- **Vật phẩm yêu cầu:** `19/60` công thức bắt buộc `requiresCatalyst = true` (`Thuốc Đột Biến Huyền Bí` giá `400G`). Các công thức còn lại cũng được dùng thuốc tùy chọn để tăng xác suất.
- **Xác suất thực tế trong code:**
  - Nếu khớp công thức: Tỷ lệ trúng công thức = **`72%`** (không thuốc) hoặc **`92%`** (có `catalyst_mutation`), cộng bonus Tình Bạn (`+5%` Bạn Thân / `+10%` Tri Kỷ) và Quản Gia (`+15%` trong Wave 219), tối đa **`99%`**. Nếu có nhiều công thức trùng cặp A+B, kết quả xoay theo `weight` (loài hiếm hơn được nhân nhẹ hệ số trọng số khi có bonus).
  - Nếu trượt công thức hoặc không có công thức: Kế thừa 100% từ Bố hoặc Mẹ theo chênh lệch độ hiếm `FALLBACK_HIGHER_RARITY_CHANCE_BY_GAP = [0.5, 0.25, 0.1, 0.04, 0.015, 0.005, 0.002]`.
- **Gen di truyền:** **`NOT IMPLEMENTED`** — Ngoài lưu tên `parentASpeciesId` và `parentBSpeciesId` lên bản ghi, không có bất kỳ cơ chế di truyền chỉ số, màu mắt, nguyên tố, bị động hay đột biến gen nào.

### 2.2. Bảng Kiểm Kê Đầy Đủ 60/60 Công Thức

| Mã | Bố / Mẹ A | Bố / Mẹ B | Đời Con (Độ Hiếm) | Catalyst | Weight | Ấp Trứng | Trạng thái | Ghi chú đánh giá Logic / Gen |
| :-: | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `BF-001` | `heo_sua` | `heo_xam` | `heo_panda` (`rare`) | Không | 65 | 300s | Hoạt động | **Trùng cặp với `BF-006`** |
| `BF-002` | `heo_dau` | `heo_vang` | `heo_matcha` (`uncommon`) | Không | 65 | 20s | Hoạt động | Chưa rõ logic Dâu + Mơ → Trà Xanh |
| `BF-003` | `heo_sua` | `heo_cam` | `heo_socola` (`uncommon`) | Không | 65 | 20s | Hoạt động | Khởi tạo nhánh Ẩm thực |
| `BF-004` | `heo_hong` | `heo_vang` | `heo_nong_dan` (`rare`) | Không | 65 | 300s | Hoạt động | Khởi tạo nhánh Nghề nghiệp/Đất |
| `BF-005` | `heo_hong` | `heo_dau` | `heo_tieu_thu` (`rare`) | Không | 65 | 300s | Hoạt động | Đa công thức với `BF-008` |
| `BF-006` | `heo_xam` | `heo_sua` | `heo_bang_gia` (`rare`) | Không | 50 | 300s | Hoạt động | **Trùng cặp với `BF-001`**; đa công thức với `BF-007` |
| `BF-007` | `heo_xam` | `heo_dau` | `heo_bang_gia` (`rare`) | Không | 60 | 300s | Hoạt động | Phi logic nguyên tố (Xám+Dâu → Băng) |
| `BF-008` | `heo_hong` | `heo_sua` | `heo_tieu_thu` (`rare`) | Không | 55 | 300s | Hoạt động | Đa công thức với `BF-005` |
| `BF-009` | `heo_tieu_thu` | `heo_panda` | `heo_thien_than` (`epic`) | Không | 60 | 1200s | Hoạt động | Đa công thức với `BF-010` |
| `BF-010` | `heo_tieu_thu` | `heo_matcha` | `heo_thien_than` (`epic`) | Không | 60 | 1200s | Hoạt động | Đa công thức với `BF-009` |
| `BF-011` | `heo_socola` | `heo_bang_gia` | `heo_ac_quy` (`epic`) | Không | 60 | 1200s | Hoạt động | Khởi nguồn nhánh Bóng tối/Lửa (hơi ngẫu nhiên) |
| `BF-012` | `heo_bang_gia` | `heo_panda` | `heo_phi_hanh_gia` (`epic`) | Không | 60 | 1200s | Hoạt động | Khởi nguồn nhánh Vũ trụ (thiếu kết nối nguyên tố) |
| `BF-013` | `heo_nong_dan` | `heo_tieu_thu` | `heo_hoang_tu` (`epic`) | Không | 60 | 1200s | Hoạt động | Nhánh Hoàng gia hợp lý |
| `BF-014` | `heo_cam` | `heo_matcha` | `heo_trung_thu` (`epic`) | Không | 55 | 1200s | Hoạt động | Đa công thức với `BF-015` |
| `BF-015` | `heo_nong_dan` | `heo_socola` | `heo_trung_thu` (`epic`) | Không | 60 | 1200s | Hoạt động | **Trùng cặp với `BF-025`** |
| `BF-016` | `heo_ac_quy` | `heo_trung_thu` | `heo_rong_lua` (`legendary`) | Không | 55 | 2700s | Hoạt động | Lửa × Đèn → Rồng Lửa (hợp lý) |
| `BF-017` | `heo_hoang_tu` | `heo_trung_thu` | `heo_than_tai` (`legendary`) | Không | 55 | 2700s | Hoạt động | Quý tộc × Lễ hội → Thần Tài (tốt) |
| `BF-018` | `heo_thien_than` | `heo_phi_hanh_gia` | `heo_cau_vong` (`legendary`) | Không | 55 | 2700s | Hoạt động | Đa công thức với `BF-019` |
| `BF-019` | `heo_thien_than` | `heo_ac_quy` | `heo_cau_vong` (`legendary`) | **Có** | 65 | 2700s | Hoạt động | Ánh sáng × Bóng tối nên cho Song Sinh thay vì Cầu Vồng |
| `BF-020` | `heo_vang` | `heo_sua` | `heo_shiba` (`rare`) | Không | 60 | 300s | Hoạt động | Vàng + Sữa → Thú cưng Shiba |
| `BF-021` | `heo_socola` | `heo_matcha` | `heo_tra_sua` (`epic`) | Không | 60 | 1200s | Hoạt động | Hợp chủ đề Ẩm thực |
| `BF-022` | `heo_tieu_thu` | `heo_dau` | `heo_mochi_dau` (`epic`) | Không | 60 | 1200s | Hoạt động | Hợp chủ đề Ẩm thực |
| `BF-023` | `heo_hoang_tu` | `heo_shiba` | `heo_meo_may_man` (`legendary`) | **Có** | 55 | 2700s | Hoạt động | **Trùng cặp với `BF-030`** (Cụm Thần tài/Thú) |
| `BF-024` | `heo_matcha` | `heo_vang` | `heo_banh_macaron` (`rare`) | Không | 60 | 300s | Hoạt động | **Trùng cặp với `BF-033`** |
| `BF-025` | `heo_socola` | `heo_nong_dan` | `heo_ca_phe_sua` (`epic`) | Không | 60 | 1200s | Hoạt động | **Trùng cặp với `BF-015`**; đa CT với `BF-026` |
| `BF-026` | `heo_socola` | `heo_tra_sua` | `heo_ca_phe_sua` (`epic`) | Không | 60 | 1200s | Hoạt động | Rất logic theo chủ đề Đồ uống |
| `BF-027` | `heo_hoang_tu` | `heo_mochi_dau` | `heo_hoang_de_banh_quy` (`legendary`) | Không | 55 | 2700s | Hoạt động | Đa công thức với `BF-028` |
| `BF-028` | `heo_ca_phe_sua` | `heo_banh_macaron` | `heo_hoang_de_banh_quy` (`legendary`) | **Có** | 65 | 2700s | Hoạt động | Kết hợp 2 món đồ uống/bánh rất hợp |
| `BF-029` | `heo_thien_than` | `heo_banh_macaron` | `heo_thien_nga_trang` (`epic`) | Không | 60 | 1200s | Hoạt động | Cánh trắng + thanh lịch |
| `BF-030` | `heo_hoang_tu` | `heo_shiba` | `heo_su_tu_nho` (`legendary`) | **Có** | 60 | 2700s | Hoạt động | **Trùng cặp với `BF-023`** |
| `BF-031` | `heo_bang_gia` | `heo_sua` | `heo_chim_canh_cut` (`epic`) | Không | 60 | 1200s | Hoạt động | Hợp hệ Băng |
| `BF-032` | `heo_cau_vong` | `heo_bang_gia` | `heo_ky_lan_bien` (`mythic`) | **Có** | 60 | 4500s | Hoạt động | Kỳ Lân + Băng → Kỳ Lân Biển (logic tốt) |
| `BF-033` | `heo_vang` | `heo_matcha` | `heo_hoa_huong_duong` (`epic`) | Không | 60 | 1200s | Hoạt động | **Trùng cặp với `BF-024`** |
| `BF-034` | `heo_rong_lua` | `heo_than_tai` | `heo_hoang_dao_rong` (`mythic`) | **Có** | 60 | 4500s | Hoạt động | Rồng + Hoàng kim → Kim Long (tuyệt vời) |
| `BF-035` | `heo_nong_dan` | `heo_hoang_tu` | `heo_tuong_quan` (`epic`) | Không | 60 | 1200s | Hoạt động | Khởi nguồn nhánh Chiến binh |
| `BF-036` | `heo_phi_hanh_gia` | `heo_cau_vong` | `heo_vu_tru_tinh_van` (`celestial`) | **Có** | 60 | 7200s | Hoạt động | Hợp lý (Vũ trụ) |
| `BF-037` | `heo_tuong_quan` | `heo_hoang_tu` | `heo_hiep_si` (`epic`) | Không | 65 | 1200s | Hoạt động | Tiến hóa nhánh Chiến binh |
| `BF-038` | `heo_bang_gia` | `heo_trung_thu` | `heo_noel_tuyet` (`legendary`) | **Có** | 60 | 2700s | Hoạt động | Băng + Lễ hội → Noel |
| `BF-039` | `heo_ac_quy` | `heo_vu_tru_tinh_van` | `heo_phu_thuy` (`epic`) | Không | 65 | 1200s | Hoạt động | **Cảnh báo:** lấy Celestial đẻ ra Epic! |
| `BF-040` | `heo_rong_lua` | `heo_thien_than` | `heo_phuong_hoang` (`mythic`) | **Có** | 60 | 4500s | Hoạt động | Lửa + Cánh → Phượng Hoàng |
| `BF-041` | `heo_bang_gia` | `heo_hiep_si` | `heo_ky_si_bang` (`epic`) | Không | 65 | 1200s | Hoạt động | Rất logic (Băng + Hiệp sĩ) |
| `BF-042` | `heo_hoa_huong_duong` | `heo_matcha` | `heo_than_rung` (`mythic`) | **Có** | 60 | 4500s | Hoạt động | Rất logic (Hệ Mộc/Thiên nhiên) |
| `BF-043` | `heo_rong_lua` | `heo_matcha` | `heo_rong_ngoc` (`epic`) | Không | 65 | 1200s | Hoạt động | **Cảnh báo:** Legendary đẻ ra Epic |
| `BF-044` | `heo_thien_than` | `heo_than_tai` | `heo_thien_su` (`celestial`) | **Có** | 60 | 7200s | Hoạt động | Ánh sáng + Vàng → Thiên Sứ (hợp lý) |
| `BF-045` | `heo_vang` | `heo_trung_thu` | `heo_ho_phach` (`epic`) | Không | 65 | 1200s | Hoạt động | Mơ Vàng + Đèn lồng → Hổ phách |
| `BF-046` | `heo_phi_hanh_gia` | `heo_vu_tru_tinh_van` | `heo_ngan_ha` (`celestial`) | **Có** | 60 | 7200s | Hoạt động | Rất logic (nhánh Vũ trụ) |
| `BF-047` | `heo_hoa_huong_duong` | `heo_phuong_hoang` | `heo_thai_duong` (`mythic`) | Không | 55 | 4500s | Hoạt động | Hướng Dương + Lửa → Thái Dương (rất hay) |
| `BF-048` | `heo_ngan_ha` | `heo_thien_su` | `heo_chi_ton_vu_tru` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Hợp nhánh Vũ trụ × Thiên giới |
| `BF-049` | `heo_rong_ngoc` | `heo_tieu_thu` | `heo_ngoc_bich` (`epic`) | Không | 60 | 1200s | Hoạt động | Hợp tông Ngọc bích |
| `BF-050` | `heo_ky_si_bang` | `heo_ky_lan_bien` | `heo_huyen_thoai_rong_bang` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Băng + Kỳ Lân Biển → Băng Long (tốt) |
| `BF-051` | `heo_phu_thuy` | `heo_shiba` | `heo_ho_ly_tinh` (`mythic`) | Không | 55 | 4500s | Hoạt động | Phép thuật + Thú họ Chó → Hồ Ly |
| `BF-052` | `heo_cau_vong` | `heo_ngan_ha` | `heo_thien_ha_ky_lan` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Hợp lý (Kỳ Lân + Ngân Hà) |
| `BF-053` | `heo_ky_lan_bien` | `heo_ngoc_bich` | `heo_tien_ca_ngoc` (`mythic`) | Không | 55 | 4500s | Hoạt động | Rất logic (Hệ Thủy) |
| `BF-054` | `heo_hiep_si` | `heo_vu_tru_tinh_van` | `heo_chien_than_khong_gian` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Chiến binh + Vũ trụ → Chiến Thần |
| `BF-055` | `heo_ky_si_bang` | `heo_ho_phach` | `heo_huyen_vu` (`mythic`) | Không | 55 | 4500s | Hoạt động | Băng + Đá → Huyền Vũ (rất tốt) |
| `BF-056` | `heo_hoang_dao_rong` | `heo_thien_su` | `heo_hoang_kim_thanh_long` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Kim Long + Thiên Sứ → Thánh Long |
| `BF-057` | `heo_su_tu_nho` | `heo_bang_gia` | `heo_bach_ho` (`mythic`) | Không | 55 | 4500s | Hoạt động | Sư tử + Băng → Bạch Hổ (thiếu yếu tố Lôi/Sét!) |
| `BF-058` | `heo_thien_su` | `heo_thai_duong` | `heo_nu_than_anh_sang` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Hợp nhánh Ánh sáng |
| `BF-059` | `heo_phuong_hoang` | `heo_thai_duong` | `heo_chu_tuoc` (`mythic`) | Không | 55 | 4500s | Hoạt động | Hợp nhánh Lửa/Thần điểu |
| `BF-060` | `heo_huyen_vu` | `heo_bach_ho` | `heo_thai_cuc_than_thu` (`celestial`) | **Có** | 50 | 7200s | Hoạt động | Huyền Vũ + Bạch Hổ → Thái Cực (thiếu Chu Tước/Thanh Long) |

---

## 3. BẢNG PHÂN LOẠI ĐA TRỤC: GIA TỘC × NGUYÊN TỐ × CHỦ ĐỀ (ĐỀ XUẤT TÁI TỔ CHỨC)

Hiện tại game chưa có hệ thống gắn nhãn đa trục; dưới đây là bảng tái tổ chức **66 giống heo hiện có** theo mô hình đa nhãn (một loài có thể thuộc nhiều nhóm):

### 3.1. Phân loại Theo 10 Gia Tộc (Clans — Hiện có & Tiềm năng)

| Gia tộc | Số loài thuộc về | Danh sách giống heo thuộc Gia tộc | Độ dày & Tiềm năng phát triển |
| :--- | :---: | :--- | :--- |
| **1. Long Tộc (Dragon)** | 6 | `heo_rong_lua`, `heo_rong_ngoc`, `heo_rong_vang_hoang_hon`, `heo_hoang_dao_rong`, `heo_huyen_thoai_rong_bang`, `heo_hoang_kim_thanh_long` *(+ `heo_lan_su_rong` lai)* | **Rất mạnh** — Đủ bậc Epic → Celestial, có Thanh Long V5.2 làm Thủ lĩnh. |
| **2. Tứ Linh & Thần Thú Phương Đông** | 7 | `heo_huyen_vu`, `heo_bach_ho`, `heo_chu_tuoc`, `heo_hoang_kim_thanh_long`, `heo_thai_cuc_than_thu`, `heo_ho_ly_tinh`, `heo_lan_su_rong` | **Rất mạnh** — Có tính bản sắc Việt/Á Đông rõ rệt, hợp làm phe Raid Boss. |
| **3. Thiên Giới & Ánh Sáng (Celestia)** | 8 | `heo_thien_than`, `heo_thien_su`, `heo_nu_than_anh_sang`, `heo_thai_duong`, `heo_cau_vong`, `heo_thien_ha_ky_lan`, `heo_thien_nga_trang`, `heo_tho_ngoc` | **Mạnh** — Áp đảo về số lượng Support/Healer/Light. |
| **4. Vũ Trụ & Tinh Vân (Cosmos)** | 5 | `heo_phi_hanh_gia`, `heo_phi_hanh_gia_meo`, `heo_vu_tru_tinh_van`, `heo_ngan_ha`, `heo_chi_ton_vu_tru` *(+ `heo_chien_than_khong_gian`)* | **Mạnh** — Có sẵn chuỗi tiến hóa Epic → Celestial cực rõ. |
| **5. Hoàng Gia & Chiến Binh (Kingdom)** | 6 | `heo_tieu_thu`, `heo_hoang_tu`, `heo_tuong_quan`, `heo_hiep_si`, `heo_ky_si_bang`, `heo_chien_than_khong_gian` *(+ `heo_ngoc_bich`)* | **Tốt** — Dễ đóng vai Tanker / Vanguard trong chiến đấu theo đội. |
| **6. Thiên Nhiên & Biển Cả (Nature/Aqua)** | 11 | `heo_dau`, `heo_cam`, `heo_panda`, `heo_matcha`, `heo_hoa_huong_duong`, `heo_than_rung`, `heo_tien_hoa_anh_dao`, `heo_chim_canh_cut`, `heo_ky_lan_bien`, `heo_tien_ca_ngoc`, `heo_huyen_vu` | **Rất mạnh** — Gắn trực tiếp được với Zone 3 Crop & Zone 4 Aqua. |
| **7. Gia Tộc Băng Tuyết (Frost)** | 5 | `heo_bang_gia`, `heo_chim_canh_cut`, `heo_noel_tuyet`, `heo_ky_si_bang`, `heo_huyen_thoai_rong_bang` | **Vừa đủ** — Rất sạch về hệ Băng từ Rare → Celestial. |
| **8. Ẩm Thực & Tiệm Bánh (Gourmet)** | 8 | `heo_sua`, `heo_socola`, `heo_matcha`, `heo_banh_macaron`, `heo_tra_sua`, `heo_mochi_dau`, `heo_ca_phe_sua`, `heo_hoang_de_banh_quy`, `heo_nu_hoang_tra_sua`, `heo_may_keo_bong` *(10 loài)* | **Đông nhất nhưng yếu về chiến đấu** — Nên gắn vai trò Buffer/Chế biến thức ăn & Buff trại. |
| **9. Tài Lộc & Lễ Hội (Fortune/Festival)** | 5 | `heo_trung_thu`, `heo_than_tai`, `heo_meo_may_man`, `heo_lan_su_rong`, `heo_tho_ngoc` | **Độc đáo** — Hợp cơ chế tăng tỷ lệ Drop/Gold trong Dungeon & Event. |
| **10. Bóng Tối & Ma Thuật (Shadow/Arcane)** | 3 | `heo_ac_quy`, `heo_phu_thuy`, `heo_ho_ly_tinh` *(+ `heo_thai_cuc_than_thu` Âm Dương)* | **THIẾU HỤT NGHIÊM TRỌNG** — Chỉ có 2–3 loài, chưa có thủ lĩnh Celestial thuần Bóng tối! |

### 3.2. Phân loại Theo Nguyên Tố (Elements) & Chủ Đề Thiếu Hụt

```mermaid
flowchart LR
  subgraph Elements["Phân Bố 8 Nguyên Tố Trên 66 Loài (Ước Lượng Theo Chủ Đề)"]
    E1["Ánh Sáng: 14 loài (Áp đảo)"]
    E2["Thiên Nhiên / Mộc: 11 loài"]
    E3["Lửa: 8 loài"]
    E4["Đất / Kim: 11 loài (Gồm Ẩm thực/Chiến binh)"]
    E5["Nước / Băng: 9 loài (4 Thủy + 5 Băng)"]
    E6["Vũ Trụ / Gió: 8 loài"]
    E7["Bóng Tối: 2 loài (Rất thiếu!)"]
    E8["Điện / Lôi: 1 loài duy nhất (Bạch Hổ - Rất thiếu!)"]
  end
```

- **Khoảng trống lớn về Chủ đề (Themes `NOT IMPLEMENTED` trong 66 loài):**
  - **Hải tặc (Pirate):** `0` loài *(mới có đề xuất `PROP-004` Hiệp Sĩ Hải Tặc)*.
  - **Ninja / Sát thủ (Ninja/Shadow):** `0` loài *(dù có Trà Xanh/Shiba/Hồ Ly phong cách Á Đông nhưng thiếu hẳn dòng Ninja)*.
  - **Robot / Cơ khí / Steampunk (Mecha/Tech):** `0` loài *(thiếu đối trọng công nghệ cho Vũ Trụ)*.
  - **Khủng long / Tiền sử (Dino/Primal):** `0` loài *(mới có `heo_ho_phach` Hổ phách đứng lẻ)*.
  - **Nguyên tố Điện (Lightning) & Bóng tối (Dark):** Gần như trống hoàn toàn (`heo_bach_ho` là loài duy nhất mang mầm Điện; Bóng tối mới có `heo_ac_quy` & `heo_phu_thuy`).


---

## 4. NHỮNG GIỐNG HEO TRÙNG LẶP HOẶC THIẾU ĐỊNH HƯỚNG

### 4.1. 5 Cụm Trùng lặp Ý tưởng / Chủ đề Đáng Lưu ý (Cần tái định vị vai trò, KHÔNG xóa bỏ)

| Cụm trùng lặp | Các loài liên quan | Vấn đề cụ thể | Hướng xử lý đề xuất (GDD) |
| :--- | :--- | :--- | :--- |
| **1. Cụm Trà sữa / Bánh ngọt (Quá đông)** | `heo_tra_sua`, `heo_nu_hoang_tra_sua`, `heo_ca_phe_sua`, `heo_mochi_dau`, `heo_banh_macaron`, `heo_hoang_de_banh_quy`, `heo_may_keo_bong` (7 loài + `socola`, `matcha`, `dau`) | Chiếm tới **~15% tổng Pokedex**, chủ yếu đến từ việc ra liên tiếp Banner/Pass chủ đề Tiệm Bánh & Trà Sữa; thiếu cá tính chiến đấu phân biệt. | Quy hoạch thành **Gia tộc Ẩm Thực (Gourmet)** làm **Support / Crafter**: tăng tốc chế biến thức ăn buff trước khi vào Dungeon hoặc Hồi thể lực / Mana. Riêng `tra_sua` → tiến hóa lên `nu_hoang_tra_sua`. |
| **2. Cụm Rồng Vàng / Hỏa Long** | `heo_rong_lua`, `heo_rong_vang_hoang_hon`, `heo_hoang_dao_rong` *(và `heo_hoang_kim_thanh_long`)* | `heo_rong_vang_hoang_hon` (Gacha S2) và `heo_hoang_dao_rong` (Mythic) trùng mô-típ "Rồng Vàng" và gần nhau về bảng màu cam/vàng. | Phân tách vai trò: `rong_lua` (Đấu sĩ Hỏa tuyến đầu) → `hoang_dao_rong` (Pháp sư Long ấn) → `hoang_kim_thanh_long` (Thánh Long tối thượng); chuyển `rong_vang_hoang_hon` thành **Xạ thủ Hoàng Hôn (Ranged DPS)**. |
| **3. Cụm Thần Tài / May Mắn** | `heo_than_tai`, `heo_meo_may_man` | Cả 2 cùng giữ vai trò "chiêu tài lộc", cùng mang aura `gold_coins`, thậm chí `heo_meo_may_man` không có nhánh tiến hóa tiếp theo. | Tách chỉ số: `heo_than_tai` chuyên **+Gold Drop**, còn `heo_meo_may_man` chuyên **+Luck / Rare Material Drop Rate** khi săn Boss. |
| **4. Cụm Phi Hành Gia & Vũ Trụ** | `heo_phi_hanh_gia`, `heo_phi_hanh_gia_meo`, `heo_vu_tru_tinh_van`, `heo_ngan_ha`, `heo_chi_ton_vu_tru` | `phi_hanh_gia_meo` (Gacha S1) trùng ý tưởng trực diện với `phi_hanh_gia` nhưng lại bị cô lập khỏi cây lai `Cosmos`. | Gắn `phi_hanh_gia_meo` thành **nhánh biến thể Sát thủ Tốc độ** hoặc công thức bí mật (Phi Hành Gia + Mèo Thần Tài). |
| **5. Cụm Thiên Thần / Ánh Sáng / Kỳ Lân** | `heo_thien_than`, `heo_thien_su`, `heo_nu_than_anh_sang`, `heo_cau_vong`, `heo_thien_ha_ky_lan` | Có tới 14 loài mang thiên hướng Ánh Sáng, dễ giẫm chân nhau ở vai trò Healer/Buffer. | Phân vai rõ: `thien_than` / `thien_su` = Healer & Giải hiệu ứng; `nu_than_anh_sang` = Khiên Bất Tử; `cau_vong` / `thien_ha_ky_lan` = Xuyên giáp & Buff tốc độ. |

### 4.2. Nhóm Thiếu Định hướng Chiến đấu / Vai trò (Nhóm [5])
- **4 loài Common (`heo_hong`, `heo_vang`, `heo_xam`, `heo_cam`) và 2 loài Uncommon (`heo_sua`, `heo_dau`):** Ngoại hình rất dễ thương cho Cozy Farm nhưng khi chuyển sang thế giới có **Chiến đấu & Săn Boss**, chúng hoàn toàn không có bản sắc kỹ năng.
- **Đề xuất:** Biến 6 loài khởi đầu thành **Phôi Tiến Hóa Gốc (Base Evolution Seeds)** hoặc **Heo Thuật Thu Thập / Sản Xuất** tại nông trại (ví dụ `heo_sua` sản xuất Sữa chế buff, `heo_xam` tiến hóa thành Heo Bão/Gió) để người chơi vẫn muốn giữ và nuôi chúng lâu dài.

---

## 5. BẢN ĐỒ CÁC NHÁNH LAI TẠO HIỆN TẠI (BREEDING TREE MAP)

Sơ đồ dưới đây thể hiện luồng đi thực tế từ 6 giống Shop nền (`G0`) qua 60 công thức đang chạy (`BF-001` → `BF-060`):

```mermaid
flowchart TD
  subgraph G0["G0: 6 Giống Shop Nền (Mua bằng Vàng)"]
    hong["heo_hong (Common)"]
    sua["heo_sua (Uncommon)"]
    dau["heo_dau (Uncommon)"]
    vang["heo_vang (Common)"]
    xam["heo_xam (Common)"]
    cam["heo_cam (Common)"]
  end

  subgraph G1["G1: Uncommon & Rare (F1)"]
    matcha["heo_matcha (BF-002)"]
    socola["heo_socola (BF-003)"]
    panda["heo_panda (BF-001)"]
    nongdan["heo_nong_dan (BF-004)"]
    tieuthu["heo_tieu_thu (BF-005,008)"]
    banggia["heo_bang_gia (BF-006,007)"]
    shiba["heo_shiba (BF-020)"]
    macaron["heo_banh_macaron (BF-024)"]
  end

  subgraph G2["G2: Nhánh Epic Chính (F2)"]
    thienthan["heo_thien_than (BF-009,010)"]
    acquy["heo_ac_quy (BF-011)"]
    phihanh["heo_phi_hanh_gia (BF-012)"]
    hoangtu["heo_hoang_tu (BF-013)"]
    trungthu["heo_trung_thu (BF-014,015)"]
    trasua["heo_tra_sua (BF-021)"]
    mochi["heo_mochi_dau (BF-022)"]
    caphe["heo_ca_phe_sua (BF-025,026)"]
    huongduong["heo_hoa_huong_duong (BF-033)"]
    tuongquan["heo_tuong_quan (BF-035)"]
    hiepsi["heo_hiep_si (BF-037)"]
    kysibang["heo_ky_si_bang (BF-041)"]
    hophach["heo_ho_phach (BF-045)"]
    canhcut["heo_chim_canh_cut (BF-031 - Cut)"]
    thiennga["heo_thien_nga_trang (BF-029 - Cut)"]
  end

  subgraph G3["G3: Nhánh Legendary & Cầu Nối"]
    ronglua["heo_rong_lua (BF-016)"]
    thantai["heo_than_tai (BF-017)"]
    cauvong["heo_cau_vong (BF-018,019)"]
    sutunho["heo_su_tu_nho (BF-030)"]
    meo["heo_meo_may_man (BF-023 - Cut)"]
    banhquy["heo_hoang_de_banh_quy (BF-027,028 - Cut)"]
    noel["heo_noel_tuyet (BF-038 - Cut)"]
  end

  subgraph G4["G4: Mythic & Tứ Linh / Thần Thoại"]
    kylanbien["heo_ky_lan_bien (BF-032)"]
    kimlong["heo_hoang_dao_rong (BF-034)"]
    phuonghoang["heo_phuong_hoang (BF-040)"]
    thanrung["heo_than_rung (BF-042 - Cut)"]
    thaiduong["heo_thai_duong (BF-047)"]
    holytinh["heo_ho_ly_tinh (BF-051 - Cut)"]
    tienca["heo_tien_ca_ngoc (BF-053 - Cut)"]
    huyenvu["heo_huyen_vu (BF-055)"]
    bachho["heo_bach_ho (BF-057)"]
    chutuoc["heo_chu_tuoc (BF-059 - Cut)"]
  end

  subgraph G5["G5: Celestial Tối Thượng (Endgame)"]
    tinhvan["heo_vu_tru_tinh_van (BF-036)"]
    nganha["heo_ngan_ha (BF-046)"]
    thiensu["heo_thien_su (BF-044)"]
    chiton["heo_chi_ton_vu_tru (BF-048)"]
    banglong["heo_huyen_thoai_rong_bang (BF-050)"]
    thienhakylan["heo_thien_ha_ky_lan (BF-052)"]
    chienthan["heo_chien_than_khong_gian (BF-054)"]
    thanhlong["heo_hoang_kim_thanh_long (BF-056 - V5.2)"]
    nuthan["heo_nu_than_anh_sang (BF-058)"]
    thaicuc["heo_thai_cuc_than_thu (BF-060)"]
  end

  subgraph ISO["7 Loài Độc Quyền Cô Lập (Không Công Thức)"]
    iso1["Pass/Gacha/Event: nu_hoang_tra_sua, tien_hoa_anh_dao, phi_hanh_gia_meo, lan_su_rong, tho_ngoc, may_keo_bong, rong_vang_hoang_hon"]
  end

  G0 --> G1 --> G2 --> G3 --> G4 --> G5
  G2 --> G5
  tinhvan -.->|"BF-039: Celestial lai ra Epic!"| phuthuy["heo_phu_thuy (Epic)"]
  phuthuy --> holytinh
  ronglua -.->|"BF-043: Legendary lai ra Epic!"| rongngoc["heo_rong_ngoc (Epic)"]
  rongngoc --> ngocbich["heo_ngoc_bich (Epic)"] --> tienca
```

---

## 6. NHỮNG KHOẢNG TRỐNG NGHIÊM TRỌNG TRONG HỆ THỐNG LAI TẠO

1. **4 Cặp Bố Mẹ Bị Trùng Công Thức (Gây Mâu thuẫn / Khó kiểm soát cho Người chơi):**
   - `heo_sua + heo_xam`: ra đồng thời `BF-001` (`heo_panda`, `w=65`) và `BF-006` (`heo_bang_gia`, `w=50`).
   - `heo_nong_dan + heo_socola`: ra đồng thời `BF-015` (`heo_trung_thu`, `w=60`) và `BF-025` (`heo_ca_phe_sua`, `w=60`).
   - `heo_hoang_tu + heo_shiba`: ra đồng thời `BF-023` (`heo_meo_may_man`, `w=55`, catalyst) và `BF-030` (`heo_su_tu_nho`, `w=60`, catalyst).
   - `heo_matcha + heo_vang`: ra đồng thời `BF-024` (`heo_banh_macaron`, `w=60`) và `BF-033` (`heo_hoa_huong_duong`, `w=60`).
   *Đánh giá:* Việc trùng cặp A+B không theo gen hay điều kiện môi trường (ngày/đêm, thời tiết, catalyst) làm người chơi muốn săn đích danh 1 loài bị phụ thuộc may rủi.
2. **7 Giống Con Có 2 Công Thức Khác Nhau Nhưng Không Có Khác Biệt Di Truyền:**
   - `heo_tieu_thu` (`BF-005/008`), `heo_bang_gia` (`BF-006/007`), `heo_thien_than` (`BF-009/010`), `heo_trung_thu` (`BF-014/015`), `heo_cau_vong` (`BF-018/019`), `heo_ca_phe_sua` (`BF-025/026`), `heo_hoang_de_banh_quy` (`BF-027/028`). Hiện dù lai theo công thức khó (`BF-019` cần Catalyst) hay công thức dễ (`BF-018`), con nở ra **chỉ số và gen y hệt nhau** → bất hợp lý.
3. **7 Giống Cô Lập Hoàn Toàn (0 Công thức ra, 0 Công thức làm Bố Mẹ):**
   - `heo_nu_hoang_tra_sua`, `heo_tien_hoa_anh_dao`, `heo_phi_hanh_gia_meo`, `heo_lan_su_rong`, `heo_tho_ngoc`, `heo_may_keo_bong`, `heo_rong_vang_hoang_hon`. Người chơi quay Gacha/Event xong không thể dùng chúng để lai tạo mở khóa nhánh hiếm mới.
4. **23 Giống Cụt Nhánh (Dead-End Leaves):**
   - Gồm 7 loài độc quyền trên + 16 loài cuối nhánh (`heo_meo_may_man`, `heo_hoang_de_banh_quy`, `heo_thien_nga_trang`, `heo_chim_canh_cut`, `heo_noel_tuyet`, `heo_than_rung`, `heo_ho_ly_tinh`, `heo_tien_ca_ngoc`, `heo_chu_tuoc`, và 7 Celestial). Trong đó đáng tiếc nhất là `heo_chu_tuoc` (Chu Tước) lại đứng cụt, không tham gia vào công thức `BF-060` (`heo_thai_cuc_than_thu`) cùng Huyền Vũ và Bạch Hổ!
5. **Nghịch Lý Giật Lùi Độ Hiếm & Phi Logic Nguyên Tố:**
   - `BF-039`: `heo_ac_quy` (`epic`) + `heo_vu_tru_tinh_van` (`celestial`) lại ra `heo_phu_thuy` (`epic`) — tốn Celestial đi lai để đẻ ra Epic!
   - `BF-043`: `heo_rong_lua` (`legendary`) + `heo_matcha` (`uncommon`) ra `heo_rong_ngoc` (`epic`) — hụt bậc từ Legendary xuống Epic.
   - Các công thức chưa gắn nguyên tố: `BF-007` (Mây Xám + Dâu Tây → Băng Giá), `BF-012` (Băng Giá + Gấu Trúc → Phi Hành Gia), `BF-057` (Sư Tử + Băng Giá → Bạch Hổ Lôi Thần — thiếu nguyên tố Sét!).
6. **Chưa có Công Thức Bí Mật Theo Điều Kiện (Secret Breeding Conditions):**
   - Toàn bộ 60 công thức đều là bảng tra tĩnh 1 điều kiện (`requiresCatalyst`). Chưa có công thức ẩn theo **Thời tiết** (`rain`/`snow`/`night` có sẵn trong `ambiance`!), theo **Nguyên liệu Boss**, hoặc **Đột biến Gen Lặn**.

---

## 7. ĐỀ XUẤT CẤU TRÚC HỆ THỐNG MỚI (GDD 2.0 — CHỜ PHÊ DUYỆT)

> ⚠️ **Lưu ý:** Toàn bộ mục này là **ĐỀ XUẤT KIẾN TRÚC** phục vụ thiết kế GDD 2.0; **KHÔNG sửa code hoặc thêm giống mới khi chưa được Chủ dự án duyệt**.

### 7.1. Kiến Trúc Sinh Vật 4 Lớp (Metadata Chuẩn Hóa Cho Mỗi Giống Heo)

1. **Lớp Định Danh & Phân Loại Đa Trục (`Species Taxonomy`):**
   - `primaryClan` + `secondaryClans[]` (10 Gia tộc: Long Tộc, Tứ Linh, Thiên Giới, Vũ Trụ, Hoàng Gia, Thiên Nhiên, Băng Tuyết, Ẩm Thực, Lễ Hội, Bóng Tối — mở rộng thêm Hải Tặc, Ninja, Cơ Khí, Khủng Long).
   - `elements[]` (`Fire`, `Water`, `Earth`, `Wind`, `Ice`, `Lightning`, `Light`, `Dark`, `Cosmos`).
   - `themes[]` (Cosplay / Cốt truyện / Nghề nghiệp).
2. **Lớp Vai Trò Chiến Đấu & Nông Trại (`Dual Role`):**
   - **Vai trò Nông trại (`Farm Trait`):** Tự động tăng sản lượng Crop (Nhóm Thiên nhiên), Aqua (Nhóm Biển), Chế biến (Nhóm Ẩm thực), Rơi Vàng/Đồ (Nhóm Tài lộc).
   - **Vai trò Chiến đấu (`Combat Class`):** `Tanker` (Đỡ đòn), `Warrior` (Đấu sĩ), `Mage` (Pháp sư AoE), `Assassin` (Sát thủ tốc độ), `Support/Healer` (Hồi phục/Buff). Mỗi loài có 1 Đòn Thường + 1 Kỹ năng Chủ động + 1 Bị động Gia tộc (`Clan Synergy`: ghép 2/3/4 heo cùng Gia tộc trong tổ đội để kích hoạt Aura đội hình).
3. **Lớp Hệ Thống Di Truyền Gen (`4-Slot Genetics`):**
   - Mỗi cá thể heo (thay vì chỉ là bản sao y hệt loài) sẽ mang 4 Gen di truyền từ Bố/Mẹ:
     - **Gen 1 – Gen Thân/Chủ (Dominant Species):** Quyết định hình hài loài (từ công thức hoặc kế thừa).
     - **Gen 2 – Gen Nguyên Tố Lặn (Elemental Trait):** Cho phép 1 bé *Heo Hiệp Sĩ* mang Gen Lửa hoặc Băng tùy theo Bố Mẹ, bổ sung +10–20% sát thương nguyên tố tương ứng!
     - **Gen 3 – Gen Đột Biến / Phẩm Chất (IV Grade: `C / B / A / S / SS`):** Chỉ số tiềm năng chiến đấu kế thừa trung bình cộng + đột biến ngẫu nhiên (giải quyết vấn đề 2 công thức đẻ ra cùng 1 loài — công thức khó `BF-019` hoặc có Catalyst cho sàn IV cao hơn hẳn!).
     - **Gen 4 – Gen Kỹ Năng Bị Động (Inherited Passive):** Truyền lại tối đa 1 kỹ năng phụ của bố hoặc mẹ (ví dụ: *Hút Máu* của Ác Quỷ truyền sang *Kỳ Lân*).
4. **Lớp Tiến Hóa Đa Giai Đoạn (`Evolution Chains`):**
   - Bổ sung cơ chế **Tiến hóa Bằng Nguyên Liệu Boss / Hồn Giống** (ví dụ: dùng bản sao trùng + Đá Nguyên Tố để tiến hóa `heo_tuong_quan → heo_hiep_si → heo_chien_than_khong_gian`, hoặc `heo_hong` thức tỉnh thành nhánh Nguyên Tố). Giúp các loài Common/Uncommon/Epic và bản sao trùng có giá trị thực tế.

### 7.2. Sơ Đồ Kết Nối Hệ Sinh Thái Mới (Lai Tạo ↔ Gen ↔ Bí Mật ↔ Boss ↔ Bản Đồ)

```mermaid
flowchart TB
  Map["Khám Phá Bản Đồ 6 Zone & Dungeon<br/>(Đêm Trăng, Bão Tuyết, Rừng Cổ, Đáy Biển, Zone 6)"] -->|"Gặp Quái / Boss Nguyên Tố"| Combat["Chiến Đấu Tổ Đội 4 Heo<br/>(Kích hoạt Clan Synergy & Khắc Hệ Nguyên Tố)"]
  Combat -->|"Săn Boss Rơi"| Mats["Nguyên Liệu & Xúc Tác Bí Mật<br/>(Vảy Hắc Long, Lõi Sét Bạch Hổ, Tinh Thể Vũ Trụ)"]
  Mats -->|"Chế Tạo / Nấu Ăn (Z3 Crop + Z4 Aqua)"| BuffFood["Bánh Buff Chiến Đấu & Đá Tiến Hóa"]
  Mats -->|"Ép vào Ổ Ấp Đặc Biệt"| SecretBreed["Công Thức Bí Mật (Secret Breeding)<br/>(Cặp Heo + Xúc Tác Boss + Thời Tiết Night/Snow/Rain)"]
  Breed["Lai Tạo Cơ Bản (60 Công Thức)"] -->|"Kế thừa 4-Slot Gen"| Genetics["Cá Thể Heo Đời Mới<br/>(IV S/SS + Gen Nguyên Tố + Passive Bố Mẹ)"]
  SecretBreed --> Genetics
  Genetics -->|"Lập Đội Mạnh Hơn"| Combat
  Genetics -->|"Đạt Ngưỡng Hiếm & IV Cao"| Sanctuary["Zone 5 Thánh Địa & Raid Boss Liên Minh"]
  BuffFood --> Combat
```

### 7.3. Đề Xuất Mở Rộng Các Nhánh/Gia Tộc Mới Trong Tương Lai (Chờ Duyệt GDD)
1. **Nhánh Bóng Tối / Ma Thuật (Dark Clan — Ưu tiên #1 vì mới có 2–3 loài):** Bổ sung Hắc Long / Ma Vương / Bóng Đêm để đối trọng với 14 loài Ánh Sáng và hoàn thiện cơ chế Âm Dương cho Thái Cực Thần Thú.
2. **Nhánh Điện / Lôi (Lightning Clan — Mới có 1 loài):** Dùng làm cầu nối cho `heo_bach_ho` (Bạch Hổ Lôi Thần) và phe Robot/Cơ Khí.
3. **Nhánh Hải Tặc (Pirate Theme — Khởi đầu từ `PROP-004`):** Kết nối trực tiếp với Zone 4 Aqua / Thủy chiến / Săn kho báu biển.
4. **Nhánh Ninja / Nhẫn Giả (Ninja Theme):** Mở rộng từ `heo_matcha`, `heo_shiba`, `heo_ho_ly_tinh` thành tổ đội Sát thủ tốc độ cao.
5. **Nhánh Robot / Cơ Khí (Mecha/Steampunk):** Mở rộng từ nhánh Vũ Trụ (`phi_hanh_gia`, `chien_than_khong_gian`) và Khai khoáng.
6. **Nhánh Khủng Long / Tiền Sử (Dino/Primal):** Mở rộng từ `heo_ho_phach` (Hổ Phách Cổ Đại) làm nhánh Tanker vật lý thuần.

### 7.4. Cơ Chế Công Thức Bí Mật (Secret Formulas — Không Phá Vỡ 60 Công Thức Cũ)
- **Kiểu 1 – Biến thể Thời tiết (dùng ngay `ambiance.weather / timeOfDay` đã có sẵn):** Tách 4 cặp bố mẹ trùng nhau hiện tại! Ví dụ: `heo_sua + heo_xam` vào ban ngày ra `heo_panda`, vào thời tiết **Tuyết (`snow`)** mới ra `heo_bang_gia` (vẫn giữ fallback nếu không dùng thời tiết để không làm gãy hướng dẫn cũ hoặc hiển thị gợi ý trong HeoDex).
- **Kiểu 2 – Lai Tạo Chéo Độc Quyền (`Event/Gacha Bridge`):** Cho phép 7 loài độc quyền (`tho_ngoc`, `lan_su_rong`, `rong_vang_hoang_hon`...) làm **bố mẹ bí mật** khi kết hợp với xúc tác Boss để mở nhánh Huyền Thoại ẩn.
- **Kiểu 3 – Hồn Tứ Linh Hợp Nhất:** Để mở khóa công thức nâng cấp hoặc thức tỉnh cho `heo_thai_cuc_than_thu`, cần sở hữu cả 4 Tứ Linh (`thanh_long`, `bach_ho`, `chu_tuoc`, `huyen_vu`) hoặc dùng xúc tác rơi từ Boss Tứ Linh.

---

## 8. DANH SÁCH CÁC GIỐNG CẦN GIỮ NGUYÊN THIẾT KẾ ĐÃ DUYỆT

TUYỆT ĐỐI bảo toàn 100% hình dáng, tỷ lệ, khuôn mặt, trang phục, màu sắc và GLB/SVG hiện có cho toàn bộ nhóm đã được phê duyệt (chỉ **gắn thêm lớp dữ liệu metadata Gia tộc / Nguyên tố / Chỉ số chiến đấu** lên trên, không sửa model):

1. **6 Thiết kế Baseline Chuẩn Quốc Gia (Khóa Tuyệt Đối):**
   - `heo_hong` (Heo Hồng Mũm Mĩm — `models/heo_hong.glb`)
   - `heo_nong_dan` (Heo Bác Nông Dân — `models/heo_nong_dan_outfit.glb`)
   - `heo_phu_thuy` (Heo Phù Thủy Bóng Đêm — `models/heo_phu_thuy_outfit.glb`)
   - `heo_than_tai` (Heo Thần Tài Vàng Ròng — `models/heo_than_tai_outfit.glb`)
   - `heo_ho_ly_tinh` (Heo Hồ Ly Chín Đuôi — `models/heo_ho_ly_tinh_base/outfit.glb`)
   - `heo_hoang_kim_thanh_long` (Heo Hoàng Kim Thánh Long **V5.2 Option A Final** — `models/heo_hoang_kim_thanh_long_dragon_form.glb`)
2. **2 Mẫu Đặc Biệt Chủ Dự Án Duyệt Riêng Sau Chỉnh Sửa:**
   - `heo_phuong_hoang` (Heo Phượng Hoàng Lửa)
   - `heo_thai_cuc_than_thu` (Heo Thái Cực Thần Thú)
3. **5 Loài Batch 1 Rare & 6 Loài Batch 2A Epic (`commit fc01548` — Đã Duyệt):**
   - Rare: `heo_panda`, `heo_tieu_thu`, `heo_bang_gia`, `heo_banh_macaron`, `heo_shiba`
   - Epic: `heo_ac_quy`, `heo_ca_phe_sua`, `heo_chim_canh_cut`, `heo_hoang_tu`, `heo_hoa_huong_duong`, `heo_ho_phach`
4. **47 Loài Còn Lại (Common/Uncommon + Batch 2B–5B + Pass/Event/Gacha):**
   - Giữ nguyên hình dáng hiện tại làm baseline kỹ thuật cho tới khi Chủ dự án quyết định nâng cấp lẻ bất kỳ loài nào (nếu có).

---

## 9. ĐỀ XUẤT KẾ HOẠCH PHÁT TRIỂN TIẾP THEO (CHỜ CHỦ DỰ ÁN PHÊ DUYỆT)

Không triển khai vào production khi chưa được Chủ dự án chọn phương án. Đề xuất lộ trình 5 giai đoạn an toàn (từ không phá vỡ hệ thống cũ → mở rộng sâu):

- **Giai đoạn 1 (Metadata & Pokedex 2.0 — Rủi ro thấp nhất):** Gắn thẻ `Clan` (10 gia tộc), `Element` (8 nguyên tố), `Role` và `Lore` riêng cho toàn bộ **66 giống heo hiện có**; hiển thị thẻ phân loại & bộ lọc trong `HeoDexModal`. *Giữ nguyên 100% 60 công thức và model 3D.*
- **Giai đoạn 2 (Tinh Chỉnh Hệ Thống Lai & Gen 4-Slot — Rủi ro trung bình):**
  - Thêm thuộc tính Di truyền Gen (IV Grade, Gen Nguyên Tố Lặn, Bị động kế thừa) vào bảng `user_pigs` để giải quyết vấn đề 7 đời con 2 công thức & tạo giá trị sưu tầm cá thể.
  - Gắn điều kiện phân biệt cho 4 cặp bố mẹ trùng nhau (ví dụ qua Thời tiết hoặc Xúc tác) và mở cầu nối cho 7 loài Độc quyền.
- **Giai đoạn 3 (Chế Biến Nông Sản & Hệ Thống Nguyên Liệu):** Liên kết Zone 3 Crop + Zone 4 Aqua thành nguồn chế tạo **Thức Ăn Chiến Đấu / Đá Nguyên Tố / Xúc Tác Công Thức Bí Mật**, thay vì chỉ in thẳng Vàng.
- **Giai đoạn 4 (Tổ Đội Chiến Đấu 4 Heo, Dungeon & Săn Boss Theo Zone):** Ra mắt chế độ PVE theo lượt / Auto-battle (4 heo lập đội hưởng Clan Synergy & Khắc Hệ Nguyên Tố) chiến Boss theo Zone (Boss Rừng Cổ ở Z3, Boss Thủy Quái ở Z4, Boss Hắc Ám ở Zone 6) để săn nguyên liệu chế đồ, đá tiến hóa và xúc tác công thức bí mật.
- **Giai đoạn 5 (Mở Rộng Các Gia Tộc & Chủ Đề Mới):** Sau khi hệ thống chiến đấu & gen vận hành ổn định, mở đợt sản xuất mới cho các nhánh đang thiếu nặng: **Bóng Tối (Dark)**, **Điện (Lightning)**, **Hải Tặc**, **Ninja**, **Robot/Cơ Khí**, **Khủng Long** (bắt đầu từ các concept `PROP-001..009` đã chuẩn bị).
