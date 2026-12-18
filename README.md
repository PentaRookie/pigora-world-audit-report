# PIGORA WORLD — Master Game Audit & Gameplay Analysis (L0 Read-Only)

Kho lưu trữ **chỉ chứa bộ báo cáo kiểm toán & phân tích thiết kế** phục vụ đánh giá sản phẩm và thiết kế **Game Design Document (GDD 2.0)** cho dự án **PIGORA WORLD**.

> **Lưu ý:** Repo này không chứa mã nguồn game, database hay thông tin cấu hình nội bộ. Mọi dữ liệu kỹ thuật, giống heo, công thức và kinh tế đều được trích xuất khách quan ở mức `READ-ONLY` từ codebase (giữ nguyên `66` giống heo, `60` công thức và Production).

---

## Báo Cáo Mới Nhất — BREEDING-001 (Thiết Kế & Mô Phỏng Breeding 2.0) & HDEX-001/002

- **[BREEDING_2.0_GAMEPLAY_DESIGN.md](./BREEDING_2.0_GAMEPLAY_DESIGN.md)** (`BREEDING-001` — `~30 KB`) — Thiết kế tổng thể Breeding 2.0 (`Basic`, `Genetic 3 tầng`, `Secret Rule Engine + 3 tầng Manh mối`, `Mutation Boss/Z3-Z4`), kiểm toán 60 công thức + B-DISC-01..06, quy trình UX 10 bước, xử lý cá thể trùng lặp & 10 tiêu chuẩn đánh giá (READ-ONLY).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_GAMEPLAY_DESIGN.md`
- **[BREEDING_2.0_SIMULATION_REPORT.md](./BREEDING_2.0_SIMULATION_REPORT.md)** (`BREEDING-001` — `~18 KB`) — Mô hình xác suất kiểm chứng (tổng = 100%, trần IV SS <= 15%, Soft-Pity +10%/miss), mô phỏng từ đầu đến cuối **5 tình huống (CASE 01–05)** & **Monte Carlo 1.000 / 10.000 lượt**.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_SIMULATION_REPORT.md`
- **[BREEDING_2.0_ECONOMY_ANALYSIS.md](./BREEDING_2.0_ECONOMY_ANALYSIS.md)** (`BREEDING-001` — `~10 KB`) — Phân tích chi phí, thời gian, chống FOMO/tích trữ, nguồn vật phẩm Boss/Z3-Z4 và 3 kịch bản kinh tế chống lạm phát AUD-03 (A/B/C, rõ nhãn [GIẢ ĐỊNH]).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_ECONOMY_ANALYSIS.md`
- **[BREEDING_2.0_DECISION_LOG.md](./BREEDING_2.0_DECISION_LOG.md)** (`BREEDING-001` — `~13 KB`) — Hồ sơ **12 quyết định mở (BDEC-01 → BDEC-12)** giữ nguyên trạng thái PENDING chờ Chủ dự án phê duyệt.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/BREEDING_2.0_DECISION_LOG.md`
- **[HEODEX_2.0_REVIEW_REPORT.md](./HEODEX_2.0_REVIEW_REPORT.md)** (`HDEX-002` — `~49 KB`) — Báo cáo Phản biện & Kiểm định Độc lập HeoDex 2.0 (CRIT-01..08, phản biện 8 câu hỏi & UX 3 nhóm).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_REVIEW_REPORT.md`
- **[HEODEX_2.0_DECISION_LOG.md](./HEODEX_2.0_DECISION_LOG.md)** (`HDEX-001 + HDEX-002` — `~22 KB`) — Hồ sơ **12 quyết định HeoDex (DEC-01 → DEC-12)** trạng thái PENDING.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_DECISION_LOG.md`
- **[HEODEX_2.0_DESIGN_PROPOSAL.md](./HEODEX_2.0_DESIGN_PROPOSAL.md)** (`HDEX-001` — `~103 KB`, đủ 11 phần & 4 sơ đồ Mermaid) — Thiết kế HeoDex 2.0 gốc (**66/66 giống**, **60/60 công thức lai**).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_DESIGN_PROPOSAL.md`
- **[PIG_COLLECTION_REORGANIZATION_AUDIT.md](./PIG_COLLECTION_REORGANIZATION_AUDIT.md)** (`~63 KB`, kèm 3 sơ đồ Mermaid) — Kiểm kê **66/66 giống heo** & **60/60 công thức lai tạo**.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/PIG_COLLECTION_REORGANIZATION_AUDIT.md`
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
