# PIGORA WORLD — Master Game Audit & Gameplay Analysis (L0 Read-Only)

Kho lưu trữ **chỉ chứa bộ báo cáo kiểm toán & phân tích thiết kế** phục vụ đánh giá sản phẩm và thiết kế **Game Design Document (GDD 2.0)** cho dự án **PIGORA WORLD**.

> **Lưu ý:** Repo này không chứa mã nguồn game, database hay thông tin cấu hình nội bộ. Mọi dữ liệu kỹ thuật, giống heo, công thức và kinh tế đều được trích xuất khách quan ở mức `READ-ONLY` từ codebase (giữ nguyên `66` giống heo, `60` công thức và Production).

---

## Báo Cáo Mới Nhất — HDEX-002 (Phản Biện Độc Lập) & HDEX-001 (Thiết Kế HeoDex 2.0)

- **[HEODEX_2.0_REVIEW_REPORT.md](./HEODEX_2.0_REVIEW_REPORT.md)** (`HDEX-002` — `~49 KB`) — **Báo cáo Phản biện & Kiểm định Độc lập HeoDex 2.0**: chỉ ra `CRIT-01`–`08` từ Source Code & 4 báo cáo đầu vào, phản biện 8 câu hỏi thiết kế, kiểm tra nhất quán 66 giống & 60 công thức, đánh giá UX 3 nhóm người chơi, và đề xuất hiệu chỉnh `DEC-01` → `DEC-12` (`READ-ONLY`).
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_REVIEW_REPORT.md`
- **[HEODEX_2.0_DECISION_LOG.md](./HEODEX_2.0_DECISION_LOG.md)** (`HDEX-001 + HDEX-002` — `~22 KB`) — Hồ sơ **12 quyết định mở (`DEC-01` → `DEC-12`)** đã cập nhật khuyến nghị phản biện `HDEX-002`, giữ nguyên 100% trạng thái `PENDING` chờ Chủ dự án phê duyệt.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_DECISION_LOG.md`
- **[HEODEX_2.0_DESIGN_PROPOSAL.md](./HEODEX_2.0_DESIGN_PROPOSAL.md)** (`HDEX-001` — `~103 KB`, đủ 11 phần & 4 sơ đồ Mermaid) — Thiết kế HeoDex 2.0 gốc: đối chiếu Source Code (`DISC-01`–`03`), 11 Gia tộc, 8 Nguyên tố + `Neutral`, Chủ đề đa nhãn, **bảng 66/66 giống heo (12 cột)**, **60/60 công thức lai (`BF-001` → `BF-060`)**, Di truyền 3 tầng, Combat & Lộ trình 5 giai đoạn.
  - Link Raw Text: `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/HEODEX_2.0_DESIGN_PROPOSAL.md`
- **[PIG_COLLECTION_REORGANIZATION_AUDIT.md](./PIG_COLLECTION_REORGANIZATION_AUDIT.md)** (`~63 KB`, kèm 3 sơ đồ Mermaid) — Kiểm kê toàn diện **66/66 giống heo**, **60/60 công thức lai tạo (`BF-001` → `BF-060`)**, bản đồ phân loại Gia tộc–Nguyên tố–Chủ đề, 5 cụm trùng lặp và định hướng Chiến đấu / Săn Boss / Dungeon.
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
