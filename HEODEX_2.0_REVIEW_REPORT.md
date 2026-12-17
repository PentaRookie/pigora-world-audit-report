# PIGORA WORLD — HDEX-002: BÁO CÁO PHẢN BIỆN & KIỂM ĐỊNH THIẾT KẾ HEODEX 2.0

**Mã nhiệm vụ:** `HDEX-002`  
**Chế độ:** `READ-ONLY` *(Không sửa code, database, GLB, SVG, công thức lai hay production; không tự phê duyệt thay Chủ dự án)*  
**Tài liệu đầu vào đã đối chiếu:**
- `HEODEX_2.0_DESIGN_PROPOSAL.md` (`89,496 bytes`, `11` phần, `66` giống, `60` công thức)
- `HEODEX_2.0_DECISION_LOG.md` (`17,303 bytes`, `DEC-01` → `DEC-12`)
- `FULL_TEXT_REVIEW_REPORT.md` (`67,226 bytes`)
- `PIG_COLLECTION_REORGANIZATION_AUDIT.md` (`55,283 bytes`)
- Đối chiếu trực tiếp Source Code: `server/src/seed.ts`, `server/src/simulation.ts` (L316–L377), `server/src/community.ts` (L350–L359), `shared/events.ts`, `shared/liveops.ts`, `shared/hatchery.ts`, `shared/retention.ts`.

---

## 1. Tóm tắt Điều hành & Phân loại Kiểm định

Sau khi kiểm định độc lập toàn bộ `66` giống heo, `60` công thức lai, bảng hệ thống nguyên tố–gia tộc–vai trò chiến đấu–di truyền–tiến hóa và đối chiếu ngược với mã nguồn vận hành thực tế, báo cáo kết luận **thiết kế `HEODEX_2.0_DESIGN_PROPOSAL.md` hiện CHƯA ĐỦ ĐIỀU KIỆN ĐỂ PHÊ DUYỆT NGUYÊN TRẠNG**. Dù khung ý tưởng tổng thể đúng hướng, tài liệu đang mắc **8 sai sót trọng yếu (`CRIT-01` → `CRIT-08`)** về toán học chiến đấu, mô hình LiveOps/kinh tế, mâu thuẫn nội tại giữa bảng và sơ đồ, và phân loại sai một số nhân vật chủ chốt.

### 1.1. Những phần NÊN GIỮ NGUYÊN
1. **Định hướng biến HeoDex 2.0 thành Registry trung tâm** kết nối 5 hệ thống tương lai (`Genetic`, `Breeding 2.0`, `Combat`, `Dungeon/Boss`, `Evolution`).
2. **Nguyên tắc bảo toàn 100% di sản hiện có:** Không xóa/sửa ID, độ hiếm, `60` công thức gốc, `SVG`, hay các mô hình `GLB` đã duyệt (đặc biệt `heo_hoang_kim_thanh_long` V5.2 Option A).
3. **Kiến trúc Di truyền tách 3 tầng** (`Cố định của giống` / `Cá thể IV + Tính cách` / `Truyền cho đời con`) — đây là điểm sáng giá trị nhất để chống "mọi heo cùng loài đều vô hồn như nhau".
4. **Cơ chế Theme đa nhãn** (`1–3` Theme/loài), tách biệt "thế giới quan trang trí" khỏi "dòng họ/nguồn gốc (`Clan`)".
5. **Tính trung thực dữ liệu:** Đã ghi nhận 3 sai lệch Source Code (`DISC-01..03`) và gắn cột `Confidence` (`High=34`, `Medium=16`, `Low=16`) thay vì ngụy tạo lore.

### 1.2. Những phần CẦN CHỈNH SỬA NGAY TRƯỚC KHI DUYỆT (`CRIT-01` → `CRIT-08`)

| Mã lỗi | Trọng tâm sai sót | Bằng chứng cụ thể | Tác động nếu giữ nguyên |
| :--- | :--- | :--- | :--- |
| **CRIT-01** | **Mâu thuẫn nội bộ bảng Nguyên tố vs Mermaid & mất cân đối khắc hệ** | Bảng Mục 2 viết `Nature` khắc `Earth` & `Lightning`, `Earth` khắc `Lightning` & `Water`, `Lightning` khắc `Water` & `Ice`; nhưng sơ đồ Mermaid Mục 9.2 lại xóa 3 mũi tên (`Nature→Lightning`, `Earth→Water`, `Lightning→Ice`) và tự thêm `Ice→Water` vốn không có trong Bảng Mục 2. Hơn nữa ở Mục 2: `Fire/Nature/Earth/Lightning` khắc `2` hệ, trong khi `Water` & `Ice` chỉ khắc `1` hệ nhưng bị `2` hệ khắc! | Triển khai sai bảng hệ số combat; `Water` và `Ice` trở thành hệ phế hoàn toàn trong PvE/Dungeon. |
| **CRIT-02** | **Đánh giá sai bản chất 7 loài "cô lập" (`LiveOps Exclusive`)** | Proposal coi `heo_lan_su_rong`, `heo_tho_ngoc`, `heo_nu_hoang_tra_sua`, `heo_tien_hoa_anh_dao`, `heo_phi_hanh_gia_meo`, `heo_may_keo_bong`, `heo_rong_vang_hoang_hon` là "lỗi thiết kế cần nối công thức `BF-061..067`". Thực tế code xác nhận cả 7 đều là **phần thưởng LiveOps có chủ đích**: `shared/events.ts` (L85, L96: Sự Kiện Trăng Rằm), `shared/liveops.ts` (L384: Piggy Pass Mùa 1; L486–499, L680–704: Gacha Mùa 1 & Mùa 2) và `server/src/community.ts` (L350–359). | Mở công thức lai đại trà ngay sẽ tự triệt tiêu giá trị bán Piggy Pass, Gacha Banner và Event Trăng Rằm. |
| **CRIT-03** | **Lỗi toán học `Team Cost Cap = 16` cứng nhắc** | Có tới `20/66` loài (`30.3%`) nằm ở bậc `Mythic` (`5–6 Cost`) & `Celestial` (`6 Cost`). Với trần cứng `16 Cost` cho đội hình 4 heo, người chơi **không bao giờ xếp nổi** đội hình 4 Tứ Tượng (`6+5+5+5 = 21`) hay 4 Celestial (`24`). | Gây ức chế cực mạnh cho người chơi sưu tập lâu năm khi bị cấm dùng chính các thần thú mình cày được. |
| **CRIT-04** | **Sai lệch phân loại Clan ở nhiều nhân vật trụ cột** | `heo_ho_ly_tinh` (Hồ Ly Chín Đuôi) không thuộc Tứ Tượng nhưng bị xếp vào `FOUR_SYMBOLS` (`5` loài), trong khi `DARK_MAGIC` chỉ còn `2` loài; `heo_hoang_kim_thanh_long` bị đẩy xuống Clan phụ `FOUR_SYMBOLS`; `heo_nong_dan` mang Clan phụ `ROYAL_WARRIOR`; bộ trái cây bị xé sang 3 Clan (`dau/cam` → `NATURE_SEA`, `matcha/socola` → `FOOD_SWEETS`, `vang` → `MEADOW_CRITTER`); `heo_su_tu_nho` (`legendary`, `aura=fire`) nằm lạc ở `MEADOW_CRITTER`. | Làm hỏng tính hợp lý thế giới quan và khiến người chơi không kích hoạt được Clan Synergy cho `DARK_MAGIC`. |
| **CRIT-05** | **Mất cân bằng 2 đầu của trạng thái `Neutral`** | `10` loài `Neutral` vừa không bị khắc hệ (`+0%` sát thương nhận vào), vừa không tạo được sát thương khắc hệ (`+25%`) lên Boss. | Tank/Support `Neutral` (`heo_xam`, `heo_tieu_thu`, `heo_may_keo_bong`, `heo_meo_may_man`) biến thành "tường đa năng miễn khắc hệ" ở mọi Dungeon; còn DPS `Neutral` lại yếu thế khi gặp Boss đòi phá khiên hệ. |
| **CRIT-06** | **Khóa công thức theo thời tiết/giờ thực + Thiếu Breeding Pity & Kho Lưu Trữ** | Proposal đề xuất khóa công thức theo `snow`, `night`, `sunset` để giải quyết 4 cặp trùng/cô lập. Trong khi `server/src/simulation.ts` (L331) đang có tỷ lệ trượt công thức tới **`28%`** (`0.72` không catalyst) hoặc **`8%`** (`0.92` có catalyst) mà không có bộ đếm Pity; và chuồng nuôi giới hạn tối đa `20–40` chỗ. | Khóa theo giờ/thời tiết tạo wait-wall nhân tạo đi ngược UX chống chờ lâu; thiếu Pity khiến người chơi tốn tài nguyên trượt liên tiếp; thiếu Kho Lưu Trữ làm kẹt chuồng khi nuôi nhiều biến thể IV/Shiny. |
| **CRIT-07** | **Quá tải bộ lọc UI Portrait `390×844` & Khuyết `Damage Dealer` giai đoạn đầu** | Gộp `11` Clan + `9` Element + `18` Theme + `6` Role = **`44` nhãn lọc** (trong đó `13` Theme đang có + `5` dự kiến); đồng thời nhóm `8` loài `common` + `uncommon` có **`0/8` loài mang vai trò `Damage Dealer`** (lên tới `rare` mới có mỗi `heo_shiba` bị gán tạm). | Màn hình dọc `390×844` bị ngập chip lọc rối mắt; tân thủ thiếu sát thương chủ lực ở những trận đầu. |
| **CRIT-08** | **Chưa giải quyết Siêu lạm phát Vàng (`AUD-03`) & Thiếu kiểm soát VRAM 3D** | `FULL_TEXT_REVIEW_REPORT.md` chỉ rõ tổng Gold Sink cố định toàn game chỉ là **`54.100G`**, trong khi bán `4–5` con Celestial (`~12.000G` lãi/con) đã vượt trần. Thế nhưng Proposal lại đề xuất `FORTUNE_FESTIVAL` **cộng thêm Vàng rơi**, làm lạm phát nặng hơn; đồng thời đề xuất thêm `Shiny / Variant Aura` khi `BENCH-40` đã chạm `434.73 MB` JS Heap và `~2.25M` triangles. | Nền kinh tế sụp đổ nhanh hơn khi mở Dungeon; thêm mesh/particle aura ồ ạt dễ gây tụt FPS/tràn VRAM trên mobile tầm trung. |

