# PIGORA WORLD — HDEX-001 & HDEX-002: HEODEX 2.0 DECISION LOG

**Dự án:** PIGORA WORLD  
**Nhiệm vụ:** `HDEX-001` (Thiết kế HeoDex 2.0) + **`HDEX-002` (Cập nhật Phản biện Độc lập)**  
**Chế độ:** `READ-ONLY RESEARCH & DESIGN` (Không tự phê duyệt thay Chủ dự án, không sửa code/DB)  
**Tài liệu liên quan:**
- [`HEODEX_2.0_DESIGN_PROPOSAL.md`](HEODEX_2.0_DESIGN_PROPOSAL.md)
- [`HEODEX_2.0_REVIEW_REPORT.md`](HEODEX_2.0_REVIEW_REPORT.md) *(Báo cáo Phản biện & Kiểm định Độc lập `HDEX-002`)*

**Trạng thái:** Chờ Chủ dự án phê duyệt (`PENDING OWNER APPROVAL`)

---

## Hướng dẫn sử dụng Decision Log

Mỗi mục `DEC-XX` dưới đây tóm tắt một vấn đề thực tế từ Source Code kèm cập nhật mới nhất sau khi phản biện độc lập (`HDEX-002`), bao gồm các phương án giải quyết, ưu/nhược điểm, khuyến nghị kỹ thuật đã tinh chỉnh và ô tích phê duyệt dành riêng cho Chủ dự án.

---

## Bảng Tổng Hợp 12 Quyết Định Chờ Phê Duyệt

| Mã | Chủ đề | Mức độ ưu tiên | Khuyến nghị kỹ thuật (`Sau HDEX-002`) | Trạng thái |
|---|---|---|---|---|
| **DEC-01** | Cấu trúc Clan (`DARK_MAGIC`, `FOUR_SYMBOLS`, gộp/tách `NATURE_SEA`) | Cao | Phương án B *(hiệu chỉnh 5 vị trí + Synergy mốc 2)* | `PENDING` |
| **DEC-02** | Bộ Theme đa nhãn (`Winter` vs `Ocean`), 5 Theme tương lai & UI Portrait | Trung bình | Phương án A *(tách đôi `Winter`/`Ocean`, gọn chip mobile)* | `PENDING` |
| **DEC-03** | Xử lý 10+ loài `Neutral`, 16 `Low` & ngăn "đoán hệ theo chữ/màu" | Cao | Phương án B *(đưa 4 loài Ẩm thực gượng ép về `Neutral`, `1.0x` chuẩn)* | `PENDING` |
| **DEC-04** | Định vị `COSMIC_ORDER` & Sửa Vòng Tương Khắc 8 Nguyên tố (`6 + 2`) | Cao | Phương án B *(sửa mâu thuẫn Mục 2 vs 9.2 thành Vòng `6+2` công bằng)* | `PENDING` |
| **DEC-05** | 7 loài cô lập LiveOps (`shared/events.ts`, `shared/liveops.ts`, `community.ts`) | Cao | Phương án B *(Owned-Parent + Legacy Vault trễ mùa)* | `PENDING` |
| **DEC-06** | 4 cặp cạnh tranh, 7 đa công thức, bỏ khóa thời tiết & thêm Breeding Pity | Cao | Phương án B *(Soft Bonus + Target Catalyst + Pity 3 lần)* | `PENDING` |
| **DEC-07** | Cân bằng Combat: Tách chế độ Tự do vs `Cost Cap 14–16`, Gene Forge, DPS sớm | Cao | Phương án A *(cập nhật 2 chế độ + Duplicate Ascension)* | `PENDING` |
| **DEC-08** | Xử lý 2 công thức hạ bậc độ hiếm (`BF-039`, `BF-043`) | Trung bình | Phương án B *(giữ gốc + cảnh báo UI + công thức phụ cùng bậc)* | `PENDING` |
| **DEC-09** | Tứ Tượng, 16 loài cụt nhánh & Tách biệt `Breeding` vs `Awakening` | Cao | Phương án A *(khống chế VRAM `BENCH-40`, không tự đổi model)* | `PENDING` |
| **DEC-10** | Tên gọi trùng lặp, 7 Common procedural & Kho Lưu Trữ Heo (`150–200` slot) | Cao | Phương án B *(bổ sung Kho Lưu Trữ tách khỏi 40 slot 3D)* | `PENDING` |
| **DEC-11** | Đồng bộ `hatchSeconds` (`300s` vs `120s`), `growthSeconds` & Giảm cooldown | Trung bình | Phương án B *(giữ tốc độ nhanh + rút cooldown chủ động)* | `PENDING` |
| **DEC-12** | Lộ trình 5 GĐ, Cổng chống Lạm phát Vàng (`AUD-03`) & Dungeon `Zone 3–6` | Cao | Phương án A *(chèn bước mô phỏng Gold Sink trước GĐ 2)* | `PENDING` |

