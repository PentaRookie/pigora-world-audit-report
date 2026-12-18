# PIGORA WORLD — CREATURE SYSTEM 3.0: KIẾN TRÚC TỔNG THỂ (`MASTER DESIGN`)

**Task ID:** `CREATURE-001`  
**Priority:** `CRITICAL` · **Phase:** `RESEARCH & DESIGN` · **Mode:** `READ-ONLY / DESIGN ONLY`  
**Trạng thái:** Chờ Chủ dự án đánh giá & phê duyệt (`PENDING OWNER APPROVAL`)

---

## 1. Tầm nhìn Sản phẩm & Nguyên tắc Cốt lõi

PIGORA WORLD không bị giới hạn ở việc thiết kế thủ công vài chục đến vài trăm giống heo cố định. Theo định hướng **Creature System 3.0**:
- **`66` giống heo hiện tại được xem là Thư viện Mẫu Ban đầu (`Starter Template Library`)**, không phải giới hạn của game.
- Hệ thống vận hành theo hướng **Cấu thành Mô-đun (`Modular Generation`) + Huyết tộc (`Bloodline`) + Kỹ năng (`Skills`) + Biến đổi (`Forms`) + Thời trang Độc lập (`Skins`)**:
  - Mỗi cá thể là một bản ghi độc nhất (`Creature ID`) gồm `10` bộ phận cơ thể, thành phần huyết tộc `%`, lịch sử phả hệ, bảng kỹ năng, hình thái mở khóa và skin đang mặc.
  - Tham khảo tư duy **đa dạng tổ hợp độc bản** theo phong cách sưu tầm sinh vật, **tuyệt đối không sao chép nhân vật, hình ảnh, dữ liệu, thương hiệu hay cơ chế độc quyền** của bất kỳ sản phẩm nào khác.

---

## 2. Sơ đồ Hợp nhất 10 Hệ thống (A → J)

```mermaid
flowchart TD
  LIB["Thư viện Asset Modular (10 Nhóm Body Parts + 66 Mẫu Gốc)"] --> GEN["Hệ thống A & B: Lai tạo Bộ phận (10/10, 9/10, 5/10) + 8 Huyết tộc (%)"]
  GEN --> ID["Hệ thống F & G: Creature Identity (ID Độc Lập, Phả hệ) + Rarity 7 Bậc"]
  ID --> SK["Hệ thống C: 10 Kỹ năng × 5 Cấp (50 Cấp, Chống Power Creep)"]
  ID --> FM["Hệ thống D: Form Transformation (Dragon / Infinity Form, Giữ nguyên Gen)"]
  ID --> SKIN["Hệ thống E: Skins & Cosmetics (Độc lập Gen & Phả hệ, 0% P2W)"]
  EXP["Hệ thống H & I: Content Expansion (100 -> 1.000+ Parts) + Three.js Shared Rig"] --> LIB
  PROTO["Hệ thống J: Prototype 3D Độc lập (24 Cá thể + 4 Ảnh WebGL)"] -.->|"Chứng minh khả thi"| ID
```

---

## 3. Bộ 11 Tài liệu Bàn giao của `CREATURE-001`