### 1.3. Những phần CHƯA ĐỦ DỮ LIỆU
1. **Thiếu Lore gốc cho `16` loài `Confidence = Low`** trong `server/src/seed.ts`: Chưa đủ căn cứ để chốt nguyên tố cố định cho nhóm Ẩm thực (`tra_sua`, `nu_hoang_tra_sua`, `ca_phe_sua`, `hoang_de_banh_quy`, `banh_macaron`, `may_keo_bong`, `socola`), Thú cưng/Đời thường (`hong`, `vang`, `xam`, `tieu_thu`, `shiba`, `meo_may_man`), và Vũ trụ (`phi_hanh_gia`, `phi_hanh_gia_meo`, `vu_tru_tinh_van`).
2. **Thiếu bảng mô phỏng cân bằng kinh tế (Gold Sink / Faucet Projection):** Chưa có số liệu chi phí vàng mỗi lần lai đột biến, tẩy/chuyển Gen, vào Dungeon để kiểm chứng khả năng triệt tiêu lạm phát `AUD-03`.
3. **Chưa có quyết định thương mại từ Chủ dự án cho 7 loài LiveOps:** Chưa biết Chủ dự án muốn giữ **độc quyền Event/Pass/Gacha vĩnh viễn** hay **mở khóa qua Vault sau khi kết thúc mùa**.
4. **Chưa có công thức chỉ số Combat định lượng:** Chưa chốt bảng `HP / ATK / DEF / SPD` chuẩn theo Rarity để kiểm chứng mức chênh `1.35x–1.55x` và công thức giảm lượt chờ (`cooldown`).

---

## 2. Phản biện Độc lập 8 Câu hỏi Trọng tâm

### Câu 1: 11 Clan có thực sự hợp lý không?
- **Kết luận phản biện:** **KHÔNG tối ưu** cho quy mô `66` loài hiện tại.
- **Vấn đề cốt lõi:**
  - Phân bổ quá lệch: `DARK_MAGIC` chỉ có `2` loài (`heo_ac_quy`, `heo_phu_thuy`) — quá mỏng để vận hành cơ chế Clan Synergy (thường cần `2/3/4` cá thể), trong khi `NATURE_SEA` phình tới `10` loài.
  - Bố trí thiếu nhất quán: `heo_ho_ly_tinh` (Hồ Ly 9 Đuôi — yêu tinh huyễn thuật Á Đông) bị ép vào `FOUR_SYMBOLS` (vốn chỉ có 4 thánh thú Thanh Long, Bạch Hổ, Chu Tước, Huyền Vũ + Thái Cực); ngược lại `heo_hoang_kim_thanh_long` lại đứng ở `DRAGON_CLAN` và chỉ nhận `FOUR_SYMBOLS` làm Clan phụ. `heo_nong_dan` mang Clan phụ `ROYAL_WARRIOR` không có căn cứ. `heo_vang` (Mơ Vàng) đứng ở `MEADOW_CRITTER` trong khi `heo_dau` & `heo_cam` đứng ở `NATURE_SEA`.
- **Các phương án thay thế:**
  - **Phương án A (Sửa nhẹ trong khung 11 Clan):** Giữ 11 Clan nhưng chuyển `heo_ho_ly_tinh` sang `DARK_MAGIC` (lên `3` loài), chỉnh `heo_hoang_kim_thanh_long` thành Song Tộc ngang hàng (`DRAGON_CLAN` + `FOUR_SYMBOLS`), gỡ `ROYAL_WARRIOR` khỏi `heo_nong_dan`, chuyển `heo_su_tu_nho` sang `ROYAL_WARRIOR`, và gom `heo_vang` về chung nhóm trái cây.
  - **Phương án B (Khuyến nghị — Tinh gọn xuống 10 Clan Cân bằng):** Giữ `10` Clan cốt lõi: hợp nhất `MEADOW_CRITTER` + `FORTUNE_FESTIVAL` (hoặc gộp `ICE_SNOW` `4` loài với `NATURE_SEA`? Không nên vì Băng khác Thảo mộc; cách sạch nhất là **tinh gọn xuống 10 Clan bằng cách hợp nhất `DRAGON_CLAN` + `FOUR_SYMBOLS`? Không nên mất bản sắc Tứ Tượng** — cách hợp lý nhất cho `66` loài là **giữ 10 Clan bằng cách gộp `MEADOW_CRITTER` (chỉ có 4–6 loài thường không trang phục) làm phân nhóm `ORIGIN / FARM` hoặc giữ 10 Clan theo danh sách Gợi ý ban đầu của HDEX-001** bằng cách xếp nhóm nông trại/thú cưng vào `NATURE` & `ROYAL/FESTIVAL`). Nếu Chủ dự án vẫn muốn tách riêng Heo Đời Thường (`MEADOW_CRITTER`), dùng **Phương án A (11 Clan đã sửa lỗi phân bổ)** và đặt mốc kích hoạt Synergy cho `DARK_MAGIC`/`ICE_SNOW` từ **2 con** (`2/4`) thay vì bắt buộc `3/4`.
  - **Phương án C:** Giữ nguyên hoàn toàn 11 Clan trong Proposal chờ thêm loài mới ở các mùa sau.
- **Ưu / Nhược điểm & Khuyến nghị cuối cùng:**
  - *A:* Giữ độ chi tiết tối đa cho HeoDex, sửa được lỗi Tứ Tượng & DARK_MAGIC ngay; nhược điểm là UI lọc có 11 mục hơi dài trên màn hình dọc.
  - *B (10 Clan — gộp `MEADOW_CRITTER` về đúng gốc Nông Sản/Thảo Nguyên `NATURE` hoặc `ORIGIN`):* Giao diện Portrait gọn hơn, mỗi Clan tối thiểu `3–4` loài trở lên; nhược điểm là nhóm heo hồng/sữa/xám không thuần "Thiên nhiên hoang dã".
  - **Khuyến nghị:** **Chọn Phương án A (11 Clan đã hiệu chỉnh vị trí `ho_ly_tinh`, `su_tu_nho`, `nong_dan`, `vang`) nếu ưu tiên tách bạch Heo Khởi Nguyên khỏi Thần Thú Rừng; HOẶC dùng cơ chế hiển thị 2 tầng trên UI Portrait** (mặc định chỉ hiện nhóm Clan chính phổ biến, bấm "Mở rộng" để xem đủ 11).