---

## Chi Tiết Các Quyết Định (`DEC-01` → `DEC-12`)

### DEC-01 — Cấu trúc Gia tộc (`Clan`): `DARK_MAGIC` mỏng, Lỗi `FOUR_SYMBOLS` & Gộp `NATURE_SEA`

* **Bối cảnh thực tế trong dữ liệu:** Proposal gốc đề xuất 11 Clan phủ đủ `66/66` loài (`NATURE_SEA=10`, `DARK_MAGIC=2`).
* **Cập nhật Phản biện `HDEX-002`:** Phát hiện **5 vị trí gán Clan chưa hợp lý**: (1) `heo_ho_ly_tinh` (Hồ Ly 9 Đuôi) không thuộc Tứ Tượng nhưng bị xếp vào `FOUR_SYMBOLS`; (2) `heo_hoang_kim_thanh_long` là Thanh Long nhưng `FOUR_SYMBOLS` lại bị đẩy làm Clan phụ; (3) `heo_nong_dan` bị gắn Clan phụ `ROYAL_WARRIOR` vô căn cứ; (4) `heo_su_tu_nho` (`legendary`) bị xếp vào `MEADOW_CRITTER` cùng heo thường; (5) Nhóm trái cây bị xé lẻ (`heo_vang` ở `MEADOW_CRITTER` vs `dau`/`cam` ở `NATURE_SEA`). Đồng thời **không nên tách `Nature` và `Sea` ngay** vì chỉ có `2–3` loài thuần biển.
* **Phương án:**
  * **Phương án A:** Giữ nguyên hoàn toàn 11 Clan như bảng Mục 4 cũ.
  * **Phương án B (Khuyến nghị đã hiệu chỉnh sau `HDEX-002`):** Giữ 11 Clan (hoặc gộp 10 Clan nếu muốn UI Portrait gọn hơn), **nhưng bắt buộc sửa 5 vị trí sai lệch** (`ho_ly_tinh → DARK_MAGIC` lên `3` loài; `hoang_kim_thanh_long` Song Clan bình đẳng `DRAGON_CLAN` + `FOUR_SYMBOLS`; gỡ `ROYAL_WARRIOR` khỏi `nong_dan`; chuyển `su_tu_nho → ROYAL_WARRIOR`; gom `vang/dau/cam`), đồng thời cho Clan nhỏ kích hoạt Synergy từ mốc **`2` con** (`2/4`) và giữ gộp `NATURE_SEA` cho tới khi Zone 4 đủ `≥7` loài biển.
  * **Phương án C:** Tách ngay `NATURE_SEA` thành `NATURE_FOREST` + `OCEAN_SEA` (`12` Clan).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-02 — Bộ Theme Đa Nhãn, Tách `Winter`/`Ocean`, 5 Theme Tương Lai & UI Portrait

* **Bối cảnh thực tế trong dữ liệu:** Proposal đề xuất `13` Theme đã có + `5` Theme chiến lược tương lai (`Pirate`, `Ninja`, `Robot/Mecha`, `Dinosaur`, `Ancient Civilization`).
* **Cập nhật Phản biện `HDEX-002`:** Theme **`Winter & Ocean`** đang gộp sai 2 chủ đề đối lập (Băng mùa đông vs Biển mùa hè); `Dragon` luôn đi kèm `Mythology & Eastern Beast`; tổng **`18` nhãn Theme** gây quá tải bộ lọc trên màn hình dọc `390×844`.
* **Phương án:**
  * **Phương án A (Khuyến nghị đã cập nhật):** Khóa cơ chế đa nhãn Theme trên HeoDex 2.0, **tách đôi `Winter & Frost` vs `Ocean & Aquatic`**, nhóm lại còn **`8–10` chip Theme chính** trên bộ lọc Portrait `390×844`, và giữ 5 Theme mới làm khung quy hoạch cho Dungeon/mùa sau.
  * **Phương án B:** Chỉ giữ đúng các Theme đang xuất hiện trong 66 giống hiện hữu, chưa quy hoạch 5 Theme mới.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-03 — Xử lý Nhóm `Element = Neutral`, 16 Loài `Confidence = Low` & Cân Bằng Combat

