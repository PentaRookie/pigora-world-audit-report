# CREATURE-002 — CHUẨN HÓA TAXONOMY BỘ PHẬN CƠ THỂ (`BODY PART TAXONOMY` — TASK B)

**Mã nhiệm vụ:** `CREATURE-002` — Task B  
**Tài liệu Cấu hình Nguồn:** [`prototype/config/part_taxonomy_registry.json`](./prototype/config/part_taxonomy_registry.json)  
**Trạng thái:** **`PASS`** *(Đã chuẩn hóa registry, tích hợp conflict rules vào `breeding_assembler.mjs` và kiểm chứng render 3D)*

---

## 1. Giải quyết Chồng lấn từ `CREATURE-001` (`Horns` vs `Special Features` & Đồ Trang trí)

Trong `CREATURE-001`, nhóm `Horns` từng chứa cả vương miện/hào quang và có nguy cơ lẫn với nhóm `Special Features`, đồng thời `Skin/Coat` gộp chung màu sắc, hoa văn lẫn chất liệu. **CREATURE-002 tái cấu trúc thành 6 Lớp Độc lập (`Layer A → F`)** để phân tách rạch ròi giữa **Di truyền Sinh học** và **Thẩm mỹ / Kinh tế**:

| Lớp Kiến trúc | Nhóm Bộ phận / Thuộc tính | Có Di truyền (`inherited`)? | Quy tắc Sửa đổi so với `CREATURE-001` |
| :--- | :--- | :---: | :--- |
| **A. Inherited Body Traits** | `head`, `ears`, `eyes`, `snout`, `body`, `legs`, `tail`, `horns` (`8` nhóm hình học) | **Có (`true`)** | Nhóm `horns` chỉ còn **sừng giải phẫu sinh học** (`horns_dragon_antler`, `horns_ram_curl`, `horns_unicorn_spiral`, `horns_none`). **Loại bỏ hoàn toàn** `crown`, `halo`, `hat`, `glasses` khỏi lớp này. |
| **B. Natural Special Features** | `special_features` (`spec_angel_wings`, `spec_dragon_wings`, `spec_water_fins`, `spec_none`) | **Có (`true`)** | Chỉ chứa **cơ quan sinh học đặc biệt** (cánh lông vũ, cánh rồng, vây thủy sinh, gai tự nhiên). Tách biệt tuyệt đối khỏi `horns` (trên đỉnh đầu) và `cosmetics`. |
| **C. Cosmetic Accessories** | `cosmetic_accessory` (`cos_royal_crown`, `cos_star_halo`, mũ, kính…) | **Không (`false`)** | Phụ kiện trang trí mặc ngoài. Hệ thống lắp ghép kiểm tra `assert.equal(def.inherited, true)` để cấm lọt vào DNA lai tạo. |
| **D. Clothing** | `clothing` (trang phục thân + `53` outfit GLB kế thừa) | **Không (`false`)** | Áo giáp, đồ nghề, trang phục sưu tầm không làm thay đổi phả hệ. |
| **E. Visual Effects** | `vfx_aura` (hào quang, hạt bay, vệt sáng nguyên tố) | **Không (`false`)** | Hiệu ứng hạt thuần GPU chạy độc lập trên `Root`/`Chest` socket. |
| **F. Skin / Coat Materials** | Tách 3 trục: **`palette`** (màu) · **`pattern`** (họa tiết) · **`finish`** (chất liệu) | **Phân tách rõ** | Màu nền + hoa văn bẩm sinh (`solid`, `spots`, `stripes`, `scales`, `stars`) tách khỏi **Skin thương mại (`Skin Override`)** và bề mặt PBR (`matte_clay`, `velvet_plush`, `pearl_scale`). |

### Vì sao giữ cấu trúc 6 Lớp (với 9 Slot Hình học Di truyền + 3 Trục Coat) thay vì ép đúng 10 mảng rời?
- Nếu giữ `Skin/Coat` như 1 slot hình học ngang hàng với `Head`/`Legs`, code merge và breeding rất dễ nhầm khi phân quyền Skin Cash Shop. Tách `F` thành **Material Layer (3 trục)** và tách `Cosmetics/Clothing/VFX` ra lớp `C/D/E` giúp `Runtime Geometry Merger` không bao giờ phải nạp lại hay phá cấu trúc DNA khi người chơi đổi Skin hoặc đội vương miện.

---

## 2. Chuẩn 9 Trường Metadata Bắt buộc Trên Mỗi Bộ phận

Mỗi phần tử trong `part_taxonomy_registry.json` (`36` bộ phận prototype + `2` slot rỗng `horns_none`, `spec_none`) đều khóa đủ **9 trường kiểm soát**:

| # | Trường Metadata | Mục đích Kỹ thuật & Kiểm chứng Thực tế | Ví dụ Thật trong `part_taxonomy_registry.json` |
| :---: | :--- | :--- | :--- |
| **1** | `partId` | Định danh duy nhất bất biến trong Registry & DB | `"horns_unicorn_spiral"`, `"spec_angel_wings"` |
| **2** | `category` | Phân loại slot giải phẫu hoặc cosmetic | `"horns"`, `"special_features"`, `"cosmetic_accessory"` |
| **3** | `compatibleRig` | Khóa cứng bộ xương tương thích trước khi bind | `"PigoraQuadrupedRig_v1"` |
| **4** | `socket` | Xương neo chính trên Shared Rig | `"Horn_Socket"`, `"Wing_L/R_01"`, `"Leg_Quad_4"` |
| **5** | `scaleRange` | Giới hạn tỷ lệ an toàn `[min, max]` chống vỡ khớp | `[0.90, 1.10]` |
| **6** | `rotationOffset` | Bù góc mặc định `[rx, ry, rz]` | `[0, 0, 0]` |
| **7** | `compatibilityRules` | Điều kiện tương thích (vd `torsoClearanceXMin: 0.23`, `snoutNonOcclusion: true`) | `{"biologicalWingOnly": true, "torsoClearanceXMin": 0.23}` |
| **8** | `conflictRules` | Quy tắc tự động xử lý va chạm khi 2 bộ phận đứng cùng | `["horns_unicorn_spiral:offset_crown_back_0.06"]`, `["horns_ram_curl:shift_ears_out_5deg"]` |
| **9** | `lodInfo` | Tam giác `LOD0`/`LOD1` và khoảng cách chuyển đổi (`9.0m`) | `{"lod0Tris": 864, "lod1Tris": 384, "switchDistM": 9.0}` |

---

## 3. Bằng chứng Thực thi Conflict Rules Trong Prototype

1. **`CFG-4` (`cos_royal_crown` + `ears_fox_pointed`):** Mũ vương miện được tách riêng sang **Layer C (`inherited: false`)** và gán vật liệu `PigoraCosmeticPBR`, giữ nguyên gen của cáo lai không bị nhiễm phụ kiện (`p2_04_rig_animations_sheet.png`).
2. **`horns_ram_curl` + `ears_rabbit_plush` (`PAIR-06`):** `engine.mjs` tự động nới offset trục X của tai thỏ thêm `+0.025m` mỗi bên khi cùng tồn tại với sừng cừu xoắn để tránh xuyên lưới.
3. **`horns_unicorn_spiral` + `cos_royal_crown`:** Quy tắc `offset_crown_back_0.06` đẩy vương miện lùi `-Z` phía sau sừng kỳ lân một cách có kiểm soát.