1. **`CREATURE_3.0_MASTER_DESIGN.md`** *(Tài liệu tổng quan này)*
2. [`CREATURE_3.0_BODY_PART_SYSTEM.md`](CREATURE_3.0_BODY_PART_SYSTEM.md) *(Hệ thống A: 10 nhóm, Conflict Rules, xử lý 6 lỗi 3D)*
3. [`CREATURE_3.0_BLOODLINE_SYSTEM.md`](CREATURE_3.0_BLOODLINE_SYSTEM.md) *(Hệ thống B: 8 Huyết tộc, độc lập ngoại hình, xác suất chuẩn 100%)*
4. [`CREATURE_3.0_SKILL_SYSTEM.md`](CREATURE_3.0_SKILL_SYSTEM.md) *(Hệ thống C: 10 kỹ năng × 5 cấp, phát triển & chống Power Creep)*
5. [`CREATURE_3.0_FORM_TRANSFORMATION.md`](CREATURE_3.0_FORM_TRANSFORMATION.md) *(Hệ thống D: Dragon Form, Infinity Form, phân tách Form vs Skin)*
6. [`CREATURE_3.0_SKIN_ECONOMY.md`](CREATURE_3.0_SKIN_ECONOMY.md) *(Hệ thống E: 6 nhóm Skin thương mại, tận dụng 53 outfit GLB, 0% P2W)*
7. [`CREATURE_3.0_IDENTITY_COLLECTION.md`](CREATURE_3.0_IDENTITY_COLLECTION.md) *(Hệ thống F: Schema 11 trường, Creature Profile & Collection Book)*
8. [`CREATURE_3.0_RARITY_DISCOVERY.md`](CREATURE_3.0_RARITY_DISCOVERY.md) *(Hệ thống G: 7 bậc Rarity tách biệt Sưu tầm vs Sức mạnh)*
9. [`CREATURE_3.0_TECHNICAL_ARCHITECTURE.md`](CREATURE_3.0_TECHNICAL_ARCHITECTURE.md) *(Hệ thống H & I: Mở rộng 100→1.000 parts, Three.js Shared Rig, VRAM)*
10. [`CREATURE_3.0_PROTOTYPE_REPORT.md`](CREATURE_3.0_PROTOTYPE_REPORT.md) *(Hệ thống J: Báo cáo 24 cá thể & 4 ảnh chụp 3D thực tế)*
11. [`CREATURE_001_DECISION_LOG.md`](CREATURE_001_DECISION_LOG.md) *(12 quyết định chiến lược `CDEC-01` → `CDEC-12` & Rủi ro)*

---

## 4. Kiểm chứng 10 Tiêu chuẩn Nghiệm thu Bắt buộc (Mục 14)

