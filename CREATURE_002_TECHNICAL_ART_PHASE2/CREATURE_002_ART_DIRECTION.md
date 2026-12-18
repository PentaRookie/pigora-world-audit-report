# CREATURE-002 — ĐỊNH HƯỚNG MỸ THUẬT & CHẤT LƯỢNG TẠO HÌNH 3D (`ART DIRECTION` — TASK A)

**Mã nhiệm vụ:** `CREATURE-002` — Task A  
**Script Dựng 3D Độc lập:** [`prototype/scripts/build_phase2_rig_and_parts.py`](./prototype/scripts/build_phase2_rig_and_parts.py) · **Báo cáo Topology:** [`prototype/data/topology_report.json`](./prototype/data/topology_report.json)  
**Trạng thái:** **`PASS`** *(Đạt chuẩn Hero Pig Cute Stylized 3D Pure-Quad, 0 cone/cylinder, 0 n-gon, vật liệu PBR matte-clay + mắt bóng bắt sáng)*

---

## 1. Tiêu chuẩn Mỹ thuật Thương mại Đã Xác lập cho PIGORA WORLD

Lấy ngôn ngữ từ nhân vật Hero đã được duyệt (`prod_v5_2_01_pig_cosplay_t12.png`), `CREATURE-002` xây dựng bộ quy chuẩn tạo hình cho hệ thống Modular Creature:
1. **Tỷ lệ Chibi Mochi (`Cute Stylized 3D`):** Đầu lớn tròn bầu má phúng phính nối mượt vào thân hình quả lê mũm mĩm, chân ngắn bốn trụ bo tròn tiếp đất phẳng `Y = 0` (`minZ_floor = -0.0013m → -0.0020m`).
2. **Khuôn mặt Có Thần thái & Biểu cảm:**
   - **Mắt 3D Thực sự:** Nhãn cầu cầu dẹt (`456` quad/đôi ở LOD0), độ nhám bóng kính **`roughness = 0.05`**, có **vùng mống mắt chuyển sắc + 2 điểm sáng phản quang 3D thật** (`dual specular catchlights`), giúp nhân vật có hồn ngay cả khi xoay ở góc 3/4.
   - **Mõm & Miệng Cười:** Mõm bánh bao có **2 lỗ mũi hõm 3D thật**, bên dưới có **hốc miệng cười cong chữ U** và chiếc **lưỡi hồng nhỏ 3D**.
   - **Má hồng & Chuyển sắc AO:** Sơn thẳng qua `COLOR_0` kết hợp bản đồ nhám và vi bề mặt PBR (`coat_detail_albedo.png`, `coat_roughness.png` trung bình `0.74–0.83`, `coat_micro_normal.png`), **triệt tiêu hoàn toàn cảm giác nhựa bóng rẻ tiền**.
3. **Kỷ luật Topology Tuyệt đối (`0` Cone · `0` Cylinder · `0` N-Gon):**
   - Toàn bộ khối cầu đầu/thân/mắt dựng bằng **Spherified Subdivided Quad-Cube** (`bm_add_quadsphere`).
   - Toàn bộ chân, tai, sừng, đuôi, cánh thiên thần dựng bằng **Closed Quad-Loft đi kèm Quad-Grid Cap** (`bm_add_quad_loft`), loại bỏ hoàn toàn vết sọc cực tam giác (pole ribbing) ở chân từ `CREATURE-001`.

---

## 2. Thống kê Kiểm chứng Topology Toàn Kho Asset (`36` Parts × 2 LOD = `72` GLB)

Trích đo thực tế từ `topology_report.json` (`Blender 5.3.1`):

| Bộ phận Tiêu biểu | `LOD0` Quads / Tris | `LOD1` Quads | N-Gons | Non-Manifold Edges | Cone / Cylinder |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `head_pig_hero` | `270q / 0t` | `120q` | `0` | `0` | `false / false` |
| `head_dragon_cute` | `378q / 0t` | `168q` | `0` | `0` | `false / false` |
| `body_pig_hero` | `216q / 0t` | `96q` | `0` | `0` | `false / false` |
| `body_dragon_plush` | `378q / 0t` | `168q` | `0` | `0` | `false / false` |
| `ears_pig_floppy` / `ears_rabbit_plush` | `108q / 0t` | `64q` | `0` | `0` | `false / false` |
| `eyes_pig_cute` / `eyes_light_radiant` | `456q / 0t` | `204q` | `0` | `0` | `false / false` |
| `snout_pig_hero` | `96q / 0t` | `54q` | `0` | `0` | `false / false` |
| `legs_pig_hoof` / `legs_rabbit_paw` | `264q / 0t` | `160q` | `0` | `0` | `false / false` |
| `legs_dragon_claw` | `552q / 0t` | `448q` | `0` | `0` | `false / false` |
| `tail_pig_curly` / `tail_dragon_spade` | `162q` / `120q` | `104q` / `64q` | `0` | `0` | `false / false` |
| `horns_dragon_antler` / `horns_ram_curl` | `156q` / `252q` | `112q` / `160q` | `0` | `0` | `false / false` |
| `spec_angel_wings` | `348q / 0t` | `176q` | `0` | `0` | `false / false` |

*(Tổng kết hợp một `Hero Pig` hoàn chỉnh ở `LOD0` = **`3,144` tam giác sau render**, `2` draw calls sau merge.)*

---

## 3. Bằng chứng Render Đa góc, Wireframe & Đối chiếu Before / After

### A. Hero Blush Pig — 6 Góc Nhìn & Topology Wireframe
![Hero Pig Turnaround and Wireframe](./prototype/renders/p2_01_hero_turnaround.png)

### B. So sánh Trực tiếp `BEFORE (CREATURE-001)` vs `AFTER (CREATURE-002)`
![Before CREATURE-001 vs After CREATURE-002](./prototype/renders/p2_02_before_after.png)

### C. Thư viện Các Bộ phận Modular Độc lập (`36` Assets Pure-Quad)
![Modular Parts Library Showcase](./prototype/renders/p2_03_parts_showcase.png)
