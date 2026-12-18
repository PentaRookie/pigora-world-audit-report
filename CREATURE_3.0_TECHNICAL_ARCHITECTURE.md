# PIGORA WORLD — CREATURE SYSTEM 3.0: KIẾN TRÚC KỸ THUẬT & MỞ RỘNG (HỆ THỐNG H & I)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống H (`Content Expansion`) & Hệ thống I (`Technical Art & 3D Modular Architecture`)  
**Chế độ:** `READ-ONLY / DESIGN VALIDATION` *(Không sửa `sculptedPig3d.ts` hay các asset GLB đã duyệt)*

---

## 1. Mô hình Mở rộng Nội dung (`Hệ thống H`: `100 → 1.000+ Thành phần`)

Thay vì thiết kế từng loài hoàn chỉnh, mỗi bản cập nhật bổ sung thẳng **nhóm Body Parts hoặc Huyết tộc mới** vào `Asset Registry` để nhân bội với toàn bộ kho cũ:

| Giai đoạn | Huyết tộc | Bộ phận (`10` nhóm) | Kỹ năng & Form | Tổng Tổ hợp Hình thể Lý thuyết | Tác động Kinh tế / Vận hành |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Prototype Hiện tại** | `8` (`Earth`..`Dragon`) | `44` GLB + `10` Coats (`54`) | `10 × 5` + `2` Forms | **`14.400.000`** *(tổ hợp lý thuyết `6×5×4×4×6×10×4×5×5×5`; đã đính chính errata từ `144.000.000`)* | Vận hành mượt trên WebGL (`< 2 MB` tải ban đầu) |
| **GĐ 1 (`100` thành phần)** | `8–10` (+`Ice`, `Electric`) | `~10/nhóm` (`100` parts) | `12 × 5` + `4` Forms | **`10^10` (`10 tỷ`)** | Chỉ tăng ~`6–8 MB` tổng kho asset trên CDN (tải theo nhu cầu) |
| **GĐ 2 (`500` thành phần)** | `12–14` (+`Demon`, `Phoenix`) | `~50/nhóm` (`500` parts) | `16 × 5` + `8` Forms | **`~9.7 × 10^16`** | Bắt buộc dùng **Texture Atlas + KTX2 + LRU Cache `<= 40` bộ đang hiện** |
| **GĐ 3 (`1.000+` thành phần)** | `16+` | `~100/nhóm` (`1.000+` parts) | `20+ × 5` + `12+` Forms | **`10^20+`** | Bắt buộc chuẩn hóa **LOD0/LOD1/LOD2** & **Skinning Merge** |

### Giới hạn Thực tế (Asset, Hiệu năng, Bộ nhớ, Dữ liệu)
1. **Asset Production Bottleneck:** `1.000` thành phần cần **Pipeline Blender Tự động (`Batch SubD + UV + KTX2 + Auto-Anchor Check`)**, không thể làm thủ công từng file.
2. **VRAM & Draw Call (`BENCH-40` hiện tại = `434.73 MB JS Heap`, `~2.25M` triangles):** Nếu `40` cá thể trong chuồng đều gắn `10` lưới GLB rời nhau (`40 × 10 = 400+` draw calls chỉ riêng heo!), smartphone tầm trung sẽ tụt FPS ngay. Bắt buộc áp dụng **Geometry Merge / SkinnedMesh Batching trên từng cá thể** sau khi lắp ghép xong!
3. **Database Payload:** `10` ID bộ phận + `3` huyết tộc lưu rất nhẹ (`~250 bytes/cá thể`), dễ dàng lưu hàng triệu bản ghi trên DB.

---

## 2. Kiến trúc Kỹ thuật 3D Trên Nền Three.js Hiện tại (Hệ thống I)

```mermaid
flowchart TD
  REG["Asset Registry (JSON + KTX2/Draco URLs)"] --> CACHE["LRU Mesh & Texture Cache (Max 40 active rigs in VRAM)"]
  CACHE --> ASM["Procedural Socket Assembler (10-Socket + Conflict Rules)"]
  RIG["Shared Skeleton Rig (quadruped_cute_v1)"] --> ASM
  ASM --> OPT["Runtime Draw-Call Optimizer (Merge Materials / Texture Atlas / LOD0-LOD2)"]
  OPT --> SCENE["BarnCanvas 3D (<= 40 active 3D) / Sanctuary Vault (SVG 2D Virtualized)"]
```

