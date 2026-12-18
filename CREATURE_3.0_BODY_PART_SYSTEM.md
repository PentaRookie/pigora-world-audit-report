# PIGORA WORLD — CREATURE SYSTEM 3.0: HỆ THỐNG MODULAR BODY PARTS (HỆ THỐNG A)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống A (`Modular Body Parts`)  
**Tình trạng dữ liệu:** Kết hợp thiết kế hệ thống + Kiểm chứng trực tiếp trên **`44` GLB Modular thử nghiệm (`Blender 5.3`)** & `asset_registry.json`  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE ONLY`

---

## 1. Cấu trúc 10 Nhóm Thành phần Cơ thể (`10 Body Part Categories`)

Hệ thống không thiết kế từng giống heo cố định mà tách cơ thể sinh vật thành **10 mô-đun độc lập** kết nối theo chuẩn tọa độ **glTF Y-up**:

| # | Nhóm (`Category`) | Điểm Gắn (`Socket`) | Biến thể Ban đầu trong Thư viện Mẫu | Ghi chú Khả năng Mở rộng |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`Head` – Đầu** | `socket_head` *(gắn vào Root)* | `head_pig`, `head_dragon`, `head_rabbit`, `head_fox`, `head_lion`, `head_angel` | Không giới hạn số đầu mới (Phượng, Robot, Hải tặc...) |
| **2** | **`Ears` – Tai** | `socket_ears` *(con của Head)* | `ears_pig`, `ears_dragon`, `ears_rabbit`, `ears_fox`, `ears_lion` | Tự động ẩn/dịch vị trí qua `Conflict Rules` nếu đội mũ trùm |
| **3** | **`Eyes` – Mắt** | `socket_eyes` *(con của Head)* | `eyes_cute`, `eyes_fire`, `eyes_light`, `eyes_dark` | Dùng nhãn cầu 3D đa lớp (Sclera + Iris phát sáng + Highlight) |
| **4** | **`Snout` – Mõm** | `socket_snout` *(con của Head)* | `snout_pig`, `snout_dragon`, `snout_fox`, `snout_lion` | Tùy chỉnh chiều dài & lỗ mũi, khớp với từng hộp sọ |
| **5** | **`Body` – Thân** | `socket_body` *(Root)* | `body_pig`, `body_dragon`, `body_rabbit`, `body_fox`, `body_lion`, `body_angel` | Đóng vai trò khung chuẩn chứa Shared Rig |
| **6** | **`Skin/Coat` – Da & Lông** | Material Layer (`Shader/Texture`) | `coat_pink`, `coat_white`, `coat_jade_scale`, `coat_gold_scale`, `coat_crimson`, `coat_azure`, `coat_midnight`, `coat_emerald`, `coat_amber`, `coat_aurora` | Tách thành vật liệu/hoa văn phủ lên `body`/`head`/`legs`/`tail`, **không nhân đôi file GLB** |
| **7** | **`Legs` – Chân** | `socket_legs` *(con của Body)* | `legs_pig`, `legs_dragon`, `legs_rabbit`, `legs_lion` | Chân tiếp đất chính xác tại $y = 0$ (chống bay/chìm sàn) |
| **8** | **`Tail` – Đuôi** | `socket_tail` *(con của Body)* | `tail_pig`, `tail_dragon`, `tail_fox`, `tail_lion`, `tail_rabbit` | Điểm gắn phía sau xương chậu, tương thích animation vẫy đuôi |
| **9** | **`Horns` – Sừng / Mũ** | `socket_horns` *(con của Head)* | `horns_none`, `horns_dragon`, `horns_crown`, `horns_halo`, `horns_unicorn` | Có `Visual Priority` cao khi xử lý xung đột với `Ears` |
| **10** | **`Special Features` – Đặc điểm Đặc biệt** | `socket_special` *(con của Body)* | `spec_none`, `spec_dragon_wings`, `spec_angel_wings`, `spec_water_fins`, `spec_crystal_spikes` | Cánh, vây, gai, hào quang lưng — có rule dịch lùi tránh xuyên mai/vảy |

---

## 2. Quy tắc Lai tạo 10 Bộ phận & Ví dụ Thực tế (Mục 2.2)

### 2.1. Quy tắc Kế thừa Từng Bộ phận
Khi lai giữa Bố (`A`) và Mẹ (`B`):
1. **Phân phối tỉ lệ thừa hưởng tự nhiên hoặc có kỹ thuật tác động:**
   - **Tỉ lệ cân bằng (`50/50`):** Con nhận trung bình `5/10` đặc điểm từ Bố và `5/10` từ Mẹ.
   - **Khuynh hướng Trội (`80/20` hoặc `9/10`):** Có thể sinh cá thể nhận **`9/10` từ Bố và `1/10` từ Mẹ**, hoặc thậm chí **`10/10` toàn bộ ngoại hình** từ một phía *(nhưng vẫn giữ `creatureId`, `parentIds` và `Bloodlines` riêng!)*.
   - **Đột biến bộ phận mới (`De Novo / Item`):** Khi đạt điều kiện vật phẩm hoặc tỷ lệ nhỏ tự nhiên (`~3%` trong prototype), một bộ phận có thể nhảy sang biến thể hiếm chưa có ở bố mẹ.
2. **Không cần `speciesId` lập trình trước:** Bất kỳ tổ hợp hợp lệ nào của `10` bộ phận đều tự tạo thành một cá thể hoàn chỉnh nhờ **Data-Driven Assembler**.

### 2.2. Đối chiếu Ví dụ Mục 2.2 (Đã Dựng Thật thành Cá thể `CR-006` trong Prototype 3D)
* **Bố (`CR-001` — `10/10` Dragon):** Đầu Rồng (`head_dragon`), Tai Rồng (`ears_dragon`), Mắt Lửa (`eyes_fire`), Mõm Rồng (`snout_dragon`), Thân Rồng (`body_dragon`), Vảy Ngọc (`coat_jade_scale`), Chân Rồng (`legs_dragon`), Đuôi Rồng (`tail_dragon`), Sừng Rồng (`horns_dragon`), Cánh Rồng (`spec_dragon_wings`).
* **Mẹ (`CR-002` — Angel-Rabbit-Fox):** Đầu Thiên Sứ (`head_angel`), Tai Thỏ (`ears_rabbit`), Mắt Ánh Sáng (`eyes_light`), Mõm Heo (`snout_pig`), Thân Thiên Sứ (`body_angel`), Lông Trắng (`coat_white`), Chân Thỏ (`legs_rabbit`), Đuôi Cáo (`tail_fox`), Vương Miện (`horns_crown`), Cánh Thiên Sứ (`spec_angel_wings`).
* **Cá thể Con (`CR-006` — Thanh Thiên Long Mẫu 2.2):** Đầu Rồng + Tai Thỏ + Mắt Ánh Sáng + Mõm Heo + Thân Rồng + Lông Trắng + Chân Thỏ + Đuôi Rồng + Vương Miện + Cánh Thiên Sứ *(đã kiểm chứng ghép 3D thật trên WebGL tại `proto_02_same_parents_offspring.png`)*.

---

## 3. Cơ chế Kỹ thuật Ngăn Xuyên Khớp, Lệch Tỷ lệ & Biến dạng Animation (Mục 2.3)

Không được ghép ngẫu nhiên thiếu kiểm soát. Mỗi Body Part trong `Asset Registry` bắt buộc khai báo đủ **9 trường kiểm soát**:

| Trường Metadata | Ý nghĩa kỹ thuật | Ví dụ giá trị |
| :--- | :--- | :--- |
| `modelAsset` (`glb`) | Đường dẫn file GLB đơn bộ phận (Pivot tại tâm khớp gắn) | `./assets/parts/head_dragon.glb` |
| `socket` | Điểm gắn cha-con (`head`, `body`, `ears`, `horns`, `special`...) | `socket_head` |
| `position` | Tọa độ offset cục bộ `[x, y, z]` | `[0, 0.56, 0.34]` |
| `rotation` | Góc xoay Euler `[rx, ry, rz]` | `[0, 0, 0]` |
| `scale` | Tỷ lệ chuẩn hóa để không đầu to thân nhỏ | `[1, 1, 1]` |
| `compatibilityTags` | Nhãn tương thích hình học | `["dragon", "scaled", "standard_neck"]` |
| `animationCompatibility` | Bộ rig xương dùng chung tương thích | `["quadruped_cute_v1"]` |
| `visualPriority` | Độ ưu tiên khi 2 bộ phận tranh chấp 1 vùng | `10` (`Head` ưu tiên hơn `Ears`) |
| `conflictRules` | Luật tự động điều chỉnh/ẩn khi gặp cặp xung đột | `RULE_RABBIT_EARS_HALO` |

### Bảng Giải pháp 6 Lỗi Hình học 3D Bắt buộc

| Lỗi thường gặp | Nguyên nhân | Giải pháp trong Hệ thống Modular 3.0 |
| :--- | :--- | :--- |
| **1. Mô hình xuyên vào nhau** *(VD: Cánh thiên sứ xuyên vảy lưng Rồng; Tai thỏ xuyên Hào quang)* | Gắn cứng cùng 1 tọa độ cho mọi kích thước thân/đầu | Áp dụng **`conflictRules`**: nếu `body === body_dragon` và gắn cánh → tự động dịch `socket_special` lùi `-0.04m` (`[0, 0.18, -0.10]`); nếu `ears === ears_rabbit` + `horns_halo` → nâng `horns` lên `y = 0.34`. |
| **2. Bộ phận sai tỷ lệ** | Asset từ nhiều nguồn không cùng thước đo | Chuẩn hóa mọi GLB ở Blender về **Shared Unit Scale** (`torso radius ≈ 0.34m`, pivot tại `(0,0,0)`); `Registry` lưu hệ số `scale` tinh chỉnh theo từng cặp. |
| **3. Cánh gắn sai vị trí** | Không phân biệt điểm tựa lưng của thân ngắn (`rabbit`) vs thân dài (`dragon`) | Tách `socket_special` làm **con của `body`** kèm offset theo từng `body_*` thay vì gắn ở World Origin. |
| **4. Đầu không tương thích với cổ** | Độ cao/rộng cổ thay đổi theo giống | Khớp `head` vào `socket_head` trên khung chuẩn `[0, 0.56, 0.34]` với phần gáy/cổ bo tròn ngập nhẹ vào vai `15%` để không bị hở cổ khi lắc đầu. |
| **5. Chân không tương thích với thân** | Chân dài/ngắn làm thân bay lơ lửng hoặc chìm xuống đất | Neo đáy bàn chân của mọi `legs_*` tại $y_{\text{world}} = 0$, và đặt `body` ở `y = 0.44` phù hợp chiều dài chân chuẩn (`0.22m–0.26m`). |
| **6. Hoạt ảnh (`Animation`) bị biến dạng** | Mỗi part dùng rig xương khác nhau hoặc scale non-uniform | Ép tất cả dùng **1 Shared Rig (`quadruped_cute_v1`)**; gắn phụ kiện cứng (`Headgear`, `Wings`, `Snout`) bằng **Bone Attachment** thay vì skinning biến dạng chéo. |

---

## 4. Trích đoạn `Asset Registry` Mẫu (Từ Prototype `asset_registry.json`)

```json
{
  "sockets": {
    "head": { "pos": [0, 0.56, 0.34], "rot": [0, 0, 0], "scale": [1, 1, 1] },
    "special": { "pos": [0, 0.16, -0.06], "parentSocket": "body" }
  },
  "conflictRules": [
    {
      "id": "RULE_DRAGON_BODY_WINGS_BACK",
      "if": { "body": "body_dragon", "special": ["spec_angel_wings", "spec_dragon_wings"] },
      "adjust": { "special": { "pos": [0, 0.18, -0.10], "scale": [1.08, 1.08, 1.08] } }
    },
    {
      "id": "RULE_RABBIT_EARS_HALO",
      "if": { "ears": "ears_rabbit", "horns": "horns_halo" },
      "adjust": { "horns": { "pos": [0, 0.34, -0.04] } }
    }
  ]
}
```
