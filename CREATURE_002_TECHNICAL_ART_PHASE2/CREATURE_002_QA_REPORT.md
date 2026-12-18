# CREATURE-002 — BÁO CÁO KIỂM ĐỊNH CHẤT LƯỢNG ĐỘC LẬP (`QA REPORT` — TASK G)

**Mã nhiệm vụ:** `CREATURE-002` — Task G (`Visual Quality Gate & Independent Verification`)  
**Phạm vi Kiểm tra:** Toàn bộ `72` GLB (`LOD0/LOD1`), `1` Shared Rig, `7` PBR Textures, `30` Offspring, Video `.webm`, `50` Clearance Checks và Benchmarks `1/10/20/40`  
**Kết luận QA Tổng hợp:** **`CONDITIONAL PASS`**

---

## 1. Bảng Kiểm định 10 Tiêu chuẩn `Visual Quality Gate` (Mục 9)

*(Điểm và trạng thái dựa hoàn toàn trên việc soi trực tiếp từng ảnh render `p2_01 → p2_10`, file JSON đo thực tế và video live — không tự chấm từ tưởng tượng).*

| # | Tiêu chí Quality Gate (Mục 9) | Trạng thái | Bằng chứng Trực tiếp & Nhận xét Trung thực |
| :-: | :--- | :---: | :--- |
| **1** | **Nhìn đẹp ở góc nhìn chính** | **PASS** | `p2_01` góc #1 & `p2_02`: Heo hồng matte-clay tròn trịa, mắt to bắt sáng 2 catchlights, mõm lỗ mũi thật và nụ cười rõ nét. |
| **2** | **Nhìn ổn ở góc bên** | **PASS** | `p2_01` góc #3 & `p2_06` góc #3: Cân đối cổ–vai–lưng, không hở cổ hay gãy dáng, chân trụ sát sàn `Y = 0`. |
| **3** | **Nhìn ổn từ phía sau** | **PASS** | `p2_01` góc #4 & `p2_06` góc #4: Mông tròn, đuôi xoắn / đuôi rồng bám chắc xương chậu, 2 cánh thiên thần cân xứng phía sau. |
| **4** | **Tỷ lệ đầu, thân và chân cân đối** | **PASS** | Tỷ lệ chibi hài hòa; cải thiện rõ rệt so với thân tách rời & chân chóp nón ở `CREATURE-001` (`p2_02`). |
| **5** | **Không có lỗi nối mesh** | **PASS** | `topology_report.json`: **`0` n-gons**, **`0` non-manifold edges**, `0` cone/cylinder trên toàn bộ `36` part × 2 LOD. *(Lưu ý minh bạch: đầu và thân là 2 lưới trượt chạm nhau có neck-collar blend chứ chưa hàn chung 1 vỏ lưới liên tục — đây là đặc trưng bắt buộc của mô hình modular thay thế từng phần).* |
| **6** | **Không có lỗi texture** | **PASS** | Sau khi sửa lỗi xuất `COLOR_0` trong Blender và đồng bộ `loadAsync` 7 ảnh PNG (`p2_01..p2_10`), không còn lỗi thiếu UV, đen mặt hay chớp nhựa bóng. `consoleErrors = 0`. |
| **7** | **Không có lỗi rigging** | **PASS** | Cả `72` GLB đều giữ đúng 27 xương `PigoraQuadrupedRig_v1` và vượt qua remap chỉ số xương `engine.mjs` không lỗi bind. |
| **8** | **Animation tự nhiên** | **PASS** | `animation_clearance_report.json`: **`50/50 PASS`** (sau khi sửa lỗi cắm chân xuống sàn ở `Sit`/`Sleep` vòng đầu). Video live `p2_05_shared_rig_animations_live.webm` mượt ở 10 clip. *(Lưu ý: đây là hoạt ảnh cứng/mềm chuẩn chibi trên prototype, chưa có mô phỏng rung lắc phụ kiện vật lý secondary spring physics như vạt áo dài).* |
| **9** | **Bộ phận lai ghép không phá hỏng hình thể** | **PASS** | `30/30` cá thể con trong `p2_07` & `p2_08` cùng tổ hợp `OFF-01` (`p2_06`) hợp lệ, không che mặt. *(Lưu ý thẩm mỹ ở `OFF-01`: tai thỏ đứng thẳng sát 2 gạc sừng rồng tạo cảm giác hơi nhiều phụ kiện trên đỉnh đầu khi nhìn nghiêng, dù không xuyên lưới).* |
| **10** | **Đạt hiệu suất mục tiêu** | **CONDITIONAL PASS** | Giảm draw calls **`-84.8%` → `-88.8%`** và giữ **`60 FPS`** ở Desktop & Mobile 4× CPU throttle; nhưng **chưa test trên GPU điện thoại Android/iOS thực tế** (`P2DEC-08`). |

---

## 2. Bảng Đánh giá Riêng 8 Khía Cạnh Chuyên môn (Mục 9)

| Khía cạnh Đánh giá | Trạng thái | Tóm tắt Phân tích QA Trung thực |
| :--- | :---: | :--- |
| **1. Geometry Quality** | **PASS** | `100%` Pure-Quad (`tris=0, ngons=0, nm=0` ở Blender), bề mặt SubD/quad-sphere mịn ở cận cảnh (`p2_01` #5 & `p2_03`). |
| **2. Silhouette** | **PASS** | Dáng pear/mochi dễ thương, khác biệt rõ giữa `Hero Pig`, `Azure Dragon`, `Seraphim Bunny`, `Amber Kitsune` (`p2_07`, `p2_08`). |
| **3. Face Appeal** | **PASS** | Cải thiện vượt bậc nhờ mắt nâu bóng sâu + 2 catchlight 3D + má hồng + mõm lỗ mũi thật + nụ cười. |
| **4. Material Quality** | **PASS** | Phân tách rõ độ nhám matte-clay (`~0.77`) cho da, pearl satin cho vảy rồng, kim loại cho vương miện và độ bóng (`0.05`) cho mắt. |
| **5. Rigging Quality** | **PASS** | 1 bộ xương 27 xương thống nhất chạy chung không vỡ trọng số vertex trên cả 5 cấu hình. |
| **6. Animation Quality** | **PASS** | Đủ 10/10 animation (`50/50 PASS` clearance, có video `.webm` 2.6 MB). |
| **7. Modular Compatibility** | **PASS** | 10 cặp × 3 con (`30` con) + tổ hợp bắt buộc `OFF-01` khớp socket + áp dụng tự động `Conflict Rules`. |
| **8. Runtime Performance** | **CONDITIONAL PASS** | Thành công trên Desktop RTX 3070 & Chrome Mobile 4× CPU (`54`–`99` draw calls cho `40` con); **cần benchmark thiết bị di động thật (`P2DEC-08`)** và bổ sung giới hạn LRU cho >40 con khi vào game. |