* **Bối cảnh thực tế trong dữ liệu:** Có `10` loài `Neutral` và `16` loài `Confidence = Low` trong `HEODEX_2.0_DESIGN_PROPOSAL.md`.
* **Cập nhật Phản biện `HDEX-002`:** Phát hiện Proposal vẫn gán gượng ép cho 4 loài Ẩm thực (`tra_sua` → `Water`, `nu_hoang_tra_sua` → `Water`, `ca_phe_sua` → `Ice` vì chữ "đá", `hoang_de_banh_quy` → `Earth` vì màu nâu) và `ngoc_bich` (`Water` thay vì `Earth`). Ngoài ra, nếu cho `Neutral` miễn khắc hệ tuyệt đối thì `Tank/Support Neutral` (`xam`, `tieu_thu`, `may_keo_bong`, `meo_may_man`) sẽ biến thành tường đa năng phá mất vai trò Tank đúng hệ (`huyen_vu`, `ho_phach`).
* **Phương án:**
  * **Phương án A:** Gán cứng một trong 8 nguyên tố cho tất cả loài theo màu/tên gọi.
  * **Phương án B (Khuyến nghị đã cập nhật):** Đưa thêm 4 loài Ẩm thực chưa rõ về **`Neutral`** (đổi `ngoc_bich → Earth`), quy định **`Neutral` nhận sát thương `1.0x` chuẩn (không có giảm kháng `0.75x` như Tank đúng hệ)** để bảo toàn giá trị Tank chuyên hệ, đồng thời cho phép `Neutral` nhận hệ tấn công linh hoạt từ **Gen Lặn (`Recessive Element`) hoặc Thức ăn Zone 3**.
  * **Phương án C:** Yêu cầu biên soạn Lore phép thuật mới cho toàn bộ 16 loài `Low` trước khi làm HeoDex 2.0.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-04 — Nhóm `COSMIC_ORDER` (`6` loài) & Sửa Lỗi Bảng Tương Khắc 8 Nguyên Tố

* **Bối cảnh thực tế trong dữ liệu:** `6` loài `COSMIC_ORDER` (`4/6` bậc Celestial) được ánh xạ vào `Lightning/Light/Dark`.
* **Cập nhật Phản biện `HDEX-002`:**
  1. `Cosmic` **chỉ nên là Clan + Theme (`Space & Sci-Fi`)**, không nên thành Nguyên tố thứ 9 (tránh hệ độc quyền late-game).
  2. Phát hiện **mâu thuẫn nghiêm trọng (`CRIT-01`)**: Bảng Mục 2 và Mermaid Mục 9.2 vẽ khác nhau 3 mũi tên; Bảng Mục 2 khiến `Water` & `Ice` yếu toán học (khắc `1`, yếu `2`); còn chữ `Wind` & `Kim` bị nhắc nhầm dù không tồn tại trong 8 hệ.
* **Phương án:**
  * **Phương án A:** Giữ nguyên bảng Mục 2 cũ (chấp nhận `Water/Ice` yếu hơn các hệ khác).
  * **Phương án B (Khuyến nghị đã cập nhật):** Giữ **8 Nguyên tố** (ánh xạ tường minh `Space Tech = Lightning`, `Starlight = Light`, `Void/Gravity = Dark`) và **sửa bảng tương khắc thành Vòng Đối Xứng `6 + 2` công bằng tuyệt đối**: `Fire → Ice → Nature → Earth → Lightning → Water → Fire` (mỗi hệ khắc 1, yếu 1) + `Light ↔ Dark` 2 chiều; xóa bỏ từ `Wind`/`Kim` viết nhầm.
  * **Phương án C:** Mở rộng lên 9 Nguyên tố (thêm `Cosmic`).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-05 — Cầu nối Cho 7 Loài "Cô Lập" LiveOps (`shared/events.ts`, `shared/liveops.ts`, `community.ts`)

