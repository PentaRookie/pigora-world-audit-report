# PIGORA WORLD — Master Game Audit & Gameplay Analysis (L0 Read-Only)

Kho lưu trữ **chỉ chứa bộ báo cáo kiểm toán & phân tích thiết kế** phục vụ đánh giá sản phẩm và thiết kế **Game Design Document (GDD 2.0)** cho dự án **PIGORA WORLD**.

> **Lưu ý:** Repo này không chứa mã nguồn game, database hay thông tin cấu hình nội bộ. Mọi dữ liệu kỹ thuật, giống heo, công thức và kinh tế đều được trích xuất khách quan ở mức `READ-ONLY` từ codebase (giữ nguyên `66` giống heo, `60` công thức và Production).

---

## Báo Cáo Mới Nhất — CREATURE-001 (Creature System 3.0 Modular & 3D Prototype — `CONDITIONAL PASS`)

### Bộ 11 Tài Liệu CREATURE-001 & Prototype 3D Thực Tế (READ-ONLY)
- **[CREATURE_3.0_MASTER_DESIGN.md](./CREATURE_3.0_MASTER_DESIGN.md)** (`~9 KB`) — Kiến trúc tổng thể Creature System 3.0 (66 loài = Thư viện khởi đầu), 10 tiêu chuẩn nghiệm thu & kết luận `CONDITIONAL PASS`. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_MASTER_DESIGN.md`
- **[CREATURE_3.0_PROTOTYPE_REPORT.md](./CREATURE_3.0_PROTOTYPE_REPORT.md)** (`~6 KB`) — Báo cáo Prototype 3D độc lập (**44 GLB SubD Blender 5.3 + 24 cá thể + 4 ảnh chụp 3D WebGL thực tế**). Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_PROTOTYPE_REPORT.md`
- **[CREATURE_001_DECISION_LOG.md](./CREATURE_001_DECISION_LOG.md)** (`~8 KB`) — 5 Rủi ro trọng tâm & **12 quyết định mở (CDEC-01 → CDEC-12)** trạng thái PENDING. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_001_DECISION_LOG.md`
- **[CREATURE_3.0_BODY_PART_SYSTEM.md](./CREATURE_3.0_BODY_PART_SYSTEM.md)** (`~9 KB`) — Hệ thống A: 10 nhóm Body Parts, Conflict Rules & xử lý 6 lỗi 3D. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_BODY_PART_SYSTEM.md`
- **[CREATURE_3.0_BLOODLINE_SYSTEM.md](./CREATURE_3.0_BLOODLINE_SYSTEM.md)** (`~8 KB`) — Hệ thống B: 8 Huyết tộc, độc lập ngoại hình, công thức chuẩn hóa 100%. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_BLOODLINE_SYSTEM.md`
- **[CREATURE_3.0_SKILL_SYSTEM.md](./CREATURE_3.0_SKILL_SYSTEM.md)** (`~6 KB`) — Hệ thống C: 10 Kỹ năng × 5 cấp (50 cấp) & chống Power Creep. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_SKILL_SYSTEM.md`
- **[CREATURE_3.0_FORM_TRANSFORMATION.md](./CREATURE_3.0_FORM_TRANSFORMATION.md)** (`~5 KB`) — Hệ thống D: Dragon Form / Infinity Form bảo toàn Gen & tách biệt Skin. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_FORM_TRANSFORMATION.md`
- **[CREATURE_3.0_SKIN_ECONOMY.md](./CREATURE_3.0_SKIN_ECONOMY.md)** (`~4 KB`) — Hệ thống E: 6 nhóm Skin thương mại phi P2W & tái dùng 53 outfit GLB. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_SKIN_ECONOMY.md`
- **[CREATURE_3.0_IDENTITY_COLLECTION.md](./CREATURE_3.0_IDENTITY_COLLECTION.md)** (`~4 KB`) — Hệ thống F: Schema 11 trường, Creature Profile & Collection Book. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_IDENTITY_COLLECTION.md`
- **[CREATURE_3.0_RARITY_DISCOVERY.md](./CREATURE_3.0_RARITY_DISCOVERY.md)** (`~5 KB`) — Hệ thống G: 7 bậc Rarity tách biệt Sưu tầm vs Gameplay. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_RARITY_DISCOVERY.md`
- **[CREATURE_3.0_TECHNICAL_ARCHITECTURE.md](./CREATURE_3.0_TECHNICAL_ARCHITECTURE.md)** (`~7 KB`) — Hệ thống H & I: Mở rộng 100→1.000+ thành phần, Three.js Shared Rig, Atlas & LRU Cache. Raw: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/CREATURE_3.0_TECHNICAL_ARCHITECTURE.md`
- **Thư mục Prototype & Ảnh 3D:** [`creature_001_prototype/`](./creature_001_prototype) ([20 Creatures PNG](./creature_001_prototype/renders/proto_01_20creatures_grid.png) · [Same Parents PNG](./creature_001_prototype/renders/proto_02_same_parents_offspring.png) · [Skin & Forms PNG](./creature_001_prototype/renders/proto_03_skin_and_forms_proof.png) · [Profile UI PNG](./creature_001_prototype/renders/proto_04_creature_profile_ui.png))

## Các Đợt Kiểm Toán Trước — BREEDING-002 (Kiểm Định Di Truyền & Kinh Tế — `CONDITIONAL PASS`) & BREEDING-001

### Bộ 8 Tài Liệu BREEDING-002 (`CONDITIONAL PASS` — READ-ONLY)
- **[BREEDING_002_FINAL_RECOMMENDATION.md](./BREEDING_002_FINAL_RECOMMENDATION.md)** (`~11 KB`) — **Kết luận `CONDITIONAL PASS`**, phân loại minh bạch 5 nhóm A–E, rủi ro R-01..03 & **10 quyết định `B2DEC-01` → `B2DEC-10`** chờ Chủ dự án.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_002_FINAL_RECOMMENDATION.md`
- **[BREEDING_2.0_GENETIC_INHERITANCE_MODEL.md](./BREEDING_2.0_GENETIC_INHERITANCE_MODEL.md)** (`~12 KB`) — Mô hình Di truyền Lưỡng bội 4-Locus `(dom, rec)` + Falconer IV tách 6 lớp độc lập & 9 câu hỏi.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_GENETIC_INHERITANCE_MODEL.md`
- **[BREEDING_2.0_MULTI_GENERATION_SIMULATION.md](./BREEDING_2.0_MULTI_GENERATION_SIMULATION.md)** (`~8 KB`) — Mô phỏng **5 chuỗi đa thế hệ (`Gen 1 → Gen 5`, `10.000` dòng/chuỗi)**: tái xuất hiện gen Rồng (`24.25%`), `SOLAR_DRAGON` (`44.57%`), Common lên `S+` (`55.68%`), `Shiny` `35%` carrier (`42.54%`), pha loãng outcross (`100% → 6.29%`).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_MULTI_GENERATION_SIMULATION.md`
- **[BREEDING_2.0_SOFT_PITY_AUDIT.md](./BREEDING_2.0_SOFT_PITY_AUDIT.md)** (`~6 KB`) — Kiểm định Soft Pity, chứng minh lỗ hổng gian lận Account-wide (`29.07%` vàng), đề xuất Per-Target-Rule Asymptotic (`P_0=22%, P_cap=65%`).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_SOFT_PITY_AUDIT.md`
- **[BREEDING_2.0_ECONOMY_STRESS_TEST.md](./BREEDING_2.0_ECONOMY_STRESS_TEST.md)** (`~9 KB`) — Stress Test 30 ngày **6 nhóm người chơi × 4 chính sách**, bác bỏ cắt phẳng `50–65%` (`M2`), đề xuất **`M3` (`Quota 3/ngày + Lũy tiến`)** giảm gap `220x → 15.63x`.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_ECONOMY_STRESS_TEST.md`
- **[BREEDING_2.0_PLAYER_PROGRESSION_LOOP.md](./BREEDING_2.0_PLAYER_PROGRESSION_LOOP.md)** (`~7 KB`) — Vòng đời 8 giai đoạn của 1 cá thể & 5 trụ cột bảo toàn giá trị `Common`/hiếm/gen/ngoại hình.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_PLAYER_PROGRESSION_LOOP.md`
- **[BREEDING_2.0_MONTE_CARLO_VALIDATION.md](./BREEDING_2.0_MONTE_CARLO_VALIDATION.md)** (`~6 KB`) — Điều tra pháp y con số `15.22%` (lỗi trùng seed `202610000`) & tái kiểm chứng `1.000 / 10.000 / 100.000` lượt (`15.057%`, `95% CI`, $\chi^2$).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_MONTE_CARLO_VALIDATION.md`
- **[BREEDING_2.0_SCALABILITY_ARCHITECTURE.md](./BREEDING_2.0_SCALABILITY_ARCHITECTURE.md)** (`~8 KB`) — Kiến trúc Data-Driven (`66 → 1.000+` loài), `Inverted Tag Rule Engine`, Shadow Schema SQLite & giới hạn VRAM WebGL.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_SCALABILITY_ARCHITECTURE.md`
- **Mã nguồn & Config Mô phỏng Độc lập:** [`breeding_002_sim/run_breeding_002_sim.mjs`](./breeding_002_sim/run_breeding_002_sim.mjs) · [`config/`](./breeding_002_sim/config) · [`sim_results.json`](./breeding_002_sim/output/sim_results.json)

### Tài Liệu BREEDING-001 & HDEX-001/002 (Đã lưu trước đó)
- **[BREEDING_2.0_GAMEPLAY_DESIGN.md](./BREEDING_2.0_GAMEPLAY_DESIGN.md)** (`BREEDING-001`) · **[BREEDING_2.0_SIMULATION_REPORT.md](./BREEDING_2.0_SIMULATION_REPORT.md)** · **[BREEDING_2.0_ECONOMY_ANALYSIS.md](./BREEDING_2.0_ECONOMY_ANALYSIS.md)** · **[BREEDING_2.0_DECISION_LOG.md](./BREEDING_2.0_DECISION_LOG.md)**
- **[HEODEX_2.0_REVIEW_REPORT.md](./HEODEX_2.0_REVIEW_REPORT.md)** (`HDEX-002`) · **[HEODEX_2.0_DECISION_LOG.md](./HEODEX_2.0_DECISION_LOG.md)** · **[HEODEX_2.0_DESIGN_PROPOSAL.md](./HEODEX_2.0_DESIGN_PROPOSAL.md)** (`HDEX-001`)
- **[PIG_COLLECTION_REORGANIZATION_AUDIT.md](./PIG_COLLECTION_REORGANIZATION_AUDIT.md)** (`~63 KB`, kèm 3 sơ đồ Mermaid)
---

## Bản Đọc Liền Mạch Toàn Hệ Thống (Text-Only Master Review)

- **[FULL_TEXT_REVIEW_REPORT.md](./FULL_TEXT_REVIEW_REPORT.md)** (`~76 KB`, 100% văn bản thuần, 0 hình ảnh) — Hợp nhất trọn vẹn 14 phần phân tích gameplay/kinh tế/kiến trúc và 4 phụ lục dữ liệu gốc (**66 loài**, **60 công thức + 9 đề xuất**, **129 API endpoints**, **57 bảng SQLite**).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/FULL_TEXT_REVIEW_REPORT.md`

