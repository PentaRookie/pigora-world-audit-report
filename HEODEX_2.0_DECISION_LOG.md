# PIGORA WORLD — HDEX-001: HEODEX 2.0 DECISION LOG

**Dự án:** PIGORA WORLD  
**Nhiệm vụ:** `HDEX-001` – Thiết kế hệ thống phân loại và bản sắc cho 66 giống heo  
**Chế độ:** `READ-ONLY RESEARCH & DESIGN` (Không tự quyết định thay Chủ dự án, không sửa code/DB)  
**Tài liệu liên quan:** [`HEODEX_2.0_DESIGN_PROPOSAL.md`](HEODEX_2.0_DESIGN_PROPOSAL.md)  
**Trạng thái:** Chờ Chủ dự án phê duyệt (`PENDING OWNER APPROVAL`)

---

## Hướng dẫn sử dụng Decision Log

Mỗi mục `DEC-XX` dưới đây tóm tắt một vấn đề thực tế phát hiện khi đối chiếu trực tiếp Source Code (`server/src/seed.ts`, `breeding/genetics/breeding_matrix.json`, `shared/hatchery.ts`, `shared/retention.ts`, `client/src/components/HeoDexModal.tsx`, tài sản SVG/GLB) kèm các phương án giải quyết, ưu/nhược điểm, khuyến nghị kỹ thuật và ô tích phê duyệt dành riêng cho Chủ dự án.

---

## Bảng Tổng Hợp 12 Quyết Định Chờ Phê Duyệt

| Mã | Chủ đề | Mức độ ưu tiên | Khuyến nghị kỹ thuật | Trạng thái |
|---|---|---|---|---|
| **DEC-01** | Cấu trúc 11 Clan (`DARK_MAGIC` chỉ có `2` loài; gộp/tách `NATURE_SEA`) | Cao | Phương án B | `PENDING` |
| **DEC-02** | Phê duyệt bộ Theme đa nhãn & 5 Theme chiến lược tương lai | Trung bình | Phương án A | `PENDING` |
| **DEC-03** | Xử lý 10 loài `Element = Neutral` & 16 loài `Confidence = Low` | Cao | Phương án B | `PENDING` |
| **DEC-04** | Định vị nhóm `COSMIC_ORDER` (`6` loài) trong hệ 8 Nguyên tố | Trung bình | Phương án B | `PENDING` |
| **DEC-05** | Cầu nối cho 7 loài cô lập 100% (`0` công thức tạo / `0` làm bố mẹ) | Cao | Phương án B | `PENDING` |
| **DEC-06** | Xử lý 4 cặp bố mẹ cạnh tranh & 7 đầu ra đa công thức | Cao | Phương án B | `PENDING` |
| **DEC-07** | Cơ chế Cân bằng Chiến đấu & Chống Pay-to-Win (`Team Cost Cap 16`) | Cao | Phương án A | `PENDING` |
| **DEC-08** | Xử lý 2 công thức hạ bậc độ hiếm (`BF-039`, `BF-043`) | Trung bình | Phương án B | `PENDING` |
| **DEC-09** | Hoàn thiện nhánh Tứ Tượng (`heo_chu_tuoc`, Thanh Long) & Evolution/Form Shift | Cao | Phương án A | `PENDING` |
| **DEC-10** | Làm rõ tên gọi chồng lấn & Chiến lược cho 7 Common procedural-only | Trung bình | Phương án B | `PENDING` |
| **DEC-11** | Đồng bộ sai lệch `hatchSeconds` (`300s` vs `120s`) & `growthSeconds` (11 loài đầu) | Trung bình | Phương án B | `PENDING` |
| **DEC-12** | Lộ trình triển khai 5 Giai đoạn & Liên kết Dungeon/Boss trên `Zone 3–6` | Thấp–Trung bình | Phương án A | `PENDING` |

---

## Chi Tiết Các Quyết Định (`DEC-01` → `DEC-12`)