* **Bối cảnh thực tế trong dữ liệu:** `heo_lan_su_rong`, `heo_tho_ngoc`, `heo_nu_hoang_tra_sua`, `heo_tien_hoa_anh_dao`, `heo_phi_hanh_gia_meo`, `heo_may_keo_bong`, `heo_rong_vang_hoang_hon` có 0 công thức.
* **Cập nhật Phản biện `HDEX-002`:** Kiểm tra Source Code (`shared/events.ts:L85,96`, `shared/liveops.ts:L384,486-499,680-704`, `server/src/community.ts:L350-359`) chứng minh **cả 7 loài này KHÔNG phải lỗi thiếu công thức, mà là phần thưởng LiveOps có chủ đích** (Sự Kiện Trăng Rằm, Piggy Pass Mùa 1, Gacha Mùa 1 & Mùa 2). Nếu mở công thức lai đại trà `BF-061..067` ngay sẽ phá vỡ doanh thu Pass/Gacha.
* **Phương án:**
  * **Phương án A:** Giữ cô lập vĩnh viễn không bao giờ cho lai (lỗi thời và khóa vĩnh viễn `66/66` HeoDex của người chơi sau).
  * **Phương án B (Khuyến nghị đã hiệu chỉnh sau `HDEX-002`):** Áp dụng **cơ chế 2 lớp**: (1) **Owned-Parent Breeding**: Ai đã sở hữu từ Event/Pass/Gacha thì được cho con đó làm bố/mẹ truyền Gen (xóa bỏ `parentUses=0`); (2) **Legacy Vault Catalyst**: Chỉ mở công thức lai bí mật sau khi mùa đó kết thúc **`≥1–2` chu kỳ** và bắt buộc dùng Xúc tác hiếm kiếm từ Guild/Boss/Token.
  * **Phương án C:** Mở lai tạo tự do `BF-061..067` ngay từ GĐ 2 cho tất cả người chơi.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-06 — Xử lý 4 Cặp Cạnh Tranh, 7 Đầu Ra Đa Công Thức & Chống May Rủi (`Breeding Pity`)

* **Bối cảnh thực tế trong dữ liệu:** Có `4` cặp bố mẹ trùng, `7` đầu ra đa công thức, và `server/src/simulation.ts:L331` có tỷ lệ trượt công thức tới **`28%` (`0.72` thường)** hoặc **`8%` (`0.92` có Catalyst `400G`)**.
* **Cập nhật Phản biện `HDEX-002`:** Đề xuất ở `HDEX-001` dùng thời tiết `snow` hoặc giờ `night/sunset` để khóa công thức sẽ tạo ra rào cản chờ đợi nhân tạo, đi ngược UX chống chờ lâu; đồng thời thiếu cơ chế chống xui cho `8%–28%` trượt ở `simulation.ts`.
* **Phương án:**
  * **Phương án A:** Giữ nguyên cơ chế ngẫu nhiên theo weight hiện tại.
  * **Phương án B (Khuyến nghị đã hiệu chỉnh sau `HDEX-002`):** Giữ đủ 60 công thức luôn mở mọi lúc; biến thời tiết/giờ thành **Soft Bonus (`+15%`)** thay vì khóa cứng; bổ sung **Target Catalyst** (chế từ Zone 3/4 để chọn đích danh nhánh mong muốn trong 4 cặp trùng) + **Breeding Pity (`3` lần — trượt 2 lần cùng công thức thì lần 3 đạt `100%`)**.
  * **Phương án C:** Sửa đổi cặp bố mẹ trong `breeding_matrix.json` để mỗi cặp chỉ có 1 kết quả duy nhất.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-07 — Cân Bằng Combat, Lỗi Toán Học `Cost Cap 16` & Khuyết DPS Giai Đoạn Đầu

* **Bối cảnh thực tế trong dữ liệu:** Proposal đặt trần `Team Cost Cap = 16` cho đội hình 4 heo + 6 Combat Roles.
* **Cập nhật Phản biện `HDEX-002`:**
  1. `Cost Cap = 16` áp cứng cho mọi nội dung là **lỗi toán học**: `20/66` loài là Mythic (`5–6 Cost`) & Celestial (`6 Cost`), khiến người chơi **không bao giờ xếp được team 4 Tứ Tượng (`21 Cost`) hoặc 4 Celestial (`24 Cost`)**.
  2. Nhóm `8` loài `common` + `uncommon` đang có **`0/8` loài `Damage Dealer`** (tân thủ thiếu sát thương đầu game).
  3. Cần chỉnh lại vài Role gán gượng (`heo_chim_canh_cut → Control/Support`, `heo_hoang_de_banh_quy → Support/Tank`, tách `nu_than_anh_sang` khỏi `thien_su`).
  4. Chưa trả lời việc xử lý heo trùng cấp thấp.
