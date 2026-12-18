# CREATURE-002 — NHẬT KÝ QUYẾT ĐỊNH CHỜ PHÊ DUYỆT (`DECISION LOG`)

**Dự án:** PIGORA WORLD  
**Mã nhiệm vụ:** `CREATURE-002` — Technical Art Prototype Phase 2  
**Chế độ:** `READ-ONLY` *(Không tự ý phê duyệt thay Chủ dự án, không chuyển sang implementation)*  
**Trạng thái:** **`PENDING OWNER APPROVAL`**

---

## Bảng 10 Quyết định Phase 2 (`P2DEC-01` → `P2DEC-10`) & Rà soát `CDEC-01`

| Mã | Chủ đề Quyết định | Phương án Đề xuất & Phân tích Ngắn | Phê duyệt của Chủ dự án |
| :--- | :--- | :--- | :--- |
| **`P2DEC-01`** *(Sửa `CDEC-01`)* | **Lộ trình Hội tụ `66` Loài Cũ & `Modular 3.0`** | **Khuyến nghị PA 2 (`Dual-Track Legacy Preservation`):** Giữ nguyên 100% `66` loài cũ, `60` công thức, `user_pigs`, `user_collection` và **Golden Azure Dragon V5.2** ở nhánh *Classic Codex*; triển khai `Modular Creature 3.0` song song cho các phép lai thế hệ mới mà không ép biến 66 loài thành Skin. | `[ ]` Duyệt PA 2 &nbsp; `[ ]` Chọn PA 1 / PA 3 &nbsp; `[ ]` Khác: `___` |
| **`P2DEC-02`** | **Chuẩn Mỹ thuật & Topology `Hero Pig` Phase 2** | **Khuyến nghị:** Khóa chuẩn `Cute Stylized Matte-Clay PBR` (`roughness 0.74–0.83`), mắt 3D bóng có 2 catchlight, miệng cười + lỗ mũi hõm thật, và **100% Pure-Quad (`0` cone, `0` cylinder, `0` n-gon)**. | `[ ]` Đồng ý &nbsp; `[ ]` Yêu cầu chỉnh thêm: `___` |
| **`P2DEC-03`** | **Chuẩn hóa 6 Lớp Taxonomy (`Layer A → F`)** | **Khuyến nghị:** Tách rạch ròi `Horns` (chỉ sừng giải phẫu) khỏi `Special Features` (cánh/vây sinh học), đẩy `Crown / Halo / Hat / Glasses` sang **Layer C (`inherited: false`)**, và tách `Skin/Coat` thành 3 trục (`palette`, `pattern`, `finish`). | `[ ]` Đồng ý &nbsp; `[ ]` Điều chỉnh: `___` |
| **`P2DEC-04`** | **Bộ Xương Chuẩn `PigoraQuadrupedRig_v1` (27 Xương)** | **Khuyến nghị:** Chấp thuận danh sách 27 xương cố định và yêu cầu mọi bộ phận modular tương lai phải map đúng thứ tự index xương này. | `[ ]` Đồng ý &nbsp; `[ ]` Điều chỉnh rig: `___` |
| **`P2DEC-05`** | **Bộ `10` Animation Cơ sở cho Shared Rig** | **Khuyến nghị:** Chấp thuận `Idle, Walk, Run, Eat, Sleep, Sit, Jump, Happy, Attack, WingFlutter` làm chuẩn kiểm định clearance tối thiểu (`50/50 PASS`) cho mọi part mới trước khi đưa vào game. | `[ ]` Đồng ý &nbsp; `[ ]` Thêm/sửa clip: `___` |
| **`P2DEC-06`** | **Quy tắc Đột biến (`3%` Toàn Cá thể vs Theo Bộ phận)** | **Chưa khóa cứng — Mời Chủ dự án chọn 1 trong 3 PA ở `MUTATION_REVIEW`:**<br>· **PA A:** Budget `3%` cho cả bé heo (tối đa 1 bộ phận từ Safe Pool).<br>· **PA B:** `0.3%` mỗi slot (`~2.96%` toàn con, cho phép đột biến kép cực hiếm).<br>· **PA C:** `1%` tự nhiên + `8–15%` qua Boss Catalyst. | `[ ]` PA A &nbsp; `[ ]` PA B &nbsp; `[ ]` PA C |
| **`P2DEC-07`** | **Chuẩn Đóng gói `Runtime SkinnedMesh Merge` + 2-Tier LOD** | **Khuyến nghị:** Áp dụng gộp hình học `MergedCoatSkinnedMesh` + `LOD0/LOD1` + `Distance-Tiered Animation Throttling` (đã chứng minh giảm `84.8%–88.8%` draw calls). | `[ ]` Đồng ý &nbsp; `[ ]` Khác: `___` |
| **`P2DEC-08`** | **Cổng Kiểm định Smartphone Thật Trước Production** | **Khuyến nghị (`Điều kiện bắt buộc`):** Trước khi cho phép code tích hợp vào game live, phải chạy `benchmark.html` của prototype trên **ít nhất 1 thiết bị iOS và 1 thiết bị Android tầm trung thật** để xác nhận nhiệt/FPS thực địa. | `[ ]` Đồng ý &nbsp; `[ ]` Bỏ qua bước điện thoại thật |
| **`P2DEC-09`** | **Phân tách Truyền thông Số Tổ hợp** | **Khuyến nghị:** Cấm dùng con số lý thuyết (`14.400.000` / `10.485.760`) làm con số đã sinh; truyền thông minh bạch giữa *Tổ hợp lý thuyết*, *Tổ hợp hợp lệ*, *Biến thể khác biệt rõ*, và *Cá thể thực sự đã tạo*. | `[ ]` Đồng ý &nbsp; `[ ]` Khác: `___` |
| **`P2DEC-10`** | **Quyết định Bước Tiếp Theo (`Phase 3` Pre-Integration hay Chỉnh tiếp Art)** | **Khuyến nghị:** Nghiệm thu `CREATURE-002` ở trạng thái **`CONDITIONAL PASS`** (chưa code vào game ngay); sau khi Chủ dự án chốt `P2DEC-01` → `P2DEC-09`, mới lập kế hoạch **tích hợp thử nghiệm nhánh cô lập** + test mobile thật. | `[ ]` Duyệt Phase 2 & giữ dừng &nbsp; `[ ]` Yêu cầu chỉnh sửa trước khi mở Phase 3 |

---

> **CAM KẾT AN TOÀN:** Tất cả các ô phê duyệt phía trên đều được để trống `[ ]`. Đội ngũ AI **tuyệt đối không tự phê duyệt** và **tuyệt đối không chuyển sang lập trình tính năng** khi chưa có chỉ thị tiếp theo từ Chủ dự án.
