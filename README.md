# PIGORA WORLD — Master Game Audit & Gameplay Analysis (L0 Read-Only)

Kho lưu trữ **chỉ chứa bộ báo cáo kiểm toán & phân tích gameplay** phục vụ đánh giá sản phẩm và thiết kế lại **Game Design Document (GDD 2.0)** cho dự án **PIGORA WORLD**.

> **Lưu ý:** Repo này không chứa mã nguồn game, database hay thông tin cấu hình nội bộ. Mọi dữ liệu kỹ thuật và kinh tế đều được trích xuất khách quan ở mức `L0 – Read-Only Audit` tại mốc commit `c23285d` (+ ghi nhận minh bạch phần đang phát triển `Wave 219` và trạng thái Live).

---

## Bản Đọc Liền Mạch Đầy Đủ Nhất (Khuyên dùng cho Người đọc & ChatGPT)

- **[FULL_TEXT_REVIEW_REPORT.md](./FULL_TEXT_REVIEW_REPORT.md)** (`~76 KB`, 100% văn bản thuần, 0 hình ảnh) — Hợp nhất trọn vẹn 14 phần phân tích chuyên sâu và 4 phụ lục dữ liệu gốc (**66 loài heo**, **60 công thức lai tạo + 9 đề xuất**, **129 API endpoints**, **57 bảng SQLite**).
  - Link Raw Text (tải/đọc thẳng): `https://raw.githubusercontent.com/PentaRookie/pigora-world-audit-report/main/FULL_TEXT_REVIEW_REPORT.md`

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
