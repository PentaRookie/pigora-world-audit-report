# PIGORA WORLD — BREEDING-002: KẾT LUẬN KIỂM ĐỊNH & KHUYẾN NGHỊ CUỐI CÙNG

**Mã nhiệm vụ:** `BREEDING-002` *(Genetic Inheritance & Economy Stress Test)*  
**Trạng thái:** **HOÀN TẤT KIỂM ĐỊNH (`READ-ONLY`) — DỪNG CHỜ CHỦ DỰ ÁN PHÊ DUYỆT**  
**Bộ tài liệu đồng hành (8/8):**
1. [`BREEDING_2.0_GENETIC_INHERITANCE_MODEL.md`](BREEDING_2.0_GENETIC_INHERITANCE_MODEL.md)
2. [`BREEDING_2.0_MULTI_GENERATION_SIMULATION.md`](BREEDING_2.0_MULTI_GENERATION_SIMULATION.md)
3. [`BREEDING_2.0_SOFT_PITY_AUDIT.md`](BREEDING_2.0_SOFT_PITY_AUDIT.md)
4. [`BREEDING_2.0_ECONOMY_STRESS_TEST.md`](BREEDING_2.0_ECONOMY_STRESS_TEST.md)
5. [`BREEDING_2.0_PLAYER_PROGRESSION_LOOP.md`](BREEDING_2.0_PLAYER_PROGRESSION_LOOP.md)
6. [`BREEDING_2.0_MONTE_CARLO_VALIDATION.md`](BREEDING_2.0_MONTE_CARLO_VALIDATION.md)
7. [`BREEDING_2.0_SCALABILITY_ARCHITECTURE.md`](BREEDING_2.0_SCALABILITY_ARCHITECTURE.md)
8. `BREEDING_002_FINAL_RECOMMENDATION.md` *(Báo cáo này)*

---

## 1. Kết luận Nghiệm thu Cuối cùng (Mục 12)

### VERDICT: **`CONDITIONAL PASS`** *(Đạt có điều kiện — Cần sửa 4 lỗ hổng trước khi chuyển sang thiết kế triển khai)*

**Vì sao là `CONDITIONAL PASS` (không phải `PASS` hay `FAIL`)?**
- **Không `FAIL`:** Khi thay thế bảng xác suất rời rạc của `BREEDING-001` bằng **Mô hình Lưỡng bội 4-Locus + Falconer IV** (`BREEDING-002`), hệ thống chứng minh được tính nhất quán tuyệt đối qua 5 thế hệ, tái lập được ở `100.000` lượt Monte Carlo, tương thích ngược an toàn với `60` công thức cũ qua Shadow Schema, và có lộ trình mở rộng lên `1.000+` loài.
- **Chưa thể `PASS` ngay nguyên trạng từ `BREEDING-001` vì đã phát hiện 4 lỗ hổng thực tế phải sửa:**
  1. **Kinh tế:** Đề xuất cắt phẳng `50–65%` giá bán heo lai của `BREEDING-001` (`M2`) bị chứng minh là **thuế lũy thoái đè lỗ Newbie (`-1.183G`) trong khi Veteran vẫn in `+973.896G`/30 ngày (`140.8x` gap)** — bắt buộc đổi sang cơ chế **`M3` (Bảo vệ Newbie + Quota `3` con/ngày + Cap lũy tiến `Mythic/Celestial 35–38%`)**.
  2. **Di truyền:** Phải dùng **Kiểu gen 4 Locus thực sự (Lớp 2) tách khỏi `speciesId` (Lớp 1) và `IV` (Lớp 3)**, thay cho việc bốc bảng xác suất độc lập trong `BREEDING-001`.
  3. **Soft Pity:** Phải khóa chặt ở cấp **Per-Target-Rule Asymptotic (`P_cap = 65% < 100%`)** chỉ cho công thức Secret chưa khám phá, đóng lỗ hổng **gian lận Account-wide tiết kiệm `29.07%` vàng** bằng cách spam Common `50G`.
  4. **Phương pháp Mô phỏng:** Đã phát hiện và xử lý lỗi **trùng seed `202610000`** khiến `BREEDING-001` cho ra 3 kịch bản trùng khít `15.22%` (`SS`); xác nhận lại trần `15.00%` hội tụ đúng ở `15.057%` (`±0.113% SE`) tại `N = 100.000` lượt.