### DEC-01 — Cấu trúc 11 Gia tộc (`Clan`): `DARK_MAGIC` mỏng (`2` loài) & Gộp `NATURE_SEA` (`10` loài)

* **Bối cảnh thực tế trong dữ liệu:** Hệ thống đề xuất 11 Clan phủ đủ `66/66` loài. Trong đó `NATURE_SEA` giữ `10` loài (cả rừng/hoa quả lẫn thủy sinh như `heo_thien_nga_trang`, `heo_ky_lan_bien`, `heo_tien_ca_ngoc`), còn `DARK_MAGIC` mới chỉ có **2 loài** (`heo_ac_quy`, `heo_phu_thuy`).
* **Phương án:**
  * **Phương án A:** Giữ nguyên 11 Clan hiện tại; giữ gộp `NATURE_SEA` và chấp nhận `DARK_MAGIC` là gia tộc cực hiếm.
  * **Phương án B (Khuyến nghị):** Giữ 11 Clan cho 66 giống hiện hữu (giúp `NATURE_SEA` dễ kích hoạt Clan Synergy); khi mở rộng giống mới trong tương lai, ưu tiên bổ sung 3–4 loài thuộc `DARK_MAGIC` để cân bằng đối trọng với `RADIANT_HEAVEN` (`7` loài).
  * **Phương án C:** Tách ngay `NATURE_SEA` thành `NATURE_FOREST` (`7` loài) + `OCEAN_SEA` (`3` loài), nâng lên 12 Clan.
* **Ưu / Nhược điểm:**
  * *A:* Ít thay đổi, nhưng `DARK_MAGIC` quá ít loài để lập team 3–4 con.
  * *B:* Bảo toàn hoàn toàn 66 loài hiện tại, UI lọc gọn, tạo dư địa rõ ràng cho mùa cập nhật kế tiếp.
  * *C:* Tách biển và rừng rành mạch hơn nhưng tạo thêm 1 Clan quy mô rất nhỏ (`3` loài).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-02 — Phê duyệt Bộ Theme Đa Nhãn & 5 Theme Chiến Lược Tương Lai

* **Bối cảnh thực tế trong dữ liệu:** 66 giống hiện hữu phủ 8 Theme đang có (`Farm & Rural`, `Sweet & Culinary`, `Cosplay & Cute Pet`, `Royal & Noble`, `Knight & Warrior`, `Winter & Ocean`, `Heavenly & Angel`, `Magic & Occult`, `Space & Sci-Fi`, `Festival & Seasonal`, `Dragon`, `Mythology & Eastern Beast`, `Nature & Ancient`). Hiện game **chưa có** 5 Theme rất giàu tiềm năng thương mại: `Pirate`, `Ninja`, `Robot/Mecha`, `Dinosaur`, `Ancient Civilization`.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Khóa cơ chế đa nhãn `Theme` trên UI HeoDex 2.0 cho 66 giống hiện hữu; quy hoạch sẵn **5 Theme chiến lược tương lai** để gắn với Dungeon/Boss mở rộng (không ép gắn lên 66 giống cũ nếu không hợp).
  * **Phương án B:** Chỉ giữ đúng các Theme đang xuất hiện trong 66 giống hiện hữu, chưa mở slot cho 5 Theme mới.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-03 — Xử lý 10 loài `Element = Neutral` và 16 loài `Confidence = Low`