* **Phương án:**
  * **Phương án A (Khuyến nghị đã cập nhật):** Tách **2 chế độ Combat** (**Tự Do / Raid** không giới hạn Cost để dùng full 4 Tứ Tượng/Celestial + **Thử thách Tuần `Cost Cap 14–16`**); biến `Common/Rare` thành **Lò Rèn Gen (`Gene Forge`)**, thêm **`Duplicate Ascension`** (hợp nhất heo trùng tăng Sao/chiết Passive) + **`Farm Assist`** (2 slot phụ); gán Role tấn công đầu game rõ cho `heo_shiba` / `common`.
  * **Phương án B:** Áp dụng giới hạn số lượng Celestial tối đa theo cấp ải thay cho `Cost Cap`.
  * **Phương án C:** Không giới hạn Cost ở bất kỳ đâu, bậc cao thắng tuyệt đối.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-08 — Xử lý 2 Công Thức Giảm Bậc Độ Hiếm (`BF-039`, `BF-043`)

* **Bối cảnh thực tế:** `BF-039` (`ac_quy` epic + `vu_tru_tinh_van` celestial → `phu_thuy` epic) và `BF-043` (`rong_lua` legendary + `matcha` uncommon → `rong_ngoc` epic).
* **Cập nhật Phản biện `HDEX-002`:** Xác nhận phân tích giữ công thức gốc + cảnh báo rõ trên UI + bổ sung công thức phụ cùng bậc (`epic × epic`) là hợp lý, nên giữ nguyên khuyến nghị này.
* **Phương án:**
  * **Phương án A:** Giữ nguyên hoàn toàn không cảnh báo và không thêm công thức phụ.
  * **Phương án B (Khuyến nghị):** Giữ `BF-039` và `BF-043`, gắn **cảnh báo trực quan** trên UI lai và bổ sung **công thức phụ cùng bậc** để tránh lãng phí cooldown Celestial.
  * **Phương án C:** Đổi công thức hoặc nâng bậc của `heo_phu_thuy` / `heo_rong_ngoc`.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-09 — Tứ Tượng, 16 Loài Cụt Nhánh & Tách Biệt `Breeding` vs `Awakening`

* **Bối cảnh thực tế:** Có `16` loài nút cụt chỉ làm con (`heo_chu_tuoc` chưa nối Thái Cực `BF-060`); đề xuất thêm `Shiny/Awakening` & nhánh Boss Catalyst (`Dinosaur`, `Ninja`, `Robot`, `Pirate`).
* **Cập nhật Phản biện `HDEX-002`:** Cần tách bạch rõ trên tài liệu: **Tiến hóa cùng loài (`Awakening`)** với **Lai tạo loài mới (`Boss Breeding`)** (vì `ho_phach → Dinosaur` hay `shiba → Ninja` sẽ cần asset mới ở tương lai, không phải biến đổi trực tiếp model gốc đã duyệt); đồng thời `BENCH-40` hiện tại đã đạt `434.73 MB JS Heap` nên hiệu ứng `Shiny/Awakening` trong chuồng **chỉ dùng shader rim-tint / badge nhẹ**, không thêm mesh/particle nặng.
* **Phương án:**
  * **Phương án A (Khuyến nghị đã cập nhật):** Nối gián tiếp `heo_chu_tuoc` & `Thanh Long` vào cơ chế Cộng hưởng Tứ Tượng (`BF-060`/Team Synergy); tách rạch ròi `Awakening` (nội tại, shader tint nhẹ) vs `Boss Breeding` (mở loài mới khi có Art duyệt sau); bảo toàn 100% V5.2 trong chuồng.
  * **Phương án B:** Chỉ nối thêm công thức lai cho `heo_chu_tuoc`, chưa làm cơ chế Awakening.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-10 — Tên Trùng Lặp, 7 Procedural Commons & Kho Lưu Trữ Heo (`150–200` Slot)

