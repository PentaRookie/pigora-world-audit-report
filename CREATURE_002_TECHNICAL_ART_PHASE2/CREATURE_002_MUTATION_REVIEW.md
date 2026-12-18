# CREATURE-002 — RÀ SOÁT TOÁN TỔ HỢP & QUY TẮC ĐỘT BIẾN (`MUTATION REVIEW` — TASK E)

**Mã nhiệm vụ:** `CREATURE-002` — Task E  
**Dữ liệu Kiểm toán:** [`prototype/src/breeding_assembler.mjs`](./prototype/src/breeding_assembler.mjs) · [`prototype/data/offspring_30_test.json`](./prototype/data/offspring_30_test.json)  
**Trạng thái:** **`PASS`** *(Đã đính chính triệt để lỗi `144.000.000 → 14.400.000` và phân tích 3 phương án đột biến mà không tự ý khóa công thức cuối)*

---

## 1. Đính chính Bắt buộc Số Tổ hợp `CREATURE-001` (`144.000.000 → 14.400.000`)

Kiểm tra phép nhân của 10 nhóm trong `CREATURE-001`:
$$6 \times 5 \times 4 \times 4 \times 6 \times 10 \times 4 \times 5 \times 5 \times 5 = 14.400.000$$

Báo cáo `CREATURE-001` trước đây đã gõ nhầm thêm một số `0` thành `144.000.000`. **Đã trực tiếp đính chính** tại cả file repo và bản artifact của:
- [`docs/game_audit/creature_001/CREATURE_3.0_RARITY_DISCOVERY.md`](../creature_001/CREATURE_3.0_RARITY_DISCOVERY.md) (dòng 10)
- [`docs/game_audit/creature_001/CREATURE_3.0_TECHNICAL_ARCHITECTURE.md`](../creature_001/CREATURE_3.0_TECHNICAL_ARCHITECTURE.md) (dòng 14)

### Phân biệt Rạch ròi 4 Khái niệm Số lượng Tổ hợp (Cấm Dùng Số Lý thuyết để Quảng cáo)

| Cấp độ Thống kê | Bản chất | Số liệu ở `CREATURE-001` (44 parts) | Số liệu ở Prototype `CREATURE-002` (36 parts + 40 coats) |
| :--- | :--- | :---: | :---: |
| **1. Theoretical Combinations** | Tích Đề-các thuần túy mọi lựa chọn bất kể va chạm/giá trị | `14.400.000` | `262.144` hình học × `40` kiểu áo (`10.485.760`) |
| **2. Valid Combinations** | Sau khi áp `compatibilityRules` & `conflictRules` (loại các cặp bị cấm/xung đột không bù được) | Nhỏ hơn `14.4M` (chưa đếm đủ vì vương miện/hào quang bị lẫn vào gen) | `~262.144` hình học (do toàn bộ `36` part đều chung 1 rig & đã gắn quy tắc bù va chạm tự động) |
| **3. Visually Distinct Combinations** | Số tổ hợp **người chơi thực sự phân biệt được bằng mắt** (nhiều tai nhỏ/mõm nút hoặc màu gần nhau trông giống hệt nhau) | Chỉ bằng **một phần nhỏ** của tổ hợp lý thuyết | Tập hợp trung tâm nhìn rõ khác biệt nằm ở **Head × Body × Ears × Horns × Wings × Palette/Pattern** (`~12.000–30.000` cụm nhận diện rõ nét) |
| **4. Actually Generated Creatures** | Số cá thể **thực sự đã được sinh, lắp 3D và kiểm tra** trong prototype | **`24`** cá thể (`creatures_24.json`) | **`38`** cá thể (`8` bố mẹ + **`30` con** trong `offspring_30_test.json`) |

---

## 2. Kiểm định Xác suất Đột biến `3%` & 3 Phương án Kiến trúc (`P2DEC-06` Chờ Duyệt)