| # | Tiêu chuẩn Nghiệm thu | Mức Độ Đạt | Bằng chứng Xác thực |
| :---: | :--- | :---: | :--- |
| **1** | **Hệ thống thực sự tạo được cá thể lai** | **Đạt** | `creature_engine.mjs` sinh `24` cá thể (`CR-006..024`), gồm **3 con khác nhau từ cùng cặp bố mẹ `CR-001 × CR-002`** (chụp 3D tại `proto_02_same_parents_offspring.png`). |
| **2** | **Bổ sung Body Parts không phải lập trình lại từng loài** | **Đạt** | Toàn bộ 44 GLB được nạp qua `asset_registry.json` + Socket Assembler chung; thêm bộ phận mới không cần sửa code. |
| **3** | **Ngoại hình và huyết tộc độc lập** | **Đạt** | Đã chứng minh bằng `CR-003` (*Heo Nông Dân / Dragon 80%*), `CR-012` (*Thỏ / Dark 80%*), `CR-013` (*Rồng / Water 85%*), `CR-014` (*Thiên Sứ / Fire 75%*). |
| **4** | **Cá thể có danh tính và phả hệ riêng** | **Đạt** | Mỗi cá thể có `creatureId` riêng, `parentIds`, `generation`, `bloodlines`, `skills`, `ownedSkins`, `unlockedForms` (`proto_04_creature_profile_ui.png`). |
| **5** | **Skin không phá vỡ dữ liệu gene** | **Đạt** | Kiểm định `assert.deepEqual` trên `CR-006`: đeo `skin_pirate` giữ nguyên 100% `bodyParts` & `bloodlines` (`proto_03` thẻ #2). |
| **6** | **Form không làm mất cá thể gốc** | **Đạt** | `Dragon Form` (nạp `heo_hoang_kim_thanh_long_dragon_form.glb`) & `Infinity Form` chuyển đổi 2 chiều trên cùng `CR-006` (`proto_03` thẻ #3–4). |
| **7** | **Kỹ năng có thể phát triển lâu dài** | **Đạt** | 10 kỹ năng × 5 cấp (`50` cấp), có chi phí Mana/Cooldown & tương khắc chống Power Creep. |
| **8** | **Mở rộng không làm kiến trúc quá phức tạp** | **Đạt** | Tách 3 lớp dữ liệu (`Registry` / `Bloodline %` / `Identity DB`), hạn chế tối đa `3` huyết tộc (`<10%` tự cắt). |
| **9** | **Chất lượng 3D đủ tốt hướng tới thương mại** | **Đạt có điều kiện** | Prototype chứng minh SubD Blender 5.3 + Three.js PBR + KTX2/Draco chạy `0` lỗi; **cần tinh chỉnh thêm topology chân & bộ khớp cổ/cánh** khi làm art production (`CDEC-03`). |
| **10** | **Không ảnh hưởng production** | **Đạt 100%** | Toàn bộ prototype cô lập trong `docs/game_audit/creature_001/prototype/`, không chạm code/DB/assets/server `PID 22972`. |

---

## 5. Phân loại Minh bạch 5 Nhóm Bằng chứng (Mục 14)

- **Đã kiểm chứng (Từ Source Code & Tài nguyên thật):**
  - Kho asset hiện tại gồm `9` root GLB (`heo_hong.glb`, `heo_hoang_kim_thanh_long_dragon_form.glb` KTX2+Draco...) + `53` outfit GLB + `66/66` SVG; `sculptedPig3d.ts` (`11.645` dòng) dùng chung chuẩn hình thể heo; `BENCH-40` hiện tại dùng `434.73 MB` JS Heap.
- **Đã mô phỏng (Số học & Bất biến Logic):**
  - `creature_engine.mjs` chạy kiểm định trên `24` cá thể (`sum(bloodlines) === 100%`, `10/10` body parts, `Gen 0 → Gen 4`, Skin/Form invariance assertions pass 100%).
- **Đã tạo Prototype (3D Thực tế Có Ảnh Chụp):**
  - Xuất `44` file `.glb` SubD bằng `Blender 5.3.1`, lắp ghép 10-Socket qua Three.js PBR + KTX2 + Draco, chụp đủ **4 ảnh 3D thực tế** (`proto_01` → `proto_04`) với `0` console/page error.
- **Chỉ mới Đề xuất (Thiết kế Hệ thống Chưa Lập trình):**
  - Schema `CreatureIdentity`, 10 Skills × 5 cấp, `Infinity Form` mới, 6 nhóm Skin thương mại, Shared Rig Animation Retargeting, Texture Atlasing & LRU Caching.
- **Chưa đủ Dữ liệu (Cần Chủ dự án & R&D Art Chốt Tiếp):**
  - Quyết định chuyển tiếp giữa `66` loài cố định (`HDEX` / `BREEDING-001/002`) sang Modular `3.0` (`CDEC-01`), ngân sách số lượng mesh/animation đồng thời trên smartphone tầm trung, và giá bán chính xác của 6 nhóm Skin.

---

## 6. Kết luận Nghiệm thu (`CONDITIONAL PASS`)

**VERDICT: `CONDITIONAL PASS`**  
Hệ thống **Creature System 3.0** hoàn toàn khả thi về mặt thiết kế gameplay và kỹ thuật Three.js (đã chứng minh bằng Prototype 3D thực tế chạy GLB thật). Tuy nhiên **chưa chuyển sang `PASS` hoặc Implementation** do cần Chủ dự án quyết định và khóa **3 điều kiện điều phối (`CDEC-01` → `CDEC-03` trong `CREATURE_001_DECISION_LOG.md`)**:
1. **Chốt mô hình chuyển tiếp giữa Hệ cũ (`66` loài + `HDEX` + `BREEDING-001/002`) và Hệ Modular `3.0` (`CREATURE-001`)** để tránh lãng phí tài nguyên đã làm.
2. **Đầu tư Bộ Kit Rig Chuẩn (`Shared Quadruped Rig` + Socket Blend Collar)** trước khi sản xuất hàng loạt bộ phận nhằm khắc phục vết nếp pole ở chân và làm mượt mối nối đầu–cổ ở mọi tỷ lệ.
3. **Khống chế ngân sách VRAM/Draw Call Mobile (`LRU Cache <= 40` bộ đang hiện + Texture Atlas + giữ Kho Vault ở 2D)** trước khi mở rộng `100 → 1.000` thành phần.