* **Bối cảnh thực tế trong Source Code:** `7` loài `Common/Uncommon` chạy procedural-only; một số cặp tên dễ nhầm vai trò; chuồng nuôi giới hạn tối đa `20–40` chỗ.
* **Cập nhật Phản biện `HDEX-002`:** Nếu triển khai hệ thống Di truyền (cày IV `SS`, giữ Phôi Sạch, giữ Passive) mà chuồng chỉ chứa tối đa `20–40` bé, **chuồng sẽ bị kẹt cứng sau ngày đầu tiên**. Cần **Kho Lưu Trữ Heo (`Pig Sanctuary Storage` — `150–200` chỗ không render 3D)** là điều kiện bắt buộc song hành với GĐ 2; đồng thời sửa `ngoc_bich` sang `Earth` để phân biệt rõ với `ngoc_trai` (`Water`).
* **Phương án:**
  * **Phương án A:** Giữ nguyên mô tả cũ và giới hạn `20–40` chỗ chuồng hiện tại.
  * **Phương án B (Khuyến nghị đã cập nhật):** Giữ nguyên toàn bộ `ID/Tên/SVG/GLB` (kể cả `7` procedural), bổ sung **Lore mở rộng + `ngoc_bich=Earth`** trong `shared/heodexMetadata.ts`, và bổ sung **Kho Lưu Trữ Heo (`150–200` slot)** làm hạ tầng bắt buộc trước khi chạy Genetics.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-11 — Đồng bộ `hatchSeconds` (`300s` vs `120s`), `growthSeconds` & Giảm Cooldown Chủ Động

* **Bối cảnh thực tế trong Source Code:** `breeding_matrix.json` ghi `300s` (8 công thức Rare) vs `120s` trong `shared/hatchery.ts`; `11` loài đầu trong `seed.ts` nhanh gấp `2.5x–6.4x` so với `47` loài batch sau (`420/900/1800s`).
* **Cập nhật Phản biện `HDEX-002`:** Ngoài 11 loài đầu, **`47` loài trung–cao cấp còn lại vẫn đang bị chờ `15–60` phút**. Để người chơi không phải ngồi đợi chán, cần kết hợp với tương tác chuồng/nông trại.
* **Phương án:**
  * **Phương án A:** Kéo 11 loài đầu về đúng bảng chậm (`420/900/1800s`) của `shared/retention.ts`.
  * **Phương án B (Khuyến nghị đã cập nhật):** Giữ mốc nhanh `120s` (`shared/hatchery.ts`) & nhịp nhanh của 11 loài đầu; sửa JSON `breeding_matrix.json` khớp runtime; đồng thời bổ sung **cơ chế giảm cooldown/ấp nhanh bằng hành động chủ động** (nông sản Zone 3 chế Thuốc Tăng Tốc, chăm sóc heo trong chuồng).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-12 — Lộ Trình 5 Giai Đoạn & Cổng Chống Siêu Lạm Phát Vàng (`AUD-03`)

* **Bối cảnh thực tế:** Tổng Gold Sink cố định toàn game hiện chỉ có **`54.100G`** (`FULL_TEXT_REVIEW_REPORT.md` — `AUD-03 CRITICAL`), trong khi bán 1 con Celestial lãi `~12.000G`.
* **Cập nhật Phản biện `HDEX-002`:** Proposal `HDEX-001` đề xuất `FORTUNE_FESTIVAL` **cộng thêm Vàng rơi** trong Dungeon — điều này sẽ làm lạm phát `AUD-03` trầm trọng hơn. Cần **cấm cộng thêm Vàng thô ở `FORTUNE_FESTIVAL`** (chuyển sang `+Nguyên liệu Hiếm / Guild Coin`), và chèn **Bước Cân Bằng Gold Sink + Kho Lưu Trữ** làm cổng bắt buộc trước khi mở Genetics/Breeding 2.0.
* **Phương án:**
  * **Phương án A (Khuyến nghị đã cập nhật):** Sửa xong các lỗi thiết kế `CRIT-01..08` + bổ sung **Mô phỏng Gold Sink (Khóa Gen / Catalyst / Hợp Nhất)** và **Kho Lưu Trữ** trước GĐ 2; triển khai tuần tự GĐ 1 → GĐ 5 có kiểm thử sau từng chặng.
  * **Phương án B:** Gộp GĐ 1 + GĐ 2 triển khai ngay khi duyệt.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

> **GHI CHÚ DỪNG (`READ-ONLY`):** Toàn bộ `12` quyết định `DEC-01` → `DEC-12` đều **giữ nguyên trạng thái `PENDING`** sau khi hoàn thành phản biện `HDEX-002`. Đội ngũ Agent dừng chờ phản hồi và quyết định chính thức từ Chủ dự án.