---

## 2. Phân loại Minh bạch 5 Nhóm Bằng chứng (Mục 11)

### A. Đã Kiểm chứng Bằng Source Code Hiện tại
- `66` loài (`pig_species`) & `60` công thức lai (`SEED_RECIPES`: `19` cần `catalyst_mutation`, `41` không cần) khớp `breeding_matrix.json`.
- Giá bán thật `computePigSellPriceGold()` (`shared/retention.ts:L231-242` + `server/src/seed.ts`): `common 100G`, `uncommon 287G`, `rare 522G`, `epic 1.339G`, `legendary 3.689G`, `mythic 5.836G`, `celestial 10.524G` (max `13.656G`, baby `5.052G`); Phí Ổ Ấp `50 → 1.200G`.
- Faucets từ Stage 4: `crops.ts`, `aqua.ts`, `sanctuary.ts`, `bounty.ts`; tổng Sink cố định cũ `54.100G` (`AUD-03`).
- `user_pigs` chưa có bất kỳ cột di truyền nào; `simulation.ts:L331,366` chạy `0.72/0.92` (`<= 0.99`) và `mutated: false`.
- `BENCH-40` hiện tại đạt `60 FPS`, nhưng JS Heap đạt `434.73 MB` với `~2.25M` triangles.

### B. Đã Mô phỏng Độc lập (`N = 1.000`, `10.000`, `100.000` Lượt)
- Toàn bộ kết quả tại `docs/game_audit/breeding_002/sim/output/sim_results.json` (`node docs/game_audit/breeding_002/sim/run_breeding_002_sim.mjs`):
  - **Mendel Lưỡng bội `100K`:** `24.84% DD / 50.03% Dn / 25.13% nn` ($\chi^2 = 1.6769$, đạt chuẩn lý thuyết `25/50/25`).
  - **Trần `IV SS = 15%` (`100K`):** `15.057%` (`95% CI [14.837%, 15.280%]`, $z = +0.505$).
  - **5 Chuỗi Đa Thế Hệ (`10K` dòng mỗi chuỗi):** Tái xuất hiện `DRG/DRG` ở F3 (`24.25%`) → `SOLAR_DRAGON` ở F5 (`44.57%`); Common `IV 48 → 71.36` ở F5 (`55.68% S+`); Shiny `Ss × Ss` biểu hiện `42.54%`; `THERMAL_SHOCK` (`49.95%` ở F3); pha loãng khi lai bừa (`100% → 6.29%`).
  - **Soft Pity (`10K` khám phá):** Per-Target-Rule Asymptotic đạt TB `2.938` lượt (`91.61% ≤ 5`, `99.31% ≤ 8`); chứng minh Account-wide Pity bị khai thác giảm `29.07%` chi phí vàng (`9.106G → 6.459G`).
  - **Economy Stress Test (`30` ngày, `6` nhóm × `4` chính sách):** `M1` gap `220.11x`, `M2` (`BREEDING-001`) gap `140.80x` + làm lỗ Newbie (`-1.183G`), **`M3` (`BREEDING-002`) giảm gap về `15.63x`**, giữ Newbie `+7.858G` và ngăn Veteran in tiền vô hạn.