* **Bối cảnh thực tế trong dữ liệu:** Có **10 loài** trong Bảng Mục 4 giữ `Element = Neutral` vì bản chất thuần nông trại, thú cưng hoặc bánh kẹo (`heo_hong`, `heo_vang`, `heo_xam`, `heo_sua`, `heo_socola`, `heo_tieu_thu`, `heo_shiba`, `heo_banh_macaron`, `heo_may_keo_bong`, `heo_meo_may_man`). Ngoài ra có tổng cộng **16 loài `Confidence = Low`** do `seed.ts` thiếu lore nguyên tố rõ ràng.
* **Phương án:**
  * **Phương án A:** Gán cứng một trong 8 nguyên tố cho cả 10 loài theo màu sắc ngoại hình (ví dụ `heo_hong` → `Light`, `heo_vang` → `Lightning`).
  * **Phương án B (Khuyến nghị):** Giữ **trạng thái `Neutral` (Trung tính — nhận & gây sát thương chuẩn `1.0x`, không bị khắc chế)** cho các loài đời thường/ẩm thực, đồng thời cho phép **thức tỉnh nguyên tố phụ theo Bố/Mẹ hoặc Bond Lv.5+**.
  * **Phương án C:** Biên soạn Lore chính thức mới cho 16 loài `Low` để gán nguyên tố cố định trước khi lên UI HeoDex 2.0.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-04 — Định vị Nhóm `COSMIC_ORDER` (`6` loài) trong Hệ 8 Nguyên Tố

* **Bối cảnh thực tế trong dữ liệu:** `heo_phi_hanh_gia`, `heo_phi_hanh_gia_meo`, `heo_vu_tru_tinh_van`, `heo_ngan_ha`, `heo_chi_ton_vu_tru`, `heo_chien_than_khong_gian` mang chủ đề Không gian/Tinh vân. Hệ 8 nguyên tố gốc (`Fire, Water, Nature, Earth, Ice, Lightning, Light, Dark`) không có hệ `Space/Cosmic` riêng, nên trong bảng tạm ánh xạ `phi_hanh_gia`/`phi_hanh_gia_meo`/`chien_than_khong_gian` sang `Lightning`, `vu_tru_tinh_van` sang `Dark`, `ngan_ha`/`chi_ton_vu_tru` sang `Light`.
* **Phương án:**
  * **Phương án A:** Giữ nguyên ánh xạ tạm thời sang `Lightning / Dark / Light` trong vòng 8 nguyên tố chuẩn.
  * **Phương án B (Khuyến nghị):** Giữ trong **hệ 8 Nguyên tố chuẩn** (tránh phình bảng tương khắc), trong đó nhóm du hành vũ trụ (`phi_hanh_gia`, `chien_than`) dùng `Lightning` (năng lượng/laser), thực thể tinh vân (`vu_tru_tinh_van`) dùng `Dark` (hố đen/trọng lực), còn thực thể sao (`ngan_ha`, `chi_ton_vu_tru`) dùng `Light` (ánh sao), kèm Tag phụ `Cosmic Affinity`.
  * **Phương án C:** Mở rộng bảng nguyên tố từ 8 lên 9 (thêm nguyên tố `Cosmic`).
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-05 — Cầu nối cho 7 Loài Cô Lập 100% (`0` Công thức tạo & `0` Làm bố mẹ)

* **Bối cảnh thực tế trong `breeding_matrix.json` & `seed.ts`:** Có đúng **7 loài** không nằm ở đầu vào cũng không nằm ở đầu ra của bất kỳ công thức `BF-001..BF-060` nào:
  * `epic`: `heo_lan_su_rong`, `heo_may_keo_bong`
  * `legendary`: `heo_nu_hoang_tra_sua`, `heo_tien_hoa_anh_dao`, `heo_phi_hanh_gia_meo`, `heo_tho_ngoc`, `heo_rong_vang_hoang_hon`
* **Phương án:**
  * **Phương án A:** Giữ 7 loài này độc quyền Shop / Sự kiện / Gacha (không có công thức lai).
  * **Phương án B (Khuyến nghị):** Bổ sung **7 công thức Secret Hybrid (`BF-061`–`BF-067` đề xuất)** cho Breeding 2.0 (ví dụ: `tra_sua + tieu_thu → nu_hoang_tra_sua`; `phi_hanh_gia + shiba → phi_hanh_gia_meo`; `trung_thu + tien_hoa_anh_dao / hoac trung_thu + cau_vong → tho_ngoc`; `rong_lua + thai_duong → rong_vang_hoang_hon`) kèm điều kiện xúc tác/Bond để người chơi vẫn có lộ trình hoàn thành 100% HeoDex (`66/66`).
  * **Phương án C:** Chỉ mở công thức cho 2 loài `epic`, giữ 5 loài `legendary` làm phần thưởng sự kiện.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-06 — Xử lý 4 Cặp Bố Mẹ Cạnh Tranh & 7 Đầu Ra Đa Công Thức