### Câu 2: Có nên tách `Nature` và `Sea` thành hai gia tộc?
- **Kết luận phản biện:** **KHÔNG NÊN tách ở bộ `66` giống hiện tại.**
- **Lý do thực tế:** Đếm chính xác trong `66` giống, chỉ có đúng **`2` loài thuần Biển** (`heo_ky_lan_bien`, `heo_tien_ca_ngoc`) và `1` loài hồ nước ngọt (`heo_thien_nga_trang`, còn `heo_chim_canh_cut` thuộc cực Băng `ICE_SNOW`). Nếu tách ra `OCEAN_SEA` ngay lúc này sẽ đẻ ra một gia tộc chỉ có **`2–3` thành viên**, lặp lại đúng khuyết tật mỏng quân số của `DARK_MAGIC`.
- **Phương án thay thế:**
  - **Phương án A (Khuyến nghị):** Giữ gộp Clan `NATURE_SEA` (`9–10` loài) trong Giai đoạn 1–2; đồng thời **tách đôi Theme `Winter & Ocean`** thành **`Winter & Frost`** và **`Ocean & Aquatic`** để người chơi vẫn lọc riêng được heo biển. Chỉ tách thành Clan `OCEAN_SEA` độc lập khi bản cập nhật **Zone 4 Aqua Farm + Theme `Pirate`** bổ sung đạt tối thiểu **`6–7` loài biển**.
  - **Phương án B:** Tách ngay `OCEAN_SEA` (`3` loài) để đồng bộ sớm với Zone 4 Aqua Farm.
- **Khuyến nghị cuối cùng:** **Phương án A** — không tạo Clan rỗng, chuẩn bị sẵn Theme để tách Clan không đau đớn khi Zone 4 ra mắt thêm sinh vật biển.

### Câu 3: 8 Element có đủ khả năng mở rộng lâu dài?
- **Kết luận phản biện:** **ĐỦ và ĐÚNG CHUẨN** cho game chiến thuật sưu tầm lâu dài, **NHƯNG bảng tương khắc hiện tại trong `HEODEX_2.0_DESIGN_PROPOSAL.md` đang sai và mâu thuẫn nội bộ**.
- **Bằng chứng lỗi:**
  - Bảng Mục 2 tạo ra sự bất công toán học: `Fire` (khắc `2`), `Nature` (khắc `2`), `Earth` (khắc `2`), `Lightning` (khắc `2`), trong khi `Water` chỉ khắc `1` (`Fire`) nhưng bị `2` hệ khắc (`Earth`, `Lightning`), và `Ice` chỉ khắc `1` (`Nature`) nhưng bị `2` hệ khắc (`Fire`, `Lightning`).
  - Mermaid Mục 9.2 lại vẽ khác hoàn toàn Bảng Mục 2 (tạo vòng 5 hệ `Fire → Nature → Earth → Lightning → Water → Fire` + nhánh cụt `Fire → Ice → Water/Nature`).
- **Phương án thay thế cho cấu trúc 8 Element:**
  - **Phương án A (Khuyến nghị — Vòng Đối Xứng 6 + 2):**
    - 6 nguyên tố tự nhiên khép thành **vòng tròn công bằng tuyệt đối (mỗi hệ khắc đúng 1 hệ `+25%` và yếu trước đúng 1 hệ)**: `Fire` → `Ice` → `Nature` → `Earth` → `Lightning` → `Water` → `Fire`.
    - 2 nguyên tố tối thượng đối xứng 2 chiều: `Light` ↔ `Dark` (`+25%` lên nhau, trung tính `1.0x` với 6 hệ tự nhiên).
    - **Mở rộng chiều sâu dài hạn:** Không cần tăng lên 10–12 hệ (rất loãng đội hình và khó đọc trên mobile). Thay vào đó mở cơ chế **Song Hệ / Phản Ứng Nguyên Tố (`Elemental Resonance`)**: Ví dụ `Fire + Water` (Hơi Nước giảm chính xác), `Ice + Lightning` (Siêu Dẫn giảm DEF), `Nature + Water` (Sinh Trưởng tăng Heal).
  - **Phương án B:** Mở rộng lên 9–10 hệ (thêm `Wind` và `Cosmic/Metal`). Tuy nhiên ngay tại bộ 66 giống hiện tại, hệ `Dark` mới có 2–3 loài và `Lightning` mới có 1 loài rõ 100% (`heo_bach_ho`), nên việc đẻ thêm hệ thứ 9–10 sẽ khiến nhiều hệ chỉ có 1–3 con.
- **Khuyến nghị cuối cùng:** Giữ **8 Element + chuẩn hóa thành Vòng Đối Xứng 6 + 2**; sửa khớp 100% giữa Mục 2 và Mermaid Mục 9.2; xóa chữ `Wind` viết nhầm ở dòng `heo_hoang_kim_thanh_long` và dòng `Fire Resonance`.

### Câu 4: `Neutral` có gây mất cân bằng chiến đấu không?
- **Kết luận phản biện:** **CÓ — gây mất cân bằng ở cả 2 đầu nếu áp dụng máy móc như Proposal.**
- **Phân tích hai thái cực:**
  1. **Thái cực quá mạnh (Defensive Loophole):** Theo Proposal, `Neutral` "không bị khắc chế bởi 8 hệ" và "an toàn để đi mọi Dungeon khắc hệ". Điều đó biến `heo_xam` (Tank), `heo_tieu_thu` (Healer), `heo_may_keo_bong` (Tank/Support), `heo_meo_may_man` (Support) thành lựa chọn **tối ưu bất chấp nguyên tố của Boss** — triệt tiêu động lực nuôi Tank/Healer đúng hệ cho từng Dungeon (ví dụ không cần nuôi `heo_huyen_vu` khi đánh Boss `Lightning`).
  2. **Thái cực quá yếu (Offensive Ceiling):** Trong các game Turn-based có cơ chế **Khiên Nguyên Tố / Điểm Yếu Boss**, đòn đánh `Neutral` không thể phá khiên khắc hệ và mất vĩnh viễn `+25%` sát thương nguyên tố, khiến mọi `Neutral` thuần túy bị loại khỏi các trận săn Boss tốc độ cao.
- **Phương án thay thế:**
  - **Phương án A (Khuyến nghị — "Phôi Linh Hoạt" + Hấp thụ Thức ăn):**
    - `Neutral` không phải "miễn nhiễm điểm yếu tuyệt đối"; thay vào đó, Boss dùng đòn Đặc Biệt lên hệ `Neutral` vẫn gây sát thương `1.0x` chuẩn (không được giảm kháng như các Tank đúng hệ vốn chỉ nhận `0.75x` từ hệ mình khắc!). Nhờ vậy `Tank` đúng hệ (`huyen_vu`, `ho_phach`) **cứng hơn `Neutral` `25%` ở đúng Dungeon của mình**.
    - Bù lại, `Neutral` sở hữu đặc quyền **linh hoạt 100%**: tự động nhận Nguyên tố Tấn công tạm thời theo **Recessive Element** (lai từ bố/mẹ) hoặc **Thức ăn Nguyên tố** nấu từ nông sản Zone 3 Crop Farm trước khi vào Dungeon.
  - **Phương án B:** Gán cứng toàn bộ `10` loài `Neutral` hiện tại về 8 hệ cơ bản (tuy nhiên thiếu căn cứ từ `seed.ts`).
- **Khuyến nghị cuối cùng:** **Phương án A** — giữ `Neutral` như một lợi thế "tính linh hoạt cao và phôi di truyền sạch", nhưng giữ ưu thế phòng thủ `0.75x` sát thương nhận vào cho các Tank/Support đúng hệ để không biến `Neutral` thành Tank đa năng phá game.

