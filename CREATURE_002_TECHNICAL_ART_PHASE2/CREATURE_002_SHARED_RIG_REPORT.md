# CREATURE-002 — BÁO CÁO HỆ THỐNG XƯƠNG DÙNG CHUNG (`SHARED RIG REPORT` — TASK C)

**Mã nhiệm vụ:** `CREATURE-002` — Task C (`Shared Rig Architecture`)  
**Asset Nguồn:** [`prototype/assets/rig/pigora_quadruped_shared_rig_v1.glb`](./prototype/assets/rig/pigora_quadruped_shared_rig_v1.glb) (`185,264 B`)  
**Trạng thái:** **`PASS`** *(Đã chứng minh bind chung 1 Skeleton 27 xương trên 5 cấu hình hình thể khác biệt và merge SkinnedMesh runtime)*

---

## 1. Kiến trúc Chuẩn `PigoraQuadrupedRig_v1` (27 Xương Thứ tự Cố định)

Để mọi bộ phận modular (`Head`, `Ears`, `Snout`, `Eyes`, `Body`, `Legs`, `Tail`, `Horns`, `Wings`, `Cosmetics`) dùng chung một bộ chuyển động mà không cần rig lại từng cá thể, toàn bộ `72` file `.glb` và file rig chuẩn đều giữ nguyên **cùng một danh sách `27` xương theo đúng thứ tự index (`0 → 26`)**:

| Index | Tên Xương | Xương Cha | Vị trí Đầu (`Blender X, Y, Z`) | Vai trò / Bộ phận neo chính |
| :---: | :--- | :--- | :---: | :--- |
| `0` | `Root` | `None` | `(0.00, 0.00, 0.00)` | Tâm sàn chạm đất (`Y = 0` trong Three.js) |
| `1–3` | `Pelvis → Spine → Chest` | `Root` | `(0, 0.08→-0.05, 0.25→0.27)` | Nhún thân, thở, uốn lưng khi chạy/nhảy |
| `4–5` | `Neck → Head` | `Chest` | `(0, -0.14→-0.18, 0.33→0.42)` | Nối mượt đầu-thân (`w_head` blend `Head/Neck`), gật/cúi ăn |
| `6–7` | `Ear_L`, `Ear_R` | `Head` | `(±0.18, -0.16, 0.64)` | Rung lắc tai heo, tai thỏ dài, tai cáo, vây tai rồng |
| `8–10` | `Snout`, `Eye_L`, `Eye_R` | `Head` | `(-0.42..-0.40 Y)` | Cử động mõm khi ăn (`Eat`), chớp/nghiêng mắt theo đầu |
| `11` | `Horn_Socket` | `Head` | `(0.00, -0.18, 0.71)` | Sừng giải phẫu & phụ kiện đầu |
| `12–19` | `Leg_FL/FR/BL/BR_Upper → Lower` | `Chest` / `Pelvis` | `(±0.135, ±0.135/0.145, 0.16→0.00)` | Dáng đi 4 chân chéo pha, co gối nhảy, thu chân ngồi |
| `20–22` | `Tail_01 → Tail_02 → Tail_03` | `Pelvis` | `(0, 0.27→0.47, 0.28→0.36)` | Vẫy đuôi xoắn heo, đuôi cáo bông, đuôi rồng |
| `23–26` | `Wing_L_01/02`, `Wing_R_01/02` | `Chest` | `(±0.24→±0.42, 0.02→0.08, 0.36→0.48)` | Vỗ cánh thiên thần, cánh rồng ngoài biên thân (`X >= 0.22`) |

---

## 2. Quy trình Skinning & Remap Chỉ số Xương Khi Merge (`engine.mjs`)

1. **Xuất file chuẩn từ Blender (`build_phase2_rig_and_parts.py`):** Mọi bộ phận được gán `Armature` modifier trỏ tới `PigoraQuadrupedRig_v1` và xuất với `export_def_bones=False` để đảm bảo đủ bộ xương.
2. **Phòng vệ khi nạp ở Runtime (`loadPartGeometry`):** Trước khi merge nhiều mảnh thành 1 lưới duy nhất, `engine.mjs` duyệt từng vertex của bộ phận, tra cứu `sourceSkeleton.bones[idx].name` rồi ánh xạ lại `skinIndex` sang đúng chỉ số chuẩn `[0..26]` của `BONE_NAMES`. Nhờ vậy không bao giờ xảy ra lệch index xương giữa các file `.glb` khác nguồn.
3. **Liên kết `1 Skeleton + 1 AnimationMixer` cho toàn bộ bộ phận (`createCreature`):**
   - Mỗi cá thể gọi `SkeletonUtils.clone(rigTemplate)` đúng **1 lần**, tạo **1 `THREE.Skeleton` (27 xương)** và bind tất cả `SkinnedMesh` (hoặc 1 `MergedCoatSkinnedMesh` + 1 `MergedEyeSkinnedMesh`) vào **cùng bộ xương và 1 `AnimationMixer` duy nhất**.

---

## 3. Chứng minh Hoạt động trên 5 Cấu hình Hình thể Khác biệt (`offspring_30_test.json`)

| Cấu hình Kiểm thử | Tổ hợp Thành phần Thử nghiệm | Số Draw Call sau Merge | Khả năng chạy chung `PigoraQuadrupedRig_v1` |
| :--- | :--- | :---: | :--- |
| **`CFG-1` Hero Pig** | Đầu/Thân/Tai/Mõm/Chân/Đuôi Heo chuẩn | `2` (`Coat` + `Eyes`) | **Đạt 10/10 animation** |
| **`CFG-2` Horned Ram Pig** | + `horns_ram_curl` + Đốm bò sữa | `2` (`Coat` + `Eyes`) | **Đạt 10/10 animation** |
| **`CFG-3` Angel Winged Bunny-Pig** | + `ears_rabbit_plush` + `legs_rabbit_paw` + `spec_angel_wings` | `2` (`Coat` + `Eyes`) | **Đạt 10/10 animation** |
| **`CFG-4` Special Tail Fox-Pig** | + `ears_fox_pointed` + `tail_fox_fluffy` + `legs_fox_paw` + `cos_royal_crown` | `3` (`Coat` + `Eyes` + `Cosmetic`) | **Đạt 10/10 animation** |
| **`CFG-5` Required Hybrid (`OFF-01`)** | `head_dragon_cute` + `ears_rabbit_plush` + `eyes_light_radiant` + `snout_pig_hero` + `legs_rabbit_paw` + `spec_angel_wings` + `horns_dragon_antler` + `tail_dragon_spade` | `2` (`Coat` + `Eyes`) | **Đạt 10/10 animation** |
