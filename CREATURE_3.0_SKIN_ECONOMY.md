# PIGORA WORLD — CREATURE SYSTEM 3.0: HỆ THỐNG SKIN & THƯƠNG MẠI PHI PAY-TO-WIN (HỆ THỐNG E)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống E (`Skins & Cosmetics`)  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE VALIDATED`

---

## 1. Kiến trúc 6 Nhóm Skin Độc lập với Gene & Huyết tộc

Hệ thống Skin là lớp áo trang trí tách rời hoàn toàn khỏi cấu trúc sinh học (`bodyParts` + `bloodlines`):

| # | Nhóm Skin | Nguồn Sở Hữu | Mục tiêu Sản phẩm | Khả năng Tận dụng Tài sản Hiện có |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`Free Skins`** | Tân thủ, Hướng dẫn, Tủ đồ cơ bản | Tạo trải nghiệm cá nhân hóa ngay từ ngày đầu | Màu sắc & mũ rơm nông dân cơ bản |
| **2** | **`Event Skins`** | Sự kiện giới hạn (Trung Thu, Trăng Rằm, Tết) | Tăng tương tác ngắn hạn & giữ chân DAU | Tái sử dụng `heo_lan_su_rong`, `heo_tho_ngoc`, `heo_phu_thuy_outfit.glb` |
| **3** | **`Achievement Skins`** | Thành tựu dài hạn (VD: Khám phá 50 tổ hợp, Sưu tập đủ 8 Huyết tộc) | Vinh danh người chơi cày cuốc không nạp | Hào quang danh hiệu, mũ vương miện thành tựu |
| **4** | **`Rare Collection Skins`** | Gacha Token (`shared/gacha`), Trạm Đổi Sưu Tập, Thả Di Sản | Đầu ra kinh tế tuần hoàn giảm áp lực lạm phát | Bộ Skin *Hải Tặc*, *Ngọc Trai*, *Kỵ Sĩ* |
| **5** | **`Premium Skins`** | Cash Shop / Piggy Pass VIP (`shared/liveops.ts`) | **Nguồn doanh thu chính thay cho bán sức mạnh** | Skin thiết kế cao cấp kèm VFX/Hoạt ảnh nhàn rỗi riêng (giữ `0` chỉ số combat) |
| **6** | **`Seasonal Skins`** | Mùa Đông Giáng Sinh, Mùa Hè Biển Xanh, Hoa Anh Đào | Duy trì dòng tiền định kỳ theo quý/mùa | Tái sử dụng `heo_noel_tuyet_outfit.glb`, bộ Chibi Mùa 1–2 |

---

## 2. 4 Quy tắc Bất biến Bảo vệ Hệ thống (`Hard Guardrails`)

1. **Skin KHÔNG xóa hoặc ghi đè Gene:** Đeo *Skin Hải Tặc* lên cá thể có *Gen Rồng + Dragon Form* chỉ thay đổi lớp hiển thị cosmetic bên ngoài; `bodyParts` và `bloodlines` giữ nguyên `100%` (đã chứng minh bằng `assert.deepEqual` ở `creature_engine.mjs`).
2. **Skin KHÔNG thay đổi Phả hệ:** Con sinh ra từ cá thể đang mặc Skin vẫn thừa hưởng **10 bộ phận gốc & Huyết tộc gốc**, không thừa hưởng Skin mua bằng tiền.
3. **Skin KHÔNG làm mất Cá thể gốc:** Người chơi tháo Skin ra bất kỳ lúc nào để về lại hình hài lai tạo ban đầu.
4. **Skin KHÔNG tạo Lợi thế Chiến đấu Độc quyền (`0% Pay-to-Win`):** Tuyệt đối không cộng `ATK / HP / DEF / Speed / Crit` hay `+Tỷ lệ thắng Combat` cho bất kỳ Skin trả phí nào.

---

## 3. Chiến lược Kinh doanh Skin Bền vững (Thay cho Bán Sức mạnh)

- **Chuyển trọng tâm nạp tiền sang Mỹ thuật & Biểu cảm (`Cosmetic Economy`):**
  1. **Combo Cá nhân hóa 2 lớp:** Người chơi có thể kết hợp **Skin Trang phục** (VD: *Hải Tặc*) + **Hiệu ứng Theo mùa** (VD: *Tuyết rơi Giáng Sinh*) mà vẫn mang **Dragon Form** khi vào trận!
  2. **Tận dụng kho `53` Outfit GLB hiện có làm "Legacy Full-Body Skins":** Thay vì vứt bỏ 53 model trang phục của 66 loài cũ, chuyển hóa chúng thành **Legacy Wardrobe Skins** áp dụng được cho mọi cá thể Modular có cùng chuẩn `body_pig`!
  3. **Gói Chế tác & Khoan Trang trí (`Wardrobe Bundle`):** Bán bộ khung nền thẻ `Creature Profile`, hiệu ứng bước chân (`Trail VFX`), biểu cảm nhàn rỗi (`Idle Emote`) — giá trị cao với người chơi sưu tầm mà không làm lệch cân bằng Dungeon/PvP.
  4. **Kinh doanh Skin Trùng lặp / Chợ Sưu tầm (Nếu mở P2P sau này):** Chỉ cho phép giao dịch **Bản sao Cosmetic / Vé Đổi Skin** hoặc cá thể theo quy chuẩn thẩm mỹ (`CDEC-11`), không biến thành thị trường bán công cụ thắng trận.