### Câu 5: Nhóm `Cosmic` nên là Nguyên tố riêng hay chỉ là Theme?
- **Kết luận phản biện:** **CHỈ NÊN LÀ CLAN (`COSMIC_ORDER`) + THEME (`Space & Sci-Fi`)**, tuyệt đối **KHÔNG làm Nguyên tố thứ 9**.
- **Lý do phản biện:**
  - Trong `6` loài `COSMIC_ORDER` (`heo_phi_hanh_gia`, `heo_phi_hanh_gia_meo`, `heo_vu_tru_tinh_van`, `heo_ngan_ha`, `heo_chi_ton_vu_tru`, `heo_chien_than_khong_gian`), có tới **`4/6` loài là `celestial` và `1/6` là `legendary`**.
  - Nếu biến `Cosmic` thành Nguyên tố thứ 9, đây sẽ trở thành một **"nguyên tố nhà giàu / late-game độc quyền"**, người chơi mới gần như không tiếp cận được trước khi lên bậc `Epic/Celestial`, lại phá vỡ vòng tròn đối xứng của 8 Nguyên tố chuẩn.
- **Hướng chuẩn hóa:**
  - Giữ `COSMIC_ORDER` ở cấp **Clan** và `Space & Sci-Fi` ở cấp **Theme**.
  - Chuẩn hóa cách ánh xạ sang 8 Nguyên tố mà không dùng chữ "Tạm gán" mập mờ:
    - Nhóm Công nghệ/Năng lượng Vũ trụ (`phi_hanh_gia`, `phi_hanh_gia_meo`, `chien_than_khong_gian`) → **`Lightning`** (Năng lượng plasma/laser/tốc độ).
    - Nhóm Tinh tú/Ánh sao (`ngan_ha`, `chi_ton_vu_tru`) → **`Light`** (Ánh sáng tinh cầu).
    - Nhóm Hố đen/Tinh vân sâu (`vu_tru_tinh_van`) → **`Dark`** (Trọng lực/Hư không).

### Câu 6: 7 giống cô lập có nên được đưa vào hệ thống lai tạo?
- **Kết luận phản biện:** **KHÔNG NÊN mở lai tạo đại trà ngay từ ngày đầu** như đề xuất `BF-061..067` trong `HEODEX_2.0_DESIGN_PROPOSAL.md`, vì điều đó phá vỡ cấu trúc kinh doanh LiveOps hiện có trong mã nguồn.
- **Bằng chứng Source Code bị bỏ sót trong Proposal:**
  - `heo_lan_su_rong` (`epic`) & `heo_tho_ngoc` (`legendary`): Giải thưởng **Sự Kiện Trăng Rằm** (`shared/events.ts:L85, L96`, `server/src/community.ts:L351-353`).
  - `heo_nu_hoang_tra_sua` (`legendary`): Giải thưởng **Piggy Pass Mùa 1** (`shared/liveops.ts:L384`, `server/src/community.ts:L354-356`).
  - `heo_tien_hoa_anh_dao` & `heo_phi_hanh_gia_meo` (`legendary`): **Gacha Hộp Quà Skin Chibi Mùa 1** (`shared/liveops.ts:L486-499`, `server/src/community.ts:L357-359`).
  - `heo_rong_vang_hoang_hon` (`legendary`) & `heo_may_keo_bong` (`epic`): **Gacha / Pass Mùa 2** (`shared/liveops.ts:L680-704`).
- **Phương án thay thế:**
  - **Phương án A:** Giữ cô lập vĩnh viễn không bao giờ cho lai (lỗi thời dần và gây ức chế cho người chơi vào sau không hoàn thành nổi HeoDex `66/66`).
  - **Phương án B (Khuyến nghị — Cơ chế 2 Lớp Công Bằng):**
    1. **Owned-Parent Breeding (Mở ngay ở GĐ 2):** Chỉ cần người chơi đã sở hữu 1 trong 7 loài này (qua Event/Pass/Gacha), bé heo đó **được làm bố/mẹ** truyền Gen/Passive/Skin cho đời con hoặc sinh bản sao qua hệ lai, khắc phục tình trạng `parentUses = 0` vô nghĩa hiện tại.
    2. **Legacy Vault Catalyst (Mở có kiểm soát theo mùa):** Khi một mùa Event/Pass/Gacha kết thúc ít nhất **1–2 chu kỳ mùa sau**, mở công thức bí mật tạo loài đó nhưng yêu cầu **Xúc tác Legacy (mua bằng Guild Coin / Boss Drop khó hoặc mảnh Gacha Token `shared/gacha` đang có)** — vừa bảo vệ doanh thu mùa hiện hành, vừa giúp người chơi mới cày cuốc lâu dài đạt `66/66`.
  - **Phương án C:** Mở công thức lai tự do `BF-061..067` ngay lập tức cho tất cả mọi người.
- **Khuyến nghị cuối cùng:** **Phương án B** — dung hòa 100% giữa doanh thu LiveOps và khát vọng hoàn thành `66/66` HeoDex của người chơi cày cuốc.

### Câu 7: Có nên giữ toàn bộ 60 công thức hiện tại và bổ sung điều kiện lai tạo?
- **Kết luận phản biện:** **NÊN giữ nguyên toàn bộ `60` công thức hiện tại**, **NHƯNG PHẢN ĐỐI việc bổ sung điều kiện khóa cứng theo thời tiết (`snow`) hoặc giờ thực (`night`, `sunset`)** như Proposal viết cho `BF-006`, `BF-007`, `tho_ngoc`, `rong_vang_hoang_hon`.
- **Vì sao khóa cứng thời tiết/giờ thực là thiết kế tệ?**
  - Nếu người chơi rảnh 15 phút buổi trưa đi làm về muốn lai `heo_tho_ngoc` mà game bắt chờ tới `night`, hoặc `heo_bang_gia` bắt chờ trời `snow`, game tự tạo **rào cản chờ đợi nhân tạo** — đi ngược hoàn toàn với mục tiêu của Chủ dự án ("nhịp độ không gây chán, không chờ đợi quá lâu").
- **Giải pháp thay thế tối ưu cho 60 công thức + 4 cặp cạnh tranh + `BF-039`/`BF-043`:**
  1. **Giữ `60` công thức ở trạng thái MỞ MỌI LÚC** để đảm bảo không phá vỡ dữ liệu người chơi cũ.
  2. **Biến Thời tiết / Thời gian thành "Soft Bonus" (`+15%` tỷ lệ)** chứ không khóa cứng quyền lai.
  3. **Xử lý 4 cặp bố mẹ cạnh tranh bằng `Target Catalyst` (Xúc tác Định hướng) chế từ Zone 3/4:** Bình thường lai `heo_sua + heo_xam` ra `heo_panda` (`65`) hoặc `heo_bang_gia` (`50`); nếu người chơi muốn chắc chắn `100%` ra nhánh mong muốn (không phụ thuộc may rủi), chỉ cần bỏ thêm **Xúc tác Băng/Tre** chế tạo từ nông trại.
  4. **Thêm cơ chế `Breeding Pity` (`Bảo hiểm 3 lần`):** Hiện tại `server/src/simulation.ts` (L331) có `28%` trượt (không Catalyst) hoặc `8%` trượt (có Catalyst `400G`) rơi về bản sao bố/mẹ. Bổ sung bộ đếm ẩn: nếu cùng một cặp có công thức hợp lệ mà trượt **2 lần liên tiếp**, lần thứ **3** mặc định đạt **`100%` trúng công thức** (và loại bỏ tình trạng tốn `400G` Catalyst mà vẫn trượt vô ích).
  5. **Xử lý 2 công thức tụt độ hiếm (`BF-039` `ac_quy + vu_tru_tinh_van → phu_thuy` và `BF-043` `rong_lua + matcha → rong_ngoc`):** Giữ công thức gốc nhưng gắn **nhãn cảnh báo trực quan** trên UI lai, đồng thời bổ sung công thức phụ cùng bậc hợp lý (`ac_quy + bang_gia → phu_thuy` hoặc `rong_lua + hoa_huong_duong → rong_ngoc`? Tốt nhất dùng bậc tương đương `epic + epic`) để người chơi không bị lãng phí cooldown `celestial`.