* **Bối cảnh thực tế trong dữ liệu:**
  * **4 cặp bố mẹ trùng hệt nhau:**
    1. `heo_sua + heo_xam` → `BF-001` (`heo_panda`, weight `65`) vs `BF-006` (`heo_bang_gia`, weight `50`)
    2. `heo_nong_dan + heo_socola` → `BF-015` (`heo_trung_thu`, weight `60`) vs `BF-025` (`heo_ca_phe_sua`, weight `60`)
    3. `heo_hoang_tu + heo_shiba` → `BF-023` (`heo_meo_may_man`, weight `55`) vs `BF-030` (`heo_su_tu_nho`, weight `60`)
    4. `heo_matcha + heo_vang` → `BF-024` (`heo_banh_macaron`, weight `60`) vs `BF-033` (`heo_hoa_huong_duong`, weight `60`)
  * **7 đầu ra có 2 công thức:** `heo_tieu_thu` (`BF-005/008`), `heo_bang_gia` (`BF-006/007`), `heo_thien_than` (`BF-009/010`), `heo_trung_thu` (`BF-014/015`), `heo_cau_vong` (`BF-018/019`), `heo_ca_phe_sua` (`BF-025/026`), `heo_hoang_de_banh_quy` (`BF-027/028`).
* **Phương án:**
  * **Phương án A:** Giữ nguyên hiện tại (lấy ngẫu nhiên theo weight), chỉ hiển thị rõ phần trăm trên UI HeoDex 2.0.
  * **Phương án B (Khuyến nghị):** Giữ toàn bộ 60 công thức cũ nhưng thêm **phân hóa trong Breeding 2.0**: (a) Hiển thị rõ xác suất/tách nhánh 4 cặp trùng bằng điều kiện Thời tiết/Vật phẩm xúc tác; (b) Công thức đa đường khó hơn hoặc tốn Catalyst (`BF-019`, `BF-028`) đảm bảo sàn **IV cao hơn (`A/S`) & giữ Passive quý** từ bố/mẹ.
  * **Phương án C:** Chỉnh lại 1 trong 2 cặp bố mẹ trùng để mỗi cặp chỉ tạo tối đa 1 loài.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-07 — Cơ chế Cân bằng Chiến đấu & Chống Pay-to-Win (`Team Cost Cap 16`)

* **Bối cảnh thực tế trong thiết kế:** Nếu chỉ dùng chỉ số theo độ hiếm (`Common` → `Celestial`), toàn bộ nhóm `Common/Uncommon/Rare` sẽ trở nên vô giá trị trong Combat & Dungeon.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Áp dụng đồng thời 4 trụ cột: (1) Đội hình 4 heo bị giới hạn **Team Cost Cap = 16** (`Common/Uncommon=1–2`, `Rare=2–3`, `Epic=3–4`, `Legendary=5`, `Mythic=5–6`, `Celestial=6`); (2) Nén chênh lệch chỉ số nền `1.35x–1.55x`; (3) **Bond Lv.1–10** tích lũy từ chăm sóc chuồng cộng tới `+20%` chỉ số; (4) Bộ skill tiện ích riêng cho `Common/Rare` (`heo_matcha` giải độc, `heo_nong_dan` chống choáng).
  * **Phương án B:** Không giới hạn Cost, thay bằng luật từng Dungeon (chỉ cho mang tối đa 1 Celestial hoặc giới hạn bậc tối đa ở ải đầu).
  * **Phương án C:** Không giới hạn gì, chấp nhận đội hình toàn Celestial mạnh tuyệt đối.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-08 — Xử lý 2 Công Thức Làm Giảm Bậc Độ Hiếm (`BF-039`, `BF-043`)