---

## Bộ 14 Tài Liệu Tách Riêng Theo Chuyên Đề

- **[MASTER_GAMEPLAY_AUDIT_REPORT.md](./MASTER_GAMEPLAY_AUDIT_REPORT.md)** — Báo cáo Tổng hợp Điều hành & Chỉ mục Bằng chứng
1. [01_PROJECT_OVERVIEW.md](./01_PROJECT_OVERVIEW.md) — Tổng quan dự án, Công nghệ & Kiến trúc (Mermaid)
2. [02_GAMEPLAY_SYSTEMS.md](./02_GAMEPLAY_SYSTEMS.md) — Kiểm kê toàn bộ 8 phân hệ Gameplay
3. [03_GAMEPLAY_LOOP.md](./03_GAMEPLAY_LOOP.md) — Phân tích vòng lặp 5–15p / 1 ngày / 7–30 ngày (Mermaid)
4. [04_GAME_ECONOMY.md](./04_GAME_ECONOMY.md) — Kinh tế game, Faucets/Sinks, Bảng giá & Lạm phát
5. [05_PROGRESSION_RETENTION.md](./05_PROGRESSION_RETENTION.md) — Tiến trình Level 1–50, HeoDex & Giữ chân D1/D7/D30
6. [06_SOCIAL_GAMEPLAY.md](./06_SOCIAL_GAMEPLAY.md) — Xã hội Đã triển khai vs Chưa triển khai (`NOT IMPLEMENTED`)
7. [07_WORLD_MAP.md](./07_WORLD_MAP.md) — Phân tích bản đồ 6 Zone (`72m x 56m`) & Khoảng cách 3D vs Modal
8. [08_ART_UX_PERFORMANCE.md](./08_ART_UX_PERFORMANCE.md) — Mỹ thuật 3D, UX Desktop/Portrait, Âm thanh & Benchmark WebGL
9. [09_TECHNICAL_ARCHITECTURE.md](./09_TECHNICAL_ARCHITECTURE.md) — Kiến trúc Frontend/Backend/SQLite, CI & Testing (Mermaid)
10. [10_BUGS_AND_WEAKNESSES.md](./10_BUGS_AND_WEAKNESSES.md) — Danh mục 15 Lỗi, Điểm yếu (`CRITICAL`–`LOW`) & Churn Drivers
11. [11_FUTURE_DIRECTION.md](./11_FUTURE_DIRECTION.md) — Định hướng mở rộng Thế giới Farming Đa Lĩnh Vực
12. [12_PLAYER_EXPERIENCE_ANALYSIS.md](./12_PLAYER_EXPERIENCE_ANALYSIS.md) — Phân tích trải nghiệm giả lập 3 nhóm người chơi
13. [13_MASTER_ASSESSMENT.md](./13_MASTER_ASSESSMENT.md) — Top 10 Mạnh/Yếu/Sửa trước/Cơ hội & Ma trận GDD 2.0