### Câu 8: Cơ chế di truyền có thể khiến `Common / Rare` vẫn hữu ích như thế nào?
- **Kết luận phản biện:** Đề xuất `Team Cost Cap = 16` trong Mục 7.2 bị **lỗi toán học khi khóa cứng ở mọi chế độ**, nhưng hướng dùng `Di truyền + Bond` là đúng đắn nếu thiết kế thành một chuỗi khép kín thực sự.
- **Lỗi của đề xuất hiện tại:**
  - Nếu toàn bộ game áp chung `Cost Cap = 16` cho 4 slot, người chơi có 4 Tứ Tượng (`6+5+5+5 = 21`) hay 3–4 Celestial (`18–24`) sẽ bị cấm ra trận cùng lúc. Mặt khác, Proposal cũng chưa giải quyết câu hỏi: *"Nếu tôi đã có 10 con `heo_hong` IV thấp thì làm gì với chúng?"*.
- **Mô hình 4 Trụ cột Đề xuất thay thế (Chứng minh Common/Rare không thể thay thế):**
  1. **Tách đôi Chế độ Chiến đấu:**
     - **Chế độ Thường / Boss Raid Tự do:** Không giới hạn Cost — cho phép người chơi mang full 4 Celestial/Tứ Tượng để thỏa mãn cảm giác sở hữu và ngắm kỹ năng mãn nhãn.
     - **Thử thách Tuần / Đấu Trường Chiến Thuật (`Cost Cap = 14–16`):** Áp dụng luật `Cost Cap` bắt buộc dùng `Common/Rare` phối hợp cùng `1–2` chủ lực cấp cao để đạt hiệu suất điểm cao nhất.
  2. **Common/Rare là "Lò Rèn Gen (`Gene Forge`)" nhờ tốc độ sinh sản siêu nhanh:**
     - `Common/Uncommon` có thời gian lớn (`120–165s`) và cooldown lai cực ngắn so với `Celestial` (`45–60` phút). Người chơi dùng đàn `Common/Rare` để **ép IV Grade `S/SS` + cày Passive Trait hiếm + tích `Recessive Element`** chỉ trong vài phút, rồi mới đem "Con Giống Thuần Chủng (`SS` + Passive quý)" đi lai với `Epic/Legendary/Celestial` để đúc ra thần thú đỉnh cao! Nhờ vậy trại `Common/Rare` trở thành **nhà máy di truyền bắt buộc của cả cao thủ late-game**.
  3. **Hợp nhất Heo Trùng để Nâng Sao & Chiết xuất Gen (`Duplicate Ascension`):**
     - Khi người chơi đẻ trùng nhiều `Common/Rare` không cần thiết, thay vì chỉ bán lấy Vàng (gây lạm phát), cho phép **tặng/hợp nhất bản sao cùng loài** để nâng cấp sao (`1★ → 5★`) cho cá thể `heo_hong`/`heo_nong_dan` yêu thích hoặc **chiết xuất `1` Passive Trait** gắn sang con khác.
  4. **Slot Hỗ trợ Hậu cần Nông trại (`Farm Assist`):**
     - Mở 2 slot phụ ngoài đội hình chiến đấu chính (chỉ nhận hiệu ứng từ `Common/Uncommon/Rare`), cung cấp buff kinh tế/tài nguyên Dungeon như `+Tốc độ nấu ăn`, `+Kháng hiệu ứng`, `+Hồi mana đầu trận`.

---

## 3. Kiểm tra Tính Nhất Quán Toàn Hệ thống (66 Giống & 60 Công thức)

### 3.1. Clan bị gán không phù hợp hoặc thiếu nhất quán
| Đối tượng | Gán trong Proposal | Vấn đề phát hiện | Đề xuất chỉnh sửa |
| :--- | :--- | :--- | :--- |
| `heo_ho_ly_tinh` (Mythic) | `FOUR_SYMBOLS` / `DARK_MAGIC` | Hồ Ly Chín Đuôi không nằm trong Tứ Tượng (Thanh Long, Bạch Hổ, Chu Tước, Huyền Vũ). Làm phình `FOUR_SYMBOLS` lên 5 và bỏ đói `DARK_MAGIC` còn 2. | Đổi thành **`DARK_MAGIC`** (Clan chính) / `MYTHOLOGY` (hoặc giữ `FOUR_SYMBOLS` phụ), giúp `DARK_MAGIC` lên `3` loài. |
| `heo_hoang_kim_thanh_long` (Celestial) | `DRAGON_CLAN` / `FOUR_SYMBOLS` | Là **Thanh Long** — linh thú đứng đầu Tứ Tượng phương Đông, nhưng lại xếp `FOUR_SYMBOLS` làm Clan phụ dẫn tới bộ Tứ Tượng trong Clan chính bị khuyết Thanh Long! | Công nhận **Song Clan Bình đẳng (`DRAGON_CLAN` = `FOUR_SYMBOLS`)** trong logic kích hoạt Clan Synergy (tính cả 2 nhóm). |
| `heo_nong_dan` (Rare) | `MEADOW_CRITTER` / `ROYAL_WARRIOR` | Bác Nông Dân mặc áo rơm/nón lá — hoàn toàn không có liên hệ nào với Hoàng gia hay Chiến binh. | Bỏ Clan phụ `ROYAL_WARRIOR`, giữ `MEADOW_CRITTER` (hoặc phụ `NATURE_SEA`). |
| `heo_su_tu_nho` (Legendary) | `MEADOW_CRITTER` / `ROYAL_WARRIOR` | Sư tử cosplay bậc Legendary có `aura=fire` và là bố trực tiếp của `heo_bach_ho` (`BF-057`), đứng ở `MEADOW_CRITTER` cùng heo hồng/heo xám là lệch bậc hình tượng. | Đảo thành **`ROYAL_WARRIOR`** (Clan chính — Bách thú chi vương) / `MEADOW_CRITTER` (phụ). |
| `heo_vang` vs `heo_dau`, `heo_cam` | `vang` → `MEADOW_CRITTER`/`NATURE_SEA`; `dau/cam` → `NATURE_SEA`/`FOOD_SWEETS` | Cùng là giống heo trái cây nguyên bản (`Mơ Vàng`, `Dâu Tây`, `Quýt Ngọt`) nhưng lại chia tách Clan chính khác nhau. | Thống nhất cả 3 về cùng một cặp Clan (`NATURE_SEA` / `FOOD_SWEETS`). |
| `heo_ho_phach` (Epic) | `NATURE_SEA` | Là hổ phách khoáng thạch cổ đại (`Earth`), không hợp mảng Biển hay Thảo mộc tươi. | Gắn rõ Theme `Ancient Civilization` & ghi chú có thể tách nhánh `ANCIENT_RELIC` nếu sau này thêm Dinosaur. |

### 3.2. Element thiếu căn cứ & Mâu thuẫn quy chuẩn
1. **Nhóm Ẩm Thực bị gán nguyên tố gượng ép ("đoán theo màu/nhiệt độ"):** `heo_tra_sua` gán `Water`, `heo_nu_hoang_tra_sua` gán `Water`, `heo_ca_phe_sua` gán `Ice` *(chỉ vì chữ "đá" trong Cà phê sữa đá)*, `heo_hoang_de_banh_quy` gán `Earth` *(chỉ vì bánh quy màu nâu)*. Đây chính là lỗi "nhìn màu/chữ đoán nguyên tố" mà Mục 2 đã tự cấm! **Cả 4 loài này nên thống nhất về `Neutral`** (nhóm `FOOD_SWEETS` đồng bộ với `banh_macaron`, `socola`, `may_keo_bong`), trừ khi Chủ dự án duyệt viết Lore phép thuật riêng tại `DEC-03`.
2. **Mâu thuẫn tên nguyên tố tự phát minh ngoài danh sách 8 hệ:**
   - Bảng Mục 2 dòng `Fire` nhắc `Wind/Lightning` dù trong 8 hệ không hề có `Wind`.
   - Dòng `heo_hoang_kim_thanh_long` ghi `Lightning *(hoặc Wind/Light)*` — cần loại bỏ chữ `Wind`.
   - Dòng `heo_than_tai` ghi `Earth *(hoặc Neutral/Kim)*` — không có hệ `Kim`; nên chuẩn hóa về **`Earth`** (Khoáng thạch vàng) hoặc **`Light`** (Hào quang tài lộc).
   - Dòng `heo_ngoc_bich` (Ngọc Bích Hoàng Gia) đang gán `Water` trong khi Ngọc bích là đá quý (`Earth`), nên đổi sang **`Earth`** (tách biệt với `heo_ngoc_trai` hệ **`Water`**).
