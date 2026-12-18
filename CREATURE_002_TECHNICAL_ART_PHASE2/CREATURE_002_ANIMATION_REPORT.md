# CREATURE-002 — BÁO CÁO CHUYỂN ĐỘNG & KIỂM ĐỊNH ANIMATION (`ANIMATION REPORT` — TASK C)

**Mã nhiệm vụ:** `CREATURE-002` — Task C (`10 Animations x 5 Configs`)  
**Dữ liệu Kiểm toán:** [`prototype/data/animation_clearance_report.json`](./prototype/data/animation_clearance_report.json) · **Video Thật:** [`prototype/renders/p2_05_shared_rig_animations_live.webm`](./prototype/renders/p2_05_shared_rig_animations_live.webm) (`2,607,873 B`)  
**Trạng thái:** **`PASS`** *(Đạt **`50/50`** phép đo CPU-Skinned Clearance trên đủ 10 animation × 5 cấu hình hình thể)*

---

## 1. Danh sách 10 Animation Thực tế trên `PigoraQuadrupedRig_v1`

Tất cả 10 clip được keyframe trực tiếp trong Blender 5.3, đẩy ra `NLA Tracks` của `pigora_quadruped_shared_rig_v1.glb` và chạy đồng thời trên cả **5 cấu hình khác biệt (`CFG-1..CFG-5`)** qua `THREE.AnimationMixer`:

| # | Tên Clip | Thời lượng (`24 FPS`) | Mô tả Chuyển động Đã Kiểm chứng | Mục đích Gameplay |
| :-: | :--- | :---: | :--- | :--- |
| **1** | `Idle` | `24 frames (1.0s)` | Nhịp thở ngực nhẹ, vẫy tai, lắc nhẹ đuôi & nhấp nhô cánh | Trạng thái đứng nghỉ ở chuồng |
| **2** | `Walk` | `24 frames (1.0s)` | Dáng đi 4 chân chéo pha (`FL+BR` ↔ `FR+BL`) nhấc chân khỏi sàn `Y >= 0` | Di chuyển tự nhiên trong sân |
| **3** | `Run` | `16 frames (0.67s)` | Phi nước đại chibi bật nảy lưng, tai rạp nhẹ ra sau | Đuổi theo quà / chạy nhảy |
| **4** | `Eat` | `36 frames (1.5s)` | Cúi cổ & đầu xuống máng, nhai mõm (`Snout` rot) + vẫy đuôi vui | Cho heo ăn |
| **5** | `Sleep` | `40 frames (1.67s)` | Hạ thân êm xuống mặt cỏ (`Root +0.018m` để bàn chân không xuyên đất), tai rũ | Ngủ nghỉ / hồi thể lực |
| **6** | `Sit` | `32 frames (1.33s)` | Thu 2 chân sau gập về trước (`minFootY = +0.0591m`), 2 chân trước trụ đất | Nghỉ ngơi / chụp ảnh / Profile |
| **7** | `Jump` | `26 frames (1.08s)` | Nén lực → Bật vòng cung Parabol (`+0.26m`) + vung cánh → Tiếp đất êm | Nhảy vui / né đòn |
| **8** | `Happy` | `28 frames (1.17s)` | Bật nhảy đôi phấn khích, vẫy tai & vẫy đuôi tốc độ cao | Nựng heo / Fever / nở trứng |
| **9** | `Attack` | `26 frames (1.08s)` | Lấy đà ra sau → Húc đầu về trước + xòe cánh → Thu thế | Kỹ năng Dungeon / PvE |
| **10** | `WingFlutter` | `24 frames (1.0s)` | Lơ lửng nhẹ trên không (`+0.09m`), vỗ cánh biên độ lớn giữ khoảng hở ngoài thân | Hoạt ảnh đặc biệt loài có cánh |

---

## 2. Kết quả Kiểm định Va chạm Khớp (`50/50 PASS` Trong `animation_clearance_report.json`)

Engine mẫu chạy hàm `evaluateAnimationClearance()` lấy mẫu vertex biến hình thật (`SkinnedMesh.getVertexPosition`) ở các mốc `t = 0%, 25%, 50%, 75%` cho **tất cả 10 clip × 5 cấu hình (`50` phép kiểm tra)**:
- **Điều kiện Sàn Đất (`footPass`):** `minFootY >= -0.025m` (lưu ý ở vòng thử đầu `v1`, `Sit` và `Sleep` từng rớt xuống `-0.087m` & `-0.0292m` — `9` lỗi; đã sửa keyframe xương hông/chân sau ở `v2` để đạt **`50/50 PASS`**!).
- **Điều kiện Cánh (`wingPass`):** Với `CFG-3` & `CFG-5` có cánh, khoảng cách tối thiểu từ mặt cánh ra rìa thân (`wingClearanceM`) đạt từ **`+0.0194m` đến `+0.0655m`** — **0 trường hợp cánh xuyên vào thân**.

---

## 3. Bằng chứng Hình ảnh & Video Chuyển động Thực tế

### Bảng 10 Animation Thực tế trên 5 Cấu hình (`CFG-1 → CFG-5`)
![10 Animations on 5 Modular Configs](./prototype/renders/p2_04_rig_animations_sheet.png)

* **Video Live 60FPS Chạy Toàn bộ 10 Clips trên 5 Cấu hình Đồng thời:** Xem trực tiếp file [`p2_05_shared_rig_animations_live.webm`](./prototype/renders/p2_05_shared_rig_animations_live.webm) (`1280×720`, `2.6 MB`).
* **Lưu ý trung thực (Limitation):** Bộ animation này chứng minh khả năng *chia sẻ chung rig trên nhiều cấu hình thân/tai/sừng/đuôi/cánh*. Các chuyển động đặc thù tương lai (như cưỡi thú, leo trèo hoặc biến hình rồng dài V5.2) sẽ cần track animation riêng cho Form đó chứ không dùng chung rig 4 chân chibi.