### 2.1. Đánh giá 11 Thành phần Kiến trúc Bắt buộc
1. **Modular GLB/GLTF:** Từng bộ phận xuất thành file GLB độc lập nhẹ (`40–110 KB` raw; `< 15–30 KB` khi nén Draco + KTX2), Pivot đặt chính xác tại tâm khớp gắn (`(0,0,0)`).
2. **Shared Rig & Skeleton Compatibility:** Mọi `Body_*` sử dụng chung `1` bộ xương chuẩn (`quadruped_cute_v1`: `Root → Pelvis → Spine → Neck → Head`, `Leg_FL/FR/BL/BR`, `Tail_01..03`, `Wing_L/R`). Nhờ vậy `Dragon Body` hay `Angel Body` dùng chung toàn bộ clip đi bộ, ăn, ngủ, nhảy!
3. **Attachment System (10 Sockets):** Đầu/Đuôi/Cánh/Chân gắn theo `Bone/Socket` của `Body`; Mắt/Mũi/Tai/Sừng gắn theo `Socket` của `Head` (đã chứng minh hoạt động ở `index.html`).
4. **Material Variants:** `Skin/Coat` thay đổi bằng `material.color` / `Uniform Rim-Tint` / Hoạ tiết UV trên cùng `mesh`, **không tạo thêm file GLB mới cho mỗi màu sắc**.
5. **Texture Atlases:** Gom nhiều bộ phận phổ biến (`Eyes`, `Muzzles`, `Horns`) vào chung `1–2` Texture Atlas KTX2 (`1024×1024`) để giảm mạnh số lần đổi texture GPU (`Texture Binding`).
6. **LOD (`Level of Detail`):**
   - `LOD0` *(Creature Profile UI cận cảnh)*: SubD mượt (`~3.000–6.000 tris/con`).
   - `LOD1` *(Chuồng 3D camera toàn cảnh 20–40 con)*: Giảm `50%` lưới (`~1.500–2.500 tris/con`).
   - `LOD2` *(Camera xa ở Zone 3–6)*: Silhouette đơn giản (`< 800 tris/con`).
7. **Animation Retargeting:** Nhờ Shared Rig chuẩn hóa tên xương, chỉ cần **1 bộ Animation Clip chuẩn** có thể retarget mượt sang hàng trăm đầu/thân khác nhau; bộ phận cứng (`Crown`, `Halo`) chỉ cần follow Bone Attachment.
8. **Asset Registry:** Đóng vai trò bảng tra cứu trung tâm (`asset_registry.json`), tách rời logic Three.js khỏi nội dung mỹ thuật.
9. **Procedural Assembly (`Không dùng hình khối sơ sài`):** Khác với code cũ tạo thân heo từ sphere/cylinder thô trong `sculptedPig3d.ts` (`11.645` dòng), **Procedural Assembly 3.0** chỉ dùng code để **lắp ráp các file GLB đã được điêu khắc SubD chuyên nghiệp từ Blender + áp dụng Conflict Rules**!
10. **LRU Caching & Disposal:** Khi số loài vượt `100+`, chỉ giữ trong VRAM các bộ phận của tối đa **`40` cá thể đang hiển thị**; những bộ phận rời khung hình quá 2 phút tự động gọi `.dispose()` giải phóng VRAM/Heap.

---

## 3. Đánh giá Khả năng Tận dụng & Bảo toàn Tài sản Hiện tại (`9` Root GLB + `53` Outfit GLB)

| Tài sản hiện tại trong `client/` | Đánh giá Kỹ thuật & Khả năng Tái sử dụng | Cam kết An toàn |
| :--- | :--- | :--- |
| **`heo_hoang_kim_thanh_long_dragon_form.glb`** *(KTX2 + Draco)* | **Tái sử dụng 100% làm `Form Override GLB` cho `Dragon Form`** (đã chứng minh nạp chạy thực tế với `0` lỗi trong Prototype `proto_03`). | Không sửa, không thay thế. |
| **`53` file `outfits/<id>_outfit.glb`** + `heo_phu_thuy_outfit.glb`, `heo_than_tai_outfit.glb`, `heo_nong_dan_outfit.glb` | Đóng vai trò **Legacy Full-Body Skins** (mặc nguyên bộ lên khung chuẩn `Pig Base`) — bảo toàn toàn bộ công sức art của 66 loài cũ! | Giữ nguyên `100%` file gốc. |
| **`heo_hong.glb`, `heo_ho_ly_tinh_base.glb`, `heo_hoang_kim_thanh_long_base.glb`** | Có thể tách phần Đầu / Thân / Đuôi thành những **bộ phận Modular Khởi đầu** chất lượng cao khi được Chủ dự án duyệt chuyển đổi sang Modular 3.0. | Chỉ đọc tham khảo ở Prototype. |
| **`sculptedPig3d.ts` (`11.645` dòng)** | Đang gánh logic procedural cho 7 Common + loader outfit; khi chuyển sang Creature 3.0 cần **bọc `LegacyPigAdapter` song song với `ModularCreatureAssembler`** để 66 loài cũ không gãy trong thời gian chuyển tiếp (`CDEC-01`). | Không chỉnh sửa trong giai đoạn `CREATURE-001`. |