Nếu áp dụng tỷ lệ đột biến `p = 3%` (`0.03`) **độc lập cho từng nhóm trong 10 nhóm** thì xác suất một cá thể con dính **ít nhất 1 đột biến** là:
$$P(\ge 1\text{ mutation}) = 1 - (1 - 0.03)^{10} = 1 - 0.97^{10} \approx \mathbf{26.26\%}$$
Con số `26.26%` (hơn 1/4 số lần đẻ bị đột biến!) là **quá cao**, làm mất giá trị hiếm của đột biến và khiến người chơi khó đoán gen khi lai tạo. Vì vậy cần làm rõ **4 câu hỏi cốt lõi**:
1. Tính `3%` trên **mỗi bộ phận** hay **toàn cá thể**?
2. Có cho phép đột biến ở **mọi lần sinh sản** hay chỉ **khi có xúc tác / điều kiện huyết tộc**?
3. Đột biến tạo ra **bộ phận mới ẩn (`tier cao`)** hay chỉ **biến đổi trong các part đã đăng ký trên `part_taxonomy_registry.json`**?
4. Làm sao **ngăn đột biến sinh ra model lỗi / rách khớp**?

Dưới đây là **3 Phương án Thiết kế** (chưa khóa công thức cuối, trình Chủ dự án chọn tại **`P2DEC-06`**):

| Phương án | Cơ chế Tính & Ràng buộc An toàn Mesh | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- | :--- |
| **PA A: Global Per-Creature Budget (`3%` toàn cá thể)** | Mỗi lần lai roll **1 lần `3%` cho cả bé heo**. Nếu trúng -> chọn ngẫu nhiên **tối đa 1 slot** (thường là `Horns`, `Special Features`, `Eyes` hoặc `Coat Pattern`) để nâng cấp từ danh sách **Safe Mutation Pool** đã có sẵn trên `Rig`. | Dễ hiểu cho game thủ đúng như con số `3%` truyền thông; không bao giờ nổ hàng loạt đột biến mất kiểm soát; **0% lỗi mesh** vì chỉ bốc part đã qua Quality Gate. | Không tạo được đột biến kép tự nhiên (trừ khi dùng vật phẩm Boss xúc tác). |
| **PA B: Per-Part Scaled (`0.3%` mỗi slot → `~2.96%` toàn con)** | Mỗi slot giữ xác suất rất nhỏ `0.3%` (`1 - 0.997^{10} = 2.96%`), trong đó các cặp bố mẹ **cùng huyết tộc `>= 70%`** được nhân `1.5x` tại slot đặc trưng của huyết tộc đó. | Tổng tỷ lệ vẫn đúng `~3%` toàn cá thể; vẫn có xác suất cực hiếm (`~0.04%`) ra đột biến kép; gắn kết với cây huyết tộc. | Khó truyền đạt trực giác cho người chơi mới hơn PA A. |
| **PA C: Catalyst-Gated + Rare Wild Drift (`1%` tự nhiên + `8–15%` khi dùng Catalyst)** | Sinh sản thường chỉ có `1%` đột biến nhẹ (Coat/Eyes); đột biến hình thể hiếm (`Wings`/`Dragon Horns`) cần **vật phẩm Boss/Sự kiện** + kiểm tra `conflictRules` trước khi chốt gen. | Bảo vệ tuyệt đối kinh tế PvE/Boss Dungeon; biến đột biến thành phần thưởng săn Boss có chủ đích chứ không phải xổ số thuần túy. | Người chơi F2P ít xúc tác sẽ thấy ít bất ngờ ở giai đoạn đầu nếu không tặng mẫu thử. |

### Cơ chế Chống Đột biến Gây Lỗi Model (Áp dụng cho cả 3 PA)
- **Whitelist Pool Only:** Engine **tuyệt đối không** nội suy tự do vertex hoặc tự ghép tọa độ ngẫu nhiên; mọi kết quả đột biến **bắt buộc phải nằm trong `Safe Mutation Pool`** đã kiểm duyệt tương thích `PigoraQuadrupedRig_v1` và vượt qua hàm `validatePartsAssembly()` (`breeding_assembler.mjs`).