* **Bối cảnh thực tế trong `seed.ts` & `breeding_matrix.json`:**
  * `BF-039`: `heo_ac_quy` (`epic`) + `heo_vu_tru_tinh_van` (`celestial`) → `heo_phu_thuy` (`epic`) — lấy Celestial đi lai lại rớt về Epic.
  * `BF-043`: `heo_rong_lua` (`legendary`) + `heo_matcha` (`uncommon`) → `heo_rong_ngoc` (`epic`) — lấy Legendary lai ra Epic.
* **Phương án:**
  * **Phương án A:** Giữ nguyên hoàn toàn, không bổ sung công thức phụ.
  * **Phương án B (Khuyến nghị):** Giữ nguyên `BF-039` và `BF-043` để không làm mất dữ liệu cũ, nhưng trên UI HeoDex 2.0 **cảnh báo rõ Rarity đầu ra thấp hơn bố/mẹ**, đồng thời bổ sung thêm 1 công thức song song cùng bậc (ví dụ `Epic × Epic` phụ tạo `heo_phu_thuy`) để người chơi không phải tốn cooldown `heo_vu_tru_tinh_van` (`celestial`).
  * **Phương án C:** Nâng Rarity của `heo_phu_thuy` hoặc thay bố mẹ của `BF-039`.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Duyệt Phương án C &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-09 — Hoàn thiện Tứ Tượng (`FOUR_SYMBOLS`), 16 Loài Cụt Nhánh & Chiến lược Tiến Hóa

* **Bối cảnh thực tế trong dữ liệu:** Có **16 loài nút cụt chỉ làm con** (cộng thêm 7 loài cô lập = **23 loài chưa từng làm bố mẹ**). Trong nhóm `FOUR_SYMBOLS`: `BF-060` mới chỉ lấy `heo_huyen_vu + heo_bach_ho` tạo `heo_thai_cuc_than_thu`, còn **`heo_chu_tuoc` (`mythic`) bị cụt nhánh**, và **`heo_hoang_kim_thanh_long` (`celestial`)** đang mang hình ảnh Rồng phương Đông/Thanh Long nhưng gán `Lightning` (truyền thống Thanh Long là Mộc/Lôi) và không tham gia công thức Tứ Tượng.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** (1) Nối gián tiếp `heo_chu_tuoc` & ấn `Thanh Long` thành điều kiện mở khóa sức mạnh tối đa / Passive cộng hưởng của `heo_thai_cuc_than_thu` (`BF-060` hoặc cơ chế Đội hình Tứ Tượng); (2) Khóa **Element chính** cho `heo_hoang_kim_thanh_long` là `Lightning` (phụ `Light/Nature`); (3) Tiến hóa ưu tiên **Awakening / Bond Badge + Combat Form** khi vào trận, **bảo toàn 100% thiết kế đã duyệt trong chuồng nuôi** (đặc biệt V5.2).
  * **Phương án B:** Chỉ nối thêm công thức lai cho `heo_chu_tuoc`, chưa làm cơ chế Awakening/Form Shift cho các loài khác.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-10 — Phân biệt Cặp Tên Gần Nhau & Xử lý 7 Loài Procedural-Only trong `HeoDexModal.tsx`

* **Bối cảnh thực tế trong Source Code:**
  * Có `7` loài Common/Uncommon (`heo_sua`, `heo_dau`, `heo_vang`, `heo_xam`, `heo_cam`, `heo_matcha`, `heo_socola`) hiện chạy 100% bằng hình học procedural (không có `.glb` riêng), còn `53` loài dùng outfit GLB và `6` loài dùng model root/special.
  * Một số nhóm tên dễ gây hiểu lầm là bậc tiến hóa trực tiếp dù hệ thống hiện tách rời: `tra_sua` vs `nu_hoang_tra_sua` *(cô lập)*; `phi_hanh_gia` vs `phi_hanh_gia_meo` *(cô lập)* vs `vu_tru_tinh_van` vs `ngan_ha`; `thien_than` vs `thien_su` vs `nu_than_anh_sang`.
