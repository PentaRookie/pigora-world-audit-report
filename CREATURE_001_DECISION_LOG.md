# PIGORA WORLD — CREATURE-001: DECISION LOG & RỦI RO (`CREATURE_001_DECISION_LOG`)

**Dự án:** PIGORA WORLD  
**Nhiệm vụ:** `CREATURE-001` – Creature System 3.0 (`Modular Generation & Breeding Architecture`)  
**Chế độ:** `READ-ONLY` *(Không tự phê duyệt thay Chủ dự án, không chuyển sang implementation)*  
**Trạng thái:** Chờ Chủ dự án đánh giá & phê duyệt (`PENDING OWNER APPROVAL`)

---

## 1. Bảng Danh sách Rủi ro Trọng tâm (`Risk Registry`)

| Mã | Rủi ro | Mức độ | Biện pháp Kiểm soát Đề xuất |
| :--- | :--- | :---: | :--- |
| **CR-RISK-01** | **Xung đột chiến lược giữa 3 hướng thiết kế:** `HDEX` (66 loài cố định), `BREEDING-001/002` (4-Locus Di truyền trên 66 loài), và `CREATURE-001` (Modular 10 bộ phận tự sinh triệu tổ hợp). | **CỰC CAO** | Cần Chủ dự án chốt tại `CDEC-01`: giữ `66` loài làm **Thư viện Khởi đầu + Legacy Outfits**, rồi chuyển dần cơ chế lai mới sang Modular 3.0 (không làm 2 hệ đối chọi song song). |
| **CR-RISK-02** | **Cháy ngân sách Draw Call & VRAM WebGL:** Hiện `BENCH-40` đã dùng `434.73 MB` JS Heap; ghép 10 mesh GLB rời cho 40 con = `400+` draw calls bổ sung. | **CAO** | Bắt buộc **Runtime Geometry Merge / SkinnedMesh Batching** + **Texture Atlas KTX2** + **LRU Cache (`<= 40` con hiện trên màn hình)** + Kho `Vault` chỉ dùng 2D SVG. |
| **CR-RISK-03** | **Tồn tại khuyết tật lưới hoặc xuyên khớp khi thêm 100–500 Body Parts:** Đặc biệt ở vùng cổ, cánh, đuôi và chân (như vết nếp pole ở prototype chân). | **CAO** | Khóa chuẩn **Shared Skeleton Rig (`quadruped_cute_v1`)**, quy trình Blender Quad-topology (cấm cone pole), và hệ thống `Conflict Rules` tự động. |
| **CR-RISK-04** | **Quá tải nhận thức với Người chơi mới:** 10 Body Parts + 8 Bloodlines + 50 cấp Kỹ năng + Form + Skin dễ gây ngợp. | **TRUNG BÌNH** | Progressive Disclosure: tân thủ chỉ thấy Bộ sưu tập & Lai nhanh; các lớp Kỹ năng, Form và Chi tiết 10 Bộ phận mở dần theo Lv. |
| **CR-RISK-05** | **Đứt gãy Kinh tế & Chợ Skin nếu không tách bạch:** Dễ nhầm `Dragon Form` với Skin Cash Shop hoặc biến Skin thành P2W. | **TRUNG BÌNH** | Khóa cứng `0` chỉ số combat trên mọi Skin; Form chỉ mở bằng Gameplay. |

---

## 2. 12 Quyết định Chiến lược Chờ Chủ dự án Phê duyệt (`CDEC-01` → `CDEC-12`)