3. **Mâu thuẫn Bảng Mục 2 vs Mermaid Mục 9.2:** Đã nêu tại `CRIT-01`, bắt buộc sửa đồng bộ thành Vòng 6+2 công bằng trước khi ký duyệt.

### 3.3. Theme trùng lặp & Rủi ro bộ lọc UI
- **`Winter & Ocean`** đang gộp chung 2 chủ đề hoàn toàn khác nhau: Băng tuyết mùa đông (`bang_gia`, `noel_tuyet`, `ky_si_bang`) và Biển sâu mùa hè (`ky_lan_bien`, `tien_ca_ngoc`, `thien_nga_trang`). Cần **tách thành `Winter & Frost` và `Ocean & Aquatic`**.
- **`Dragon` và `Mythology & Eastern Beast`** luôn đi cặp cùng nhau trên `6/6` con rồng — nên cân nhắc dùng `Dragon` làm sub-tag hoặc bỏ bớt trùng lặp để bộ lọc UI Portrait `390×844` không bị phình lên tới `18` Theme.
- **Đề xuất UI Portrait:** Gộp bộ lọc Theme hiển thị thành **8–10 nhóm Theme chính** dễ chạm ngón tay trên mobile (`390×844`), không trưng toàn bộ `18` chip cùng lúc.