* **Phương án:**
  * **Phương án A:** Giữ nguyên mô tả cũ trong `seed.ts`, chỉ thêm badge lọc Clan/Element vào `HeoDexModal.tsx`.
  * **Phương án B (Khuyến nghị):** Giữ nguyên **ID, Tên, SVG/GLB** của toàn bộ 66 loài (không chạm 7 loài procedural trong baseline), bổ sung trường **Lore mở rộng + Nhãn phân vai (`Role Tag`)** trong file metadata mới `shared/heodexMetadata.ts` để tách bạch từng nhân vật trên UI HeoDex 2.0.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-11 — Đồng bộ Sai Lệch `hatchSeconds` (`300s` vs `120s`) & `growthSeconds` (11 Loài Đầu)

* **Bối cảnh thực tế trong Source Code:**
  * `breeding/genetics/breeding_matrix.json` ghi `hatchSeconds = 300` cho 8 công thức Rare (`BF-001, 004, 005, 006, 007, 008, 020, 024`), còn `shared/hatchery.ts` đặt `rare = 120` (server dùng `120s`).
  * `server/src/seed.ts` gán cứng `growthSeconds` cho **11 loài đầu** nhanh gấp `2.5x–6.4x` so với `RARITY_GROWTH_SECONDS` trong `shared/retention.ts` (`panda=170`, `nong_dan=165`, `tieu_thu=175`, `bang_gia=185`, `thien_than=220`, `ac_quy=220`, `phi_hanh_gia=230`, `hoang_tu=240`, `trung_thu=230`, `rong_lua=280`, `than_tai=300` vs bảng chuẩn `420 / 900 / 1800s`).
* **Phương án:**
  * **Phương án A:** Kéo toàn bộ 11 loài đầu về đúng bảng `RARITY_GROWTH_SECONDS` (`420/900/1800s`) cho đồng bộ tuyệt đối (tuy nhiên tân thủ sẽ phải chờ lâu hơn).
  * **Phương án B (Khuyến nghị):** Giữ nguyên tốc độ nhanh `120s` ấp Rare của `shared/hatchery.ts` và giữ nhịp `growthSeconds` nhanh cho 11 loài đầu để bảo đảm trải nghiệm không bị chờ đợi chán ngán; chỉ sửa file JSON thiết kế `breeding_matrix.json` cho khớp `shared/hatchery.ts` khi bước vào giai đoạn code.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

### DEC-12 — Phạm vi Triển khai & Liên kết Dungeon/Boss Drops trên `Zone 3–6`

* **Bối cảnh thực tế:** Sau giai đoạn thiết kế `HDEX-001`, cần xác định thứ tự triển khai để không ảnh hưởng tính năng chuồng nuôi và tiến độ Stage 4 đang phát triển.
* **Phương án:**
  * **Phương án A (Khuyến nghị):** Triển khai tuần tự 5 Giai đoạn độc lập có cổng kiểm thử riêng: **GĐ 1 (`HeoDex 2.0 UI Read-only`)** → **GĐ 2 (`Genetics & Breeding 2.0`)** → **GĐ 3 (`Bond & Combat Cost 16`)** → **GĐ 4 (`Dungeon/Boss Zone 3–6`)** → **GĐ 5 (`Evolution/Awakening`)**.
  * **Phương án B:** Gộp GĐ 1 + GĐ 2 thành một đợt triển khai lớn.
* **Phê duyệt của Chủ dự án:**
  * [ ] Duyệt Phương án A &nbsp;&nbsp; [ ] Duyệt Phương án B &nbsp;&nbsp; [ ] Ý kiến khác: `__________`

---

> **GHI CHÚ DỪNG:** Tài liệu `HEODEX_2.0_DECISION_LOG.md` này là cổng phê duyệt chính thức của nhiệm vụ `HDEX-001`. Mọi công việc lập trình hoặc chỉnh sửa dữ liệu **chỉ được phép bắt đầu sau khi Chủ dự án xác nhận lựa chọn tại các mục `DEC-01` → `DEC-12`**.