| Mã | Chủ đề Quyết định | Phương án Khuyến nghị | Phê duyệt của Chủ dự án |
| :--- | :--- | :--- | :--- |
| **CDEC-01** | **Lộ trình Hội tụ Kiến trúc:** Chọn mô hình quan hệ giữa **`66` loài (`HDEX`/`BREEDING-002`)** và **Modular Creature `3.0` (`CREATURE-001`)**? | **Phương án A:** Dùng `66` loài cũ làm *Starter Templates* + `53` Outfit GLB làm *Legacy Full-Body Skins*; tính năng lai thế hệ mới triển khai theo chuẩn Modular `3.0` (chỉ xây 1 kiến trúc thống nhất). *(Phương án B: Chạy `BREEDING-002` trên 66 loài trước rồi nâng lên `3.0` ở Stage 5)*. | [ ] Duyệt PA A &nbsp; [ ] Duyệt PA B &nbsp; [ ] Khác: `___` |
| **CDEC-02** | **Chốt Kết luận Nghiệm thu `CREATURE-001` (`CONDITIONAL PASS`):** Có đồng ý chuyển bước tiếp theo sang **Technical Art Prototype Phase 2 (Shared Rig + Quad Topology + Runtime Merge)** trước khi code tính năng game? | **Phương án A:** Đồng ý (`CONDITIONAL PASS` → giải quyết Shared Rig & Merge trước khi code gameplay). | [ ] Đồng ý &nbsp; [ ] Chưa duyệt &nbsp; [ ] Khác: `___` |
| **CDEC-03** | **Tiêu chuẩn Chất lượng 3D Production cho Body Parts:** Mức đầu tư Blender SubD Quad-Mesh + Hand-painted PBR Texture (loại bỏ hoàn toàn primitive thô)? | **Phương án A:** Yêu cầu 100% Modular Parts đạt chuẩn SubD Quad + Shared Rig trước khi đưa vào game (không dùng placeholder cone/cylinder). | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-04** | **Chốt Bộ 10 Nhóm Body Parts & 9 Trường Metadata Kiểm soát** (`Socket`, `Compatibility`, `Conflict Rules`)? | **Phương án A:** Phê duyệt bộ `10` nhóm & quy tắc `Conflict Rules` chống xuyên khớp. | [ ] Đồng ý &nbsp; [ ] Điều chỉnh nhóm: `___` |
| **CDEC-05** | **Chốt 8 Huyết tộc Khởi đầu (`Earth, Water, Fire, Wind, Light, Dark, Nature, Dragon`)** (lưu ý `Wind` thay cho `Ice/Lightning` ở `HDEX`, còn `Ice/Electric/Demon` đưa sang GĐ mở rộng Hệ thống H)? | **Phương án A:** Phê duyệt đúng `8` Huyết tộc trên cho Creature 3.0; `Ice/Electric/Demon` mở ở bản cập nhật sau. | [ ] Đồng ý &nbsp; [ ] Giữ `Ice/Lightning` từ đầu &nbsp; [ ] Khác: `___` |
| **CDEC-06** | **Chốt Công thức Kế thừa Huyết tộc Đơn giản hóa:** Trung bình cộng + Drift `±8%`, tối đa `3` huyết tộc/cá thể, cắt `<10%`, tổng `= 100%`? | **Phương án A:** Đồng ý (tránh cồng kềnh hàng chục lớp phân tử như đã cam kết ở Mục 3.2). | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-07** | **Chốt Hệ thống 10 Kỹ năng × 5 Cấp (`50` Cấp) & Cơ chế Huyết tộc Ưu đãi Mềm (`-30%` chi phí học, không khóa cứng Build)?** | **Phương án A:** Đồng ý ưu đãi mềm + chống Power Creep bằng Mana/Cooldown/Tương khắc. | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-08** | **Chốt Cơ chế Form Transformation (`Dragon Form`, `Infinity Form`...)**: Giữ nguyên `creatureId` & Gen gốc, chuyển đổi 2 chiều, tách biệt với Skin? | **Phương án A:** Đồng ý và tái sử dụng `heo_hoang_kim_thanh_long_dragon_form.glb` làm mẫu Form đầu tiên. | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-09** | **Chốt Chính sách Kinh doanh Skin (`6` nhóm, `0%` P2W):** Tận dụng `53` Outfit GLB cũ làm *Legacy Full-Body Skins*? | **Phương án A:** Đồng ý (bán Skin/VFX/Emote, tuyệt đối không bán chỉ số combat). | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-10** | **Chốt Cách Tính `Rarity` 7 Bậc (`Common → Celestial`):** Tách biệt `Part Rarity`, `Creature Rarity`, `Collectible Value`, `Gameplay Value`? | **Phương án A:** Đồng ý (`Common` vẫn giữ nguyên giá trị chiến thuật & huyết tộc cao như `CR-003`). | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **CDEC-11** | **Chính sách Giao dịch / Kinh doanh Skin & Cá thể giữa Người chơi (`Mục 1 & 6`):** Cho phép chợ P2P chỉ giao dịch Cosmetic/Thẩm mỹ hay bao gồm cá thể lai (có kiểm soát chống P2W)? | **Phương án A:** Mở Chợ Sưu tầm cho **Skin/Vé Cosmetic + Cá thể chuẩn hóa** với thuế Vàng chống lạm phát khi Stage Kinh tế hoàn thiện; không giao dịch vật phẩm tăng sức mạnh. | [ ] Đồng ý PA A &nbsp; [ ] Chưa mở P2P &nbsp; [ ] Khác: `___` |
| **CDEC-12** | **Chốt Giới hạn Kiến trúc Mobile (`<= 40` Rig 3D Active + `Sanctuary Vault` 2D SVG):** Bảo toàn `60 FPS` tương đương `BENCH-40` khi mở rộng `100 → 1.000` thành phần? | **Phương án A:** Đồng ý khóa cứng giới hạn LRU Cache & render Vault bằng 2D. | [ ] Đồng ý &nbsp; [ ] Khác: `___` |

---

> **TRẠNG THÁI DỪNG (`READ-ONLY`):** Toàn bộ `12` quyết định `CDEC-01` → `CDEC-12` đang giữ nguyên trạng thái **`PENDING`**. Đội ngũ Agent **không chuyển sang implementation** và chờ đánh giá, phê duyệt chính thức từ Chủ dự án.