### C. Đề xuất Thiết kế Mới (Chưa có trong Source Code)
- Mô hình 4-Locus Lưỡng bội `(dom, rec)` + Falconer IV + Compound Traits (`SOLAR_DRAGON_RESONANCE`, `THERMAL_SHOCK`).
- Per-Target-Rule Asymptotic Soft-Pity ($P_0=0.22, P_{\text{cap}}=0.65, \lambda=0.28$) chỉ dùng cho Secret chưa mở, hiển thị Cộng Hưởng 3 mức định tính.
- Chính sách Kinh tế `M3` (Daily Market Quota `3` con/ngày + Giảm giá lũy tiến `Mythic/Celestial` + `Heritage Points` nối vào Bùa Khóa Gen/Nâng Kho/Huấn luyện + `Stack Cap` cho Boss Items).
- Vòng đời cá thể 8 giai đoạn (`Training`, `Skill/Compound`, `Charm`, `Farm Assist`, `Stud Registry`) & Kiến trúc Shadow Schema `user_pig_genetics` + Inverted Tag Rule Engine + `Sanctuary Vault` 2D.

### D. Chưa Đủ Dữ Liệu Để Kết Luận
1. **Chưa có bảng Thông số Combat Thực tế (`HP/ATK/DEF/SPD`) & Công thức Sát thương Dungeon:** Để kiểm chứng cân bằng cụ thể giữa `IV SS` vs `IV B`, cũng như hiệu quả thật của `THERMAL_SHOCK` / `SOLAR_DRAGON_RESONANCE`.
2. **Chưa có Dữ liệu Telemetry Người chơi Thực tế (`D1/D7/D30`, phân bố lượng Vàng đang tích trữ trong `server/data/un-in.db`):** Các thông số `dailyBreeds`, `bredSellRate` trong 6 cohort là giả định kịch bản mô phỏng hợp lý chứ chưa đọc từ log hành vi thật trên server live.
3. **Chưa có Tỷ lệ Rơi & Số Lượt Vào Boss Dungeon Thực tế (`Stage 4/5`):** Cần xác nhận sau khi thiết kế Dungeon để khóa chính xác mức `Stack Cap` vật phẩm Boss.

### E. Danh sách Rủi ro & Quyết định Cần Chủ dự án Phê duyệt (`B2DEC-01` → `B2DEC-10`)

#### Bảng Rủi ro Chính
| Mã Rủi ro | Mô tả | Mức độ | Biện pháp Giảm thiểu |
| :--- | :--- | :---: | :--- |
| **R-01** | Người chơi cũ giữ hàng trăm nghìn Vàng từ lỗi `AUD-03` mua sạch nguyên liệu mới ngay ngày đầu. | **Cao** | Khóa vật phẩm Boss/Xúc tác hiếm ở Gameplay (Dungeon/Guild/Quota) thay vì bán không giới hạn bằng Vàng; áp dụng `Stack Cap`. |
| **R-02** | Kho `Sanctuary Vault` & hiệu ứng `Shiny` làm tràn VRAM/DOM trên Mobile Portrait. | **Cao** | `Vault` chỉ lưu DB + render SVG 2D virtualized; Chuồng 3D giữ cap `20–40` con + `Shiny` dùng shader rim-tint nhẹ. |
| **R-03** | Hệ thống `4 Locus` vẫn khó hiểu với tân thủ nếu mở khóa hết từ Lv.1. | **Trung bình** | Progressive Disclosure: chỉ hiện Tab *Phòng Thí Nghiệm Gen* & *Gen Lặn* từ Lv.4–5; chỉ hiện `<= 4` icon badge. |

#### 10 Quyết Định Chờ Chủ Dự Án Phê Duyệt (`PENDING` — Không Tự Duyệt)

