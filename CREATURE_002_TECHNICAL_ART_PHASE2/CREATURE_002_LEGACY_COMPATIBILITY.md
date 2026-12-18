# CREATURE-002 — ĐÁNH GIÁ TƯƠNG THÍCH HỆ THỐNG CŨ (`LEGACY COMPATIBILITY` — TASK H)

**Mã nhiệm vụ:** `CREATURE-002` — Task H *(Chỉ nghiên cứu, tuyệt đối không migration)*  
**Nguồn Kiểm chứng Thực tế:** `server/src/db.ts` · `server/src/seed.ts` · `shared/types.ts` · `client/public/models/` (`9` root GLBs + `53` outfit GLBs)  
**Trạng thái:** **`PASS`** *(Đã rà soát lại `CDEC-01` và đề xuất lộ trình ít rủi ro nhất, không chạm DB hay code cũ)*

---

## 1. Tài sản & Hệ thống Hiện hành Đã Kiểm chứng (`READ-ONLY`)

1. **Cơ sở dữ liệu SQLite (`server/src/db.ts` & `un-in.db`):**
   - `pig_species`: Lưu cố định `66` loài (`id`, `rarity`, `render_mode: 'modular' | 'special_skin'`, `visual_config_json`, `skin_image_url`, `buy_price_gold/gems`, `sell_price_gold`, `growth_seconds`).
   - `breeding_recipes`: Lưu `60` công thức lai cố định (`parent_a_species_id`, `parent_b_species_id`, `child_species_id`, `weight`, `requires_catalyst`).
   - `user_pigs` & `user_collection`: Lưu toàn bộ heo người chơi đang sở hữu tham chiếu khóa ngoại `FOREIGN KEY (species_id) REFERENCES pig_species(id)`, cùng lịch sử `first_discovered_at` và `count_owned_total` trong Sổ Sưu Tập hiện tại.
2. **Tài nguyên Đồ họa Đã Duyệt:**
   - `9` file root GLB (trong đó có **`heo_hoang_kim_thanh_long_dragon_form.glb`** V5.2 KTX2+Draco đã phê duyệt tuyệt đối), `53` outfit GLB, và hệ thống nhân vật `sculptedPig3d.ts` (`11.645` dòng).
   - **66 loài heo hiện tại không phải là "mẫu rác"**: mỗi loài mang đủ **Collection Identity** (vị trí trong sổ `user_collection`), **Gameplay Identity** (câu chuyện, sự kiện), **Breeding Identity** (`60` công thức tìm kiếm), **Rarity Identity** (`common → celestial` cân bằng giá bán/tăng trưởng), và **Quyền Sở hữu Thật của Người chơi** (`user_pigs`).

---

## 2. Đánh giá lại Quyết định `CDEC-01` từ `CREATURE-001`

Ở `CREATURE-001`, Phương án A của `CDEC-01` từng đề xuất coi `66` loài cũ chỉ là *Starter Templates* và dồn `53` outfit thành *Legacy Full-Body Skins*. **CREATURE-002 đánh giá lại nhận định này là QUÁ RỦI RO** nếu áp dụng cứng nhắc vì:
1. Gây cảm giác **"mất danh tính sưu tầm"** với người chơi cũ đã cày đủ bộ `66` loài trong `user_collection`.
2. Đứt gãy tức thời `60` công thức `breeding_recipes` đang chạy ổn định và được hướng dẫn trong game.
3. Gây nguy cơ xung đột khóa ngoại `FOREIGN KEY (species_id)` trên bảng `user_pigs` và phá hỏng **Golden Azure Dragon V5.2** nếu chuyển đổi cưỡng bức.

---

## 3. So sánh 3 Phương án Kết hợp & Đề xuất Lộ trình Ít Rủi ro Nhất (`P2DEC-01`)

| Phương án | Cơ chế Kết hợp Hệ cũ (66 Loài) & Hệ mới (Modular 3.0) | Giá trị Hệ cũ Được Bảo toàn | Mức Rủi ro |
| :--- | :--- | :--- | :---: |
| **PA 1: Chuyển đổi Cưỡng bức (`CREATURE-001 CDEC-01A` cũ)** | Biến 66 loài thành *Starter Templates* & chuyển 53 outfit thành Skin ngay. | Thấp (dễ làm người chơi cũ hụt hẫng mất sổ `66` loài chuẩn). | **CAO** |
| **PA 2: Đọc-chỉ Song song (`Dual-Track Legacy Preservation` — KHUYẾN NGHỊ)** | **Giữ nguyên 100% `66` loài cũ, `60` công thức và `Golden Azure Dragon V5.2`** làm **Nhánh Di sản / Classic Codex** (`originTrack = 'classic_species'`). Khi người chơi nuôi `Classic Pig`, toàn bộ visual, `render_mode`, giá bán, `rarity` và `user_collection` chạy nguyên bản không đổi 1 pixel.<br>Khi lai tạo nâng cao hoặc mở **Vườn Lai Tạo 3.0**, cá thể mới sinh ra theo nhánh **`Modular Creature 3.0`** (`originTrack = 'modular_3_0'`), đồng thời hệ thống **cấp thêm bản ghi DNA ánh xạ cho Classic Pig** *(ví dụ Classic Dragon vẫn là "Heo Thanh Long", nhưng mở khóa phép lai truyền Gen Rồng cho đời con 3.0 mà không biến mất khỏi Sổ Di sản)*. | **100% nguyên vẹn**: giữ nguyên Collection, Gameplay, 60 Recipes, Ownership, Rarity và toàn bộ asset/GLB đã phê duyệt. | **THẤP NHẤT** |
| **PA 3: Tách Game Mode riêng** | Đưa Modular 3.0 thành một chế độ / bản đồ riêng hoàn toàn (`Zone 6`), không cho lai với 66 loài cũ. | Cao cho 66 loài, nhưng chia cắt trải nghiệm và nhân đôi công chăm sóc chuồng. | **TRUNG BÌNH** |

### Nguyên tắc Bảo vệ Tuyệt đối Khi Triển khai Trong Tương lai (Chưa Thực hiện Migration)
1. **Không bao giờ xóa hoặc ghi đè `species_id`** của các cá thể đang tồn tại trong `user_pigs` hay `user_collection`.
2. **Bảo vệ nguyên bản `heo_hoang_kim_thanh_long_dragon_form.glb` V5.2** làm Form Thức Tỉnh độc quyền cho dòng Thanh Long Hoàng Kim (`P2DEC-01` & `CDEC-08`), không cố cắt rời thành modular parts.
3. Mọi thay đổi schema DB tương lai chỉ được phép dùng **cột bổ sung tùy chọn (`nullable modular_dna_json`)** thay vì sửa bảng cũ.