### 3.4. Combat Role không phù hợp với đặc điểm nhân vật & Khuyết DPS khởi đầu
| Loài | Role trong Proposal | Phân tích phản biện | Khuyến nghị sửa |
| :--- | :--- | :--- | :--- |
| **`common` + `uncommon` (`8` loài)** | `Support (5)`, `Tank (1)`, `Healer (1)`, `Hybrid (1)`, **`Damage Dealer (0)`** | Không có bất kỳ một `Damage Dealer` thuần nào ở `8` loài đầu tiên (`common + uncommon`)! Tân thủ chỉ có `Hybrid` `heo_hong` đánh thường rất chậm. | Chuyển **`heo_shiba`** (hoặc bổ sung kỹ năng tấn công cho **`heo_cam` / `heo_xam`**, hay tách 1 trong 2 bé `hong/vang` có kỹ năng công) thành DPS dễ tiếp cận ngay giai đoạn đầu. |
| `heo_chim_canh_cut` (Epic) | `Damage Dealer` / `Control` | Trong `seed.ts`, Chim Cánh Cụt được mô tả tròn mũm dễ thương trượt băng mùa đông, ít mang hình tượng sát thủ DPS. | Hợp lý nhất là **`Control` / `Support`** (tạo khiên băng, làm chậm, tăng tốc đội hình). |
| `heo_hoang_de_banh_quy` (Legendary) | `Hybrid` *(Tank/Support)* | Thủ lĩnh Tiệm Bánh (tiền thân Buff/Vương miện vàng) — vai trò thuần **`Support`** (tăng max HP/Mana cho hội Ẩm Thực) hoặc **`Tank`** sẽ rõ ràng hơn gắn mác `Hybrid` làm loãng nhóm `Hybrid`. | Chuyển thành **`Support`** (hoặc `Tank`), giữ nhóm `Hybrid` cho các loài đổi hình thái/song hệ thực sự (`Thanh Long`, `Thái Cực`, `Chiến Thần`, `Kỳ Lân`). |
| `heo_nu_than_anh_sang` (Celestial) | `Support` / `Healer` | Bậc `celestial` đỉnh cao của `RADIANT_HEAVEN` nhưng lại trùng y hệt Role `Healer/Support` với `heo_thien_su` (`celestial`, ngay dòng #50!). | Phân vai dứt khoát: `thien_su` chuyên **`Healer`** (Hồi sinh/Thanh tẩy), còn `nu_than_anh_sang` chuyên **`Support` / Khiên Thánh + Buff toàn đội** (hoặc ngược lại). |

### 3.5. Genetic Traits thiếu tính thực tế khi vận hành
- **Bùng nổ tổ hợp Passive Trait khó cân bằng & khó hiểu:** Nếu cho phép truyền tự do `1–2` Passive + `1` Recessive Element + `Hidden Bloodline Tag` + `IV` + `Personality`, mỗi bé heo sẽ mang **6 lớp thông số chữ**, dễ làm rối mắt người chơi (đi ngược quy chuẩn giảm chữ, tăng trực quan của Chủ dự án). Cần **icon hóa hoàn toàn Trait** (tối đa `1` Gen Lặn + `1` Passive Kế Thừa hiển thị bằng huy hiệu gọn).
- **Xung đột chỗ chứa chuồng (`20–40` slot):** Khi lai nhiều đời F1–F3 tìm IV `SS` và giữ các `Common/Rare` làm Phôi Sạch, `20–40` chỗ trong chuồng 3D sẽ đầy trong 1 ngày. Bắt buộc thiết kế kèm **Kho Lưu Trữ Heo (`Pig Sanctuary Storage` — tối đa 150–200 chỗ không render 3D)** ngay trong GĐ 2, nếu không tính năng Di truyền không thể chạy thực tế.

### 3.6. Evolution thiếu mạch logic & nhầm lẫn khái niệm
1. **Đứt mạch hình tượng `heo_tuong_quan → heo_hiep_si → heo_chien_than_khong_gian` (`BF-037`, `BF-054`):** Đây là **cây công thức lai (`Breeding`)**, không nên gọi là "tiến hóa trực tiếp" vì Tướng Quân (cổ trang Á Đông) và Hiệp Sĩ Hoàng Kim (châu Âu) khác hoàn toàn phong cách, rồi nhảy vọt sang Chiến Thần Không Gian. Cần phân biệt rạch ròi: **Lai tạo (`Breeding`) = tạo ra giống loài khác biệt**; **Tiến hóa (`Evolution/Awakening`) = nâng cấp chính loài đó**.
2. **Nhầm lẫn Evolution với tạo loài mới ở Boss Catalyst (Mục 8.3):** Ví dụ Proposal ghi `heo_ho_phach + Hóa Thạch → mở nhánh Dinosaur` hay `heo_shiba + Ấn Nhẫn Giả → Ninja`. Cần làm rõ với Chủ dự án: **Đây là Công thức Lai tạo ra loài mới (chưa có trong 66 loài và cần tạo GLB mới ở tương lai xa)**, KHÔNG phải tiến hóa nội tại của `heo_ho_phach` hay `heo_shiba` (vì Rule cấm tự đổi hình dáng 66 loài gốc).
3. **`heo_tra_sua → heo_nu_hoang_tra_sua`:** Dù hợp lý nhất về mặt chủ đề trong 66 loài, nhưng do `heo_nu_hoang_tra_sua` đang là phần thưởng **Piggy Pass Mùa 1 (`shared/liveops.ts:L384`)**, việc cho tiến hóa tự do từ `heo_tra_sua` (`BF-021`) sẽ đụng trực tiếp vào giá trị Pass nếu không đặt điều kiện Legacy Vault (`DEC-05`).

### 3.7. Nguy cơ mất cân bằng Kinh tế (`AUD-03`) & Hiệu năng 3D
- **Lạm phát Vàng (`AUD-03`):** Tổng sink cố định chỉ `54.100G`. Thiết kế Breeding 2.0 & Genetics là **cơ hội vàng để tạo Gold Sink tuần hoàn bền vững** (chi phí Khóa Gen khi lai `500–2.000G`, Target Catalyst `800–1.500G`, Phí Thức Tỉnh IV/Bond, Phí Hợp Nhất Sao). Ngược lại, **tuyệt đối không để Clan `FORTUNE_FESTIVAL` cộng thêm `% Gold Drop` trong Dungeon** nếu chưa cân đối Gold Sink; hãy chuyển thành **`+Tỷ lệ rớt Nguyên liệu Hiếm / Guild Coin / Vật phẩm chế Catalyst`**.
- **Rủi ro 3D VRAM/JS Heap:** Theo `FULL_TEXT_REVIEW_REPORT.md`, `BENCH-40` hiện tại đã tiêu tốn `434.73 MB` JS Heap và `~2.25M` triangles (`batchedSlots = 0`). Đề xuất `Shiny / Variant Aura` hay `Awakening` trong Mục 6 & 8 cần ràng buộc **chỉ dùng shader rim-tint / 1 badge nhẹ hoặc đổi UI portrait khung thẻ** trong chuồng 3D, không nhân bản mesh nặng hay sinh thêm hàng trăm particle cho mỗi bé heo.

---

## 4. Phân tích Trải nghiệm Người chơi (3 Nhóm & 2 Câu hỏi Trọng tâm)

### 4.1. Đánh giá theo 3 Nhóm Người chơi
| Nhóm Người chơi | Điểm thiết kế làm tốt | Rào cản / Ma sát hiện tại nếu giữ Proposal | Điều chỉnh đề xuất |
| :--- | :--- | :--- | :--- |
| **1. Người chơi mới** *(5–15 phút đầu)* | `heo_hong` là Phôi Sạch dễ hiểu; mô hình chuồng 3D + nuôi dưỡng gắn kết ngay vào `Bond`. | Quá nhiều khái niệm dội vào mặt cùng lúc (`11 Clan`, `9 Elem`, `18 Theme`, `6 Role`, `3 tầng Gen`, `Cost 16`); `0/8` DPS ở bậc `common/uncommon`. | **Mở khóa lũy tiến (`Progressive Disclosure`):** Ngày 1 chỉ hiện `Clan` + `Element` + `IV` bằng icon; sau Lv.5/8 mới mở `Recessive Gene` & `Team Cost`; gán kỹ năng công ổn cho `heo_shiba` / `common`. |
| **2. Người chơi sưu tập lâu dài** | `66/66` loài có bản sắc, Lore, Family Tree, `Shiny 2%` tạo mục tiêu săn lùng biến thể. | Chuồng chỉ chứa được `20–40` heo → kẹt cứng khi giữ phôi; `7` loài LiveOps cô lập vĩnh viễn khiến bộ sưu tập mãi khuyết `59/66`; `Cost Cap 16` không cho dùng team 4 Celestial cùng lúc. | Bổ sung **Kho Lưu Trữ Heo (`150–200` slot)**; mở **Legacy Vault Catalyst** cho 7 loài mùa cũ; có **Chế độ Tự do không giới hạn Cost** để ngắm full team 4 thần thú. |
| **3. Người chơi thích khám phá, lai tạo & chiến đấu** | Di truyền `Recessive Element` + `Hidden Bloodline` tạo chiều sâu chiến thuật cực cao; `BF-001..060` giữ nguyên tính kế thừa. | Khóa thời tiết/giờ (`snow/night/sunset`) gây khó chịu; `8%–28%` trượt ở `simulation.ts` không có Pity gây nản; `4` cặp bố mẹ trùng nhau tạo cảm giác "đánh bạc" không kiểm soát được đầu ra. | Áp dụng **Breeding Pity 3 lần**, **Target Catalyst** chế từ nông trại Zone 3–4 để tự chọn đích danh 1 trong 2 nhánh cạnh tranh, và biến Thời tiết thành **Soft Bonus**. |

### 4.2. Trả lời 2 Câu hỏi UX Cốt lõi

#### Câu hỏi A: *Làm thế nào để người chơi cảm thấy mỗi cá thể heo đều có giá trị, kể cả khi sở hữu nhiều giống trùng nhau?*
1. **Định danh Cá thể Riêng Biệt (Khác nhau ở Tính cách & Tiềm năng):** Hai con `heo_hong` không giống nhau: Con A là *IV `SS` – Dũng Cảm (+ATK) – Gen Lặn Lửa*, con B là *IV `A` – Dịu Dàng (+Heal) – Shiny*.
2. **Hợp nhất Nâng Sao & Chiết xuất Gen (`Duplicate Ascension`):** Các bản sao trùng thừa khi lai hỏng hoặc mở Gacha KHÔNG trở thành rác phải bấm bán tháo — người chơi dùng chúng làm nguyên liệu **tăng Sao (`1★ → 5★`) cho cá thể chủ lực cùng loài** hoặc **chiết xuất `1` Passive Trait** chuyển sang giống khác (vừa tiêu bớt số lượng heo thừa trong chuồng, vừa giảm lạm phát bán lấy Vàng).
3. **Gắn Ký Ức Chuồng Nuôi (`Bond Lv.1–10`):** Một chú heo được người chơi tự tay cho ăn, tắm, nựng từ bé mang chỉ số `Bond` tăng tới `+20%` hiệu năng thực chiến & lời thoại tương tác riêng — khiến con heo mình gắn bó luôn mạnh hơn con vừa mua/bắt mới cùng loài.
4. **Cơ chế Cửa hàng Lai Ké & Hộ Tống (`Farm Assist`):** Cá thể trùng bậc `Common/Rare` mang Passive đẹp có thể đặt vào slot **Hỗ trợ Nông trại / Lai Ké (`Stud Service`)** giúp bạn bè mượn phối giống nhận thưởng mà không tốn chỗ đội hình chiến đấu.

#### Câu hỏi B: *Làm thế nào để người chơi có thể khám phá giống mới mà không phải chờ đợi quá lâu hoặc phụ thuộc vào may rủi?*
1. **Xóa Rào cản Thời gian Cứng & Rút Cooldown Chủ động:** Không dùng điều kiện chờ trời tuyết (`snow`) hay ban đêm (`night`) để khóa công thức; giữ mức `120s` ấp Rare và nhịp ngắn cho tân thủ (`DEC-11`), đồng thời cho phép người chơi **giảm thời gian ấp/cooldown lai ngay lập tức bằng hành động trong chuồng** (thu hoạch nông sản Zone 3 chế Thuốc Tăng Tốc, chơi mini-game hoặc chăm sóc heo trong chuồng) thay vì chỉ nhìn đồng hồ đếm ngược.
2. **Chống May Rủi bằng `Breeding Pity` + `Target Catalyst`:**
   - **Breeding Pity (Bảo hiểm công thức):** Nếu một cặp bố mẹ hợp lệ trượt rơi về bản sao bố/mẹ (`28%` hoặc `8%` trong `simulation.ts:L331`), hệ thống tích 1 điểm May Mắn; **đến lần thứ 3 chắc chắn `100%` ra đúng giống mới**.
   - **Target Catalyst (Xúc tác Chọn Đích):** Với 4 cặp cạnh tranh (`sua+xam`, `nong_dan+socola`, `hoang_tu+shiba`, `matcha+vang`), dùng vật phẩm chế tạo từ Zone 3 Crop / Zone 4 Aqua sẽ **khóa cứng `100%` hướng kết quả mong muốn** — biến may rủi thành lựa chọn chiến thuật.
3. **Mở Khóa Manh Mối Từng Bước (`Clue Discovery Loop`):** Trong HeoDex 2.0, các ô `???` không mù mờ hoàn toàn — người chơi có thể hoàn thành các hành động ngắn (đánh thắng Boss Zone tương ứng, hoặc thử lai cùng Clan) để mở dần từng gợi ý: *Lộ Clan bố mẹ → Lộ 1 bên bố/mẹ → Lộ công thức đầy đủ*.

---

## 5. Ma trận Phương án Thay thế & Bảng Khuyến nghị Cuối cùng (`DEC-01` → `DEC-12`)

Bảng dưới đây đối chiếu những điểm **cần cập nhật từ `HDEX-001` sang `HDEX-002`** (không tự phê duyệt; toàn bộ giữ trạng thái chờ Chủ dự án lựa chọn trong `HEODEX_2.0_DECISION_LOG.md`):

| Quyết định | Điểm bất cập phát hiện ở `HDEX-001` | Phương án Thay thế mới từ `HDEX-002` | Khuyến nghị Cuối cùng cho Chủ dự án |
| :--- | :--- | :--- | :--- |
| **DEC-01 (Clan)** | `ho_ly_tinh` xếp nhầm `FOUR_SYMBOLS`; `DARK_MAGIC` còn `2` loài; `nong_dan` mang `ROYAL_WARRIOR`; `su_tu_nho` ở `MEADOW_CRITTER`; `vang` tách khỏi `dau/cam`. | Sửa phân bổ Clan (`ho_ly_tinh → DARK_MAGIC`; `hoang_kim_thanh_long` Song Tộc; `su_tu_nho → ROYAL_WARRIOR`; gom `vang/dau/cam`; Synergy mốc `2` cho Clan nhỏ) HOẶC gom về 10 Clan. | **Chỉnh sửa Phương án B:** Giữ 11 Clan nhưng **sửa 5 vị trí sai lệch** + đặt mốc Synergy `2/4` cho `DARK_MAGIC`/`ICE_SNOW` *(hoặc 10 Clan nếu muốn UI Portrait tối giản)*. |
| **DEC-02 (Theme)** | `Winter & Ocean` bị gộp; `18` Theme làm tràn chip lọc trên mobile Portrait `390×844`. | Tách `Winter & Frost` vs `Ocean & Aquatic`; gộp hiển thị UI thành 8–10 nhóm chính; 5 Theme mới chỉ là quy hoạch lộ trình. | **Cập nhật Phương án A:** Tách đôi `Winter` & `Ocean`, tinh gọn chip lọc UI mobile, khóa 5 Theme mới cho tương lai. |
| **DEC-03 (`Neutral` & 16 `Low`)** | `tra_sua`, `nu_hoang_tra_sua`, `ca_phe_sua`, `hoang_de_banh_quy` gán hệ gượng theo chữ/màu; `Neutral` thành Tank bất tử hoặc DPS yếu. | Đưa nhóm Ẩm thực về `Neutral`; định nghĩa `Neutral` nhận `1.0x` (Tank đúng hệ vẫn cứng hơn ở `0.75x`) và nhận hệ động từ Recessive/Thức ăn Buff. | **Cập nhật Phương án B:** Đưa nhóm Ẩm thực chưa rõ về `Neutral` + cơ chế nhận hệ phụ từ Gen lặn & Thức ăn Zone 3. |
| **DEC-04 (`Cosmic` & 8 Element)** | Bảng Mục 2 và Mermaid Mục 9.2 mâu thuẫn; `Water/Ice` yếu toán học; nhắc nhầm `Wind`, `Kim`. | Giữ `COSMIC_ORDER` là Clan/Theme (`Tech=Lightning`, `Star=Light`, `Void=Dark`); sửa bảng khắc hệ thành **Vòng Đối Xứng 6 + 2** (`Fire→Ice→Nature→Earth→Lightning→Water→Fire` + `Light↔Dark`). | **Cập nhật Phương án B:** Sửa bảng khắc hệ thành **6 + 2 đối xứng tuyệt đối** và gỡ bỏ chữ `Wind`/`Kim` thừa. |
| **DEC-05 (7 loài cô lập)** | Bỏ sót việc cả 7 loài đều là hàng độc quyền LiveOps (`shared/events.ts`, `shared/liveops.ts`, `community.ts:L350-359`). | Dùng cơ chế 2 lớp: (1) **Owned-Parent Breeding** ngay khi sở hữu; (2) **Legacy Vault Catalyst** chỉ mở lai sau khi kết thúc mùa `≥1–2` chu kỳ. | **Điều chỉnh Phương án B:** Bảo vệ doanh thu Pass/Gacha mùa hiện tại bằng **Owned-Parent + Legacy Vault trễ mùa**. |
| **DEC-06 (60 công thức & 4 cặp trùng)** | Khóa cứng thời tiết `snow` / giờ `night`, `sunset`; thiếu Pity cho `8%/28%` trượt ở `simulation.ts`. | Thời tiết/giờ chỉ là **Soft Bonus (`+15%`)**; thêm **Target Catalyst** để chọn đích danh nhánh và **Breeding Pity 3 lần (`100%`)**. | **Điều chỉnh Phương án B:** Bỏ khóa cứng thời gian thực; áp dụng **Target Catalyst + Breeding Pity 3 lần**. |
| **DEC-07 (Combat Role & Cost 16)** | `Cost Cap = 16` cấm đội hình 4 Tứ Tượng/Celestial; `0/8` DPS ở `common/uncommon`; vài Role gán lệch (`hoang_de_banh_quy`, `chim_canh_cut`, `nu_than_anh_sang`). | Tách **Chế độ Tự Do (No Cost Cap)** vs **Đấu Trường Chiến Thuật (Cost Cap 14–16)**; dùng `Common/Rare` làm **Lò Rèn Gen + Duplicate Ascension + Farm Assist**; sửa Role lệch & thêm DPS đầu game. | **Cập nhật Phương án A:** Tách 2 chế độ Cost, chuẩn hóa vai trò, bổ sung **Duplicate Ascension** & **Gene Forge** tạo Gold Sink (`AUD-03`). |
| **DEC-08 (`BF-039`, `BF-043`)** | Giữ nguyên định hướng. | Giữ nguyên và thêm công thức phụ cùng bậc + cảnh báo rõ trên UI. | **Giữ khuyến nghị Phương án B.** |
| **DEC-09 (Tứ Tượng & Evolution)** | Đứt mạch `tuong_quan → hiep_si → chien_than`; nhầm Boss Catalyst (`Dinosaur/Ninja`) là tiến hóa cùng loài. | Phân tách **Breeding (tạo loài mới)** vs **Awakening (cùng loài, shader tint nhẹ tránh tốn VRAM)**; công nhận `Thanh Long` Song Tộc Tứ Tượng. | **Cập nhật Phương án A:** Rạch ròi Breeding vs Awakening, kiểm soát VRAM `BENCH-40`. |
| **DEC-10 (Tên trùng & 7 Procedural)** | Thiếu giải pháp chứa heo khi cày nhiều biến thể Gen (`20–40` chỗ chuồng). | Giữ `7` procedural trong chuồng; bổ sung **Kho Lưu Trữ Heo (`150–200` slot)** ở GĐ 2; tách Lore cho `ngoc_bich` (`Earth`) vs `ngoc_trai` (`Water`). | **Cập nhật Phương án B:** Thêm yêu cầu **Kho Lưu Trữ Heo** làm điều kiện tiên quyết trước Genetics. |
| **DEC-11 (`hatchSeconds`/`growthSeconds`)** | Cần rút ngắn cả chờ đợi ở `47` loài batch sau (`15–60p`) nếu mở Breeding 2.0. | Giữ mốc nhanh `120s` + cho dùng **vật phẩm/tương tác chuồng giảm nhanh Cooldown**; sửa JSON `breeding_matrix.json` cho khớp runtime. | **Cập nhật Phương án B:** Giữ runtime nhanh + thêm cơ chế giảm cooldown chủ động. |
| **DEC-12 (Lộ trình & Kinh tế)** | Thiếu cổng cân bằng kinh tế (`AUD-03`) & hạ tầng Kho Lưu Trữ trước GĐ 2. | Chèn **Bước Mô Phỏng Gold Sink + Kho Lưu Trữ + Tách chế độ Combat** vào giữa GĐ 1 và GĐ 2; không để `FORTUNE_FESTIVAL` cộng thêm Vàng thô. | **Cập nhật Phương án A:** Chốt `READ-ONLY`, sửa xong bản thiết kế & bổ sung cổng kinh tế rồi mới xét GĐ 1. |

---

> **TRẠNG THÁI:** **HOÀN TẤT PHẢN BIỆN ĐỘC LẬP (`HDEX-002` — `READ-ONLY`).**  
> **DỪNG TẠI ĐÂY** để Chủ dự án xem xét và ra quyết định cuối cùng cho các mục `DEC-01` → `DEC-12` trong [`HEODEX_2.0_DECISION_LOG.md`](HEODEX_2.0_DECISION_LOG.md).