| Mã | Quyết định Cần Chủ dự án Chốt | Phương án Khuyến nghị | Phê duyệt của Chủ dự án |
| :--- | :--- | :--- | :--- |
| **B2DEC-01** | Chuyển sang **Mô hình Lưỡng bội 4-Locus + Falconer IV** tách 6 lớp thay bảng xác suất phẳng `BREEDING-001`? | Duyệt Mô hình 4-Locus (tối đa `4` icon/thẻ) | [ ] Đồng ý &nbsp; [ ] Giữ bảng cũ &nbsp; [ ] Khác: `___` |
| **B2DEC-02** | Cho phép **Độ thâm nhập không hoàn toàn `Shiny` (`35%` ở `Ss`, `100%` ở `ss`)** để tạo giá trị ẩn cho carrier? | Đồng ý (`35% Ss / 100% ss`) | [ ] Đồng ý &nbsp; [ ] Chỉ 100% / 0% &nbsp; [ ] Khác: `___` |
| **B2DEC-03** | Cho phép **Compound Traits** (`SOLAR_DRAGON_RESONANCE`, `THERMAL_SHOCK`) khi đủ cặp alen tổ hợp? | Đồng ý (kiểm soát tối đa 1 Compound/con) | [ ] Đồng ý &nbsp; [ ] Chưa mở vội &nbsp; [ ] Khác: `___` |
| **B2DEC-04** | Chốt **Per-Target-Rule Asymptotic Soft-Pity (`P_0=22%, P_cap=65%`)** chỉ cho Secret chưa khám phá (tắt cho Mutation/Shiny/Basic)? | Đồng ý (ẩn số %, chỉ hiện ánh sáng Cộng Hưởng) | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **B2DEC-05** | Thay đề xuất bán phẳng `50–65%` của `BREEDING-001` (`M2`) bằng **Chính sách `M3`** (Bảo vệ Newbie `100%` + Quota `3`/ngày + Lũy tiến `Mythic/Celestial 35–38%`)? | Đồng ý chuyển sang **`M3`** | [ ] Chọn M3 &nbsp; [ ] Chọn M2 &nbsp; [ ] Chọn M4 &nbsp; [ ] Khác: `___` |
| **B2DEC-06** | Chốt **chức năng thật của `Heritage Points`**: đổi Bùa Khóa Gen, mở rộng Kho `Vault`, Target Catalyst & Sửa IV (thay vì chỉ mua đồ trang trí)? | Đồng ý nối vào Progression Sinks | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **B2DEC-07** | Áp **Giới hạn Túi đồ (`Stack Cap`) & `Dungeon Key`** cho Vật phẩm Boss để chống tích trữ đầu cơ? | Đồng ý (cần chốt số cụ thể cùng thiết kế Dungeon) | [ ] Đồng ý &nbsp; [ ] Không giới hạn &nbsp; [ ] Khác: `___` |
| **B2DEC-08** | Phê duyệt **Vòng đời 8 Giai đoạn Cá thể** (thêm `Training`, `Farm Assist`, `Stud Registry`) để giữ giá trị `Common` và heo không-Combat? | Đồng ý đưa vào GDD tổng thể | [ ] Đồng ý &nbsp; [ ] Thu gọn bước &nbsp; [ ] Khác: `___` |
| **B2DEC-09** | Chốt kiến trúc **Shadow Schema (`user_pig_genetics`) + Inverted-Index Tag Rule Engine** nhằm bảo toàn `60` công thức cũ & mở rộng lên `1.000+` loài? | Đồng ý kiến trúc Shadow Schema | [ ] Đồng ý &nbsp; [ ] Khác: `___` |
| **B2DEC-10** | Quy tắc Mở khóa Implementation: **Chỉ lập trình sau khi chốt xong `HDEX` (`DEC-01..12`) + `BREEDING-002` (`B2DEC-01..09`) + Thu dữ liệu Telemetry/Combat**? | Đồng ý giữ trạng thái chờ duyệt trước khi code | [ ] Đồng ý &nbsp; [ ] Khác: `___` |

---

> **THÔNG BÁO DỪNG (`READ-ONLY`):** Nhiệm vụ `BREEDING-002` kết thúc với kết luận **`CONDITIONAL PASS`**. Đội ngũ Agent **không chuyển sang implementation** và **chờ Chủ dự án đánh giá, phê duyệt 10 quyết định `B2DEC-01` → `B2DEC-10`**.
