# TASK HDEX-001: THIẾT KẾ HỆ THỐNG HEODEX 2.0 (`HEODEX_2.0_DESIGN_PROPOSAL.md`)

> **Dự án:** PIGORA WORLD  
> **Chế độ thực hiện:** `READ-ONLY RESEARCH & DESIGN` (Không sửa code, không sửa DB, không sửa công thức/chỉ số/asset, không tác động Production `PID 22972` / `PID 9220`).  
> **Trạng thái:** **Chờ Chủ dự án xem xét & phê duyệt** (không tự ý triển khai bất kỳ đề xuất nào).  
> **Nguồn đối chiếu thực tế:** `server/src/seed.ts` (`66` loài), `breeding/genetics/breeding_matrix.json` (`60` công thức), `client/src/components/HeoDexModal.tsx`, `client/src/game/sculptedPig3d.ts`, `shared/types.ts`, `shared/cosmetics.ts`, `shared/retention.ts`, `reports/batch*`.

---

## QUY ƯỚC MINH BẠCH DỮ LIỆU (3 LỚP THÔNG TIN)

1. **`[DỮ LIỆU ĐANG TỒN TẠI]`**: Thuộc tính thật đang chạy trong mã nguồn (`id`, `name`, `description`, `rarity`, `visualConfig` gồm `bodyColor/pattern/accessory/aura/tailStyle`, `skinImageUrl`, `outfits/*.glb`, công thức `BF-001..BF-060`).
2. **`[ĐỀ XUẤT THIẾT KẾ MỚI]`**: Toàn bộ phân loại `Clan`, `Element`, `Theme`, `Combat Role`, `Genetic Traits`, `Evolution Potential` và cơ chế chiến đấu/Boss/bí mật trong tài liệu này. Hiện tại **chưa có trường nào trong số này tồn tại trong code (`NOT IMPLEMENTED`)**.
3. **`[CHƯA ĐỦ CƠ SỞ KẾT LUẬN]`**: Những giống không có manh mối rõ ràng về nguyên tố hoặc vai trò chiến đấu trong ngoại hình/lore hiện tại sẽ được đánh dấu **`Neutral / Chưa xác định`** và xếp mức độ chắc chắn **`Low`**, tuyệt đối **không gán ép** chỉ để lấp đầy bảng.

---

## PHẦN 1 – TỔNG QUAN HỆ THỐNG HEODEX 2.0

### 1.0. Đối chiếu HeoDex 1.0 Hiện tại vs HeoDex 2.0 Đề xuất

| Tiêu chí | HeoDex 1.0 Hiện tại (`HeoDexModal.tsx` — `[DỮ LIỆU ĐANG TỒN TẠI]`) | HeoDex 2.0 Đề xuất (`[ĐỀ XUẤT THIẾT KẾ MỚI]`) |
| :--- | :--- | :--- |
| **Phân loại** | Chỉ có **1 trục duy nhất**: `Rarity` (`7` bậc: Common → Celestial) và trạng thái `Đã mở / Chưa mở`. | **6 trục định danh:** `Rarity` (giữ nguyên) + `Clan` + `Element` + `Theme[]` + `Combat Role` + `Evolution/Genetics`. |
| **Thông tin hiển thị** | Tên, Rarity, Mô tả ngắn, gợi ý `parentA + parentB` (nếu có công thức). | Hồ sơ sinh vật đầy đủ: Gia tộc, Hệ nguyên tố & khắc hệ, Kỹ năng nông trại + chiến đấu, Chuỗi tiến hóa, Công thức bí mật, Lịch sử gen cá thể. |
| **Giá trị sưu tầm** | Nhận Gem mở khóa lần đầu (`3–50 Gems`), đếm đủ 66 loài và nhận Danh hiệu. | Mở khóa **Clan Synergy**, **Album Tiến hóa**, **Thức tỉnh Nguyên tố**, **Điều kiện vào Dungeon/Boss** và săn cá thể **Gen SS / Đột biến**. |

---

### 1.1. Cấu trúc Clan (Gia tộc) & Phân tích Chống Trùng Lặp

#### Đánh giá danh sách Clan gợi ý ban đầu
Kiểm tra trực tiếp trên 66 giống heo cho thấy danh sách gợi ý 10 nhóm ban đầu rất sát thực tế nhưng có **4 điểm giao thoa / thiếu hụt** cần xử lý:
1. **Trùng tên `Celestial` giữa Gia tộc và Độ hiếm (`Rarity`):** Hiện tại bậc hiếm cao nhất trong `shared/types.ts` tên là `celestial` (10 loài, trong đó có *Thanh Long*, *Chiến Thần Không Gian*, *Băng Long* không thuộc Thiên Giới). Nếu đặt tên Gia tộc là `Celestial` sẽ gây nhầm lẫn lớn cho người chơi. **Đề xuất:** Đổi tên Gia tộc Thiên Giới thành **`Heavenly / Radiant Clan` (Thiên Giới Quang Minh)**.
2. **Giao thoa `Dragon Clan` (Long tộc) và `Four Symbols` (Tứ tượng):** `heo_hoang_kim_thanh_long` vừa là thủ lĩnh Long tộc, vừa là Thanh Long trong Tứ Linh Phương Đông; `heo_chu_tuoc` vừa thuộc Tứ Linh vừa gắn Lửa/Thiên điểu. **Giải pháp:** Cho phép mỗi giống mang **`Primary Clan` (Gia tộc chính) + `Secondary Clan` (Gia tộc phụ, tối đa 1)**.
3. **Giao thoa `Nature & Sea` (Thiên nhiên & Biển) và `Ice & Snow` (Băng tuyết):** `heo_huyen_vu` là Thần thú Tứ tượng nhưng mang Băng & Mai ngọc; `heo_ky_lan_bien` thuộc Biển cả. Giữ tách riêng **Băng Tuyết (`Frost`)** vì có tới 5 loài băng đặc trưng rõ nét (`bang_gia`, `chim_canh_cut`, `noel_tuyet`, `ky_si_bang`, `huyen_thoai_rong_bang`).
4. **Khoảng trống cho nhóm Heo Cơ Bản / Thú Cưng Nông Trại (`heo_hong`, `heo_vang`, `heo_xam`, `heo_shiba`...):** Nhóm này không hợp với 10 gia tộc thần thoại/ẩm thực kia. **Đề xuất bổ sung Gia tộc thứ 11: `Meadow & Critter` (Đồng Cỏ & Thú Cưng)** để chứa các giống nền tảng của nông trại.

#### Cấu trúc 11 Clan Đề xuất (Bản sắc & Clan Synergy)

| # | Mã Clan Đề xuất | Tên Tiếng Việt | Bản sắc & Chiến đấu (`Clan Synergy` khi ra trận 2 / 4 cùng Clan) | Số loài (`Primary` ước tính) |
| :-: | :--- | :--- | :--- | :---: |
| 1 | `DRAGON` | **Long Tộc** | Sức mạnh vảy rồng, chỉ số công/thủ toàn diện cao; Synergy: `+ATK% & Xuyên giáp`. | 6 |
| 2 | `FOUR_SYMBOLS` | **Tứ Tượng & Thần Thú Đông Phương** | Thanh Long *(Secondary)*, Bạch Hổ, Chu Tước, Huyền Vũ, Thái Cực, Hồ Ly; Synergy: `+Toàn chỉ số & Sát thương Kỹ năng`. | 5 |
| 3 | `RADIANT` | **Thiên Giới Quang Minh** *(đổi tên từ Celestial)* | Thiên thần, Thiên sứ, Nữ thần, Kỳ lân, Thái dương; Synergy: `+Hồi máu & Miễn nhiễm Debuff`. | 7 |
| 4 | `COSMOS` | **Vũ Trụ Tinh Vân** | Phi hành gia, Tinh vân, Ngân hà, Chí tôn khởi nguyên, Chiến thần không gian; Synergy: `+Tốc đánh & Sát thương Bỏ qua Giáp`. | 6 |
| 5 | `ROYAL_KNIGHT` | **Hoàng Gia & Chiến Binh** | Tiểu thư, Hoàng tử, Tướng quân, Hiệp sĩ, Ngọc bích; Synergy: `+Giáp, Khiên & Chống chịu`. | 5 |
| 6 | `NATURE_SEA` | **Thiên Nhiên & Biển Cả** | Cây trái, Hoa cỏ, Thần rừng, Kỳ lân biển, Tiên cá, Thiên nga, Hổ phách; Synergy: `+Hồi phục theo lượt & Tăng sản lượng Crop/Aqua`. | 10 |
| 7 | `FROST` | **Băng Tuyết Phương Bắc** | Băng giá, Chim cánh cụt, Noel, Kỵ sĩ băng; Synergy: `+Làm chậm & Tỷ lệ Đóng băng`. | 4 |
| 8 | `GOURMET` | **Ẩm Thực & Tiệm Bánh** | Sô-cô-la, Matcha, Trà sữa, Mochi, Macaron, Cà phê, Bánh quy, Kẹo bông; Synergy: `+Hồi Năng lượng (Mana) & Giảm hồi chiêu`. | 9 |
| 9 | `FESTIVAL` | **Tài Lộc & Lễ Hội** | Trung thu, Thần tài, Mèo thần tài, Lân sư rồng, Thỏ ngọc; Synergy: `+Vàng rơi & Tỷ lệ rớt nguyên liệu Boss`. | 5 |
| 10 | `SHADOW_MAGIC` | **Hắc Ám & Ma Thuật** | Ác quỷ, Phù thủy bóng đêm *(hiện cực ít, cần mở rộng trong tương lai)*; Synergy: `+Sát thương Bạo kích & Hút máu`. | 2 |
| 11 | `MEADOW_CRITTER` | **Đồng Cỏ & Thú Cưng** *(Bổ sung mới)* | Các giống heo khởi đầu, Bò sữa, Nông dân, Shiba, Sư tử nhí; Synergy: `+Tốc độ lớn & Giảm thời gian ấp/chế biến`. | 7 |

---

### 1.2. Hệ thống 8 Nguyên tố (`Elements`) + Trạng thái `Neutral`

Để đảm bảo nguyên tắc **"không phân nguyên tố chỉ dựa vào màu sắc ngoại hình"** và **"có bản sắc, tương khắc, ứng dụng chiến đấu & di truyền"**:

| Nguyên tố | Bản sắc & Cơ chế Chiến đấu | Ứng dụng Nông trại / Khám phá | Khả năng Di truyền qua Lai tạo |
| :--- | :--- | :--- | :--- |
| **1. `Fire` (Hỏa)** | Bạo phát sát thương cao, gây hiệu ứng *Thiêu đốt (Burn)* theo % HP. | Tăng tốc nấu/chế biến tại Bếp nông trại. | Trội khi lai với Lửa/Gió; tạo cộng hưởng *Thái Dương* khi gặp Ánh Sáng. |
| **2. `Water` (Thủy)** | Linh hoạt, hồi phục bền bỉ, giảm sát thương kỹ năng địch. | Tăng sản lượng & tốc độ nuôi tại Zone 4 Aqua. | Có thể tạo nhánh *Băng* nếu kết hợp Khí lạnh/Gió. |
| **3. `Nature` (Mộc / Thiên nhiên)** | Hồi máu theo thời gian (Regen), trói chân (Root), hút sinh lực. | Tăng sản lượng & xác suất nhân đôi Zone 3 Crop. | Kết hợp Lửa tạo Ánh Sáng/Hướng Dương; kết hợp Đất tạo Rừng/Hổ Phách. |
| **4. `Earth` (Thổ / Đất)** | Phòng thủ tối đa, tạo Khiên đá, phản sát thương cận chiến. | Tăng sức chứa/hiệu quả công trình nông trại & khai khoáng. | Truyền chỉ số DEF/HP cao cho đời con. |
| **5. `Ice` (Băng)** | Khống chế cứng (*Làm chậm / Đóng băng*), giảm tốc đánh đối thủ. | Bảo quản nguyên liệu chế biến lâu hơn, kích hoạt bí mật mùa tuyết. | Có thể di truyền dưới dạng Gen Lặn từ dòng Thủy/Bắc Cực. |
| **6. `Lightning` (Lôi / Điện)** | Tốc độ ra đòn nhanh nhất, đánh lan chuỗi sét (*Chain*), dễ Chí mạng. | Tăng tốc hồi năng lượng & giảm hồi chiêu trạm. | **Cảnh báo:** Hiện tại mới chỉ `heo_bach_ho` mang rõ bản sắc Lôi; cần mở rộng mạnh ở đợt sau! |
| **7. `Light` (Quang / Ánh Sáng)** | Thanh tẩy hiệu ứng xấu, hồi sinh/bảo hộ đồng đội, xuyên kháng cơ bản. | Tăng Triều cống tại Zone 5 Sanctuary. | Đối trọng trực tiếp với Bóng tối; dễ sinh *Thiên Giới* khi lai chéo. |
| **8. `Dark` (Ám / Bóng Tối)** | Gây lời nguyền (*Curse*), giảm giáp/giảm hồi máu địch, bạo kích đơn mục tiêu. | Mở khóa săn Boss Đêm & nguyên liệu Hắc Ám. | **Cảnh báo:** Hiện mới có `heo_ac_quy`, `heo_phu_thuy` (và một phần `heo_thai_cuc_than_thu`); cực kỳ thiếu hụt. |
| **+ `Neutral` (Chưa thức tỉnh)** | Không bị khắc chế bởi bất kỳ hệ nào; giữ vai trò **Phôi sạch** dễ tiếp nhận nguyên tố từ Bố hoặc Mẹ khi lai tạo. | Dùng cho các giống thuần nông trại/ẩm thực chưa có bản sắc nguyên tố rõ ràng. | 100% nhận nguyên tố của bố/mẹ mang hệ khi lai hoặc qua Đá Nguyên Tố. |

- **Vòng tròn Tương khắc (gợi ý chuẩn dễ nhớ cho người chơi):**
  - **Vòng Ngũ hành biến thể 4 hệ Tự nhiên:** `Fire` khắc `Nature` & `Ice` → `Nature` khắc `Earth` & `Lightning` → `Earth` khắc `Lightning` & `Water` → `Water` khắc `Fire`; `Ice` khắc `Nature` & `Wind/Water-control`; `Lightning` khắc `Water` & `Ice` (làm vỡ băng).
  - **Cặp Đối Lập Nhị Nguyên:** `Light` ↔ `Dark` **tương khắc lẫn nhau** (gây +25% sát thương lên nhau nhưng cũng nhận +25% từ nhau).

---

### 1.3. Hệ thống Chủ đề (`Theme` — Đa nhãn)
Một giống có thể mang 1–3 nhãn chủ đề. Trên 66 giống hiện tại đã xuất hiện rõ: `Farm & Rural`, `Sweet & Culinary`, `Cosplay & Pet`, `Royal & Noble`, `Knight & Warrior`, `Mythology & Eastern Beast`, `Dragon`, `Heavenly & Angel`, `Magic & Occult`, `Space & Sci-Fi`, `Festival & Seasonal`, `Winter & Ocean`, `Nature & Flora`.  
Các chủ đề chiến lược được quy hoạch **cho mở rộng tương lai (hiện tại = 0 giống trong 66 loài)**: **`Pirate` (Hải tặc)**, **`Ninja` (Nhẫn giả)**, **`Robot / Mecha` (Cơ khí)**, **`Dinosaur` (Khủng long)** *(mới có mầm `heo_ho_phach`)*, và **`Necromancer / Shadow`** sâu hơn.

---

### 1.4. Hệ thống 6 Vai trò Chiến đấu (`Combat Role`)

| Vai trò | Chức năng trong Đội hình 4 Heo | Nhóm giống phù hợp nhất |
| :--- | :--- | :--- |
| **`Tank`** | Đỡ đòn tuyến đầu, khiêu khích Boss, tạo Khiên bảo vệ đồng đội. | Giáp sĩ (`hiep_si`, `ky_si_bang`), `huyen_vu`, `ho_phach`, `panda`, `rong_ngoc` |
| **`Damage Dealer (DPS)`** | Gây sát thương vật lý/phép chủ lực (Đơn mục tiêu hoặc AoE). | Rồng (`rong_lua`, `rong_vang_hoang_hon`), `phuong_hoang`, `bach_ho`, `chu_tuoc`, `ac_quy`, `ho_ly_tinh`, `chien_than_khong_gian` |
| **`Support`** | Buff Công/Tốc/Mana, tăng Drop Vàng/Nguyên liệu hoặc giảm hồi chiêu. | Nhóm Ẩm Thực (`tra_sua`, `ca_phe_sua`), Tài Lộc (`than_tai`, `meo_may_man`), `hoang_tu`, `noel_tuyet` |
| **`Healer`** | Hồi HP trực tiếp, giải hiệu ứng xấu, hồi sinh đồng đội. | `thien_than`, `thien_su`, `tien_ca_ngoc`, `tien_hoa_anh_dao`, `tieu_thu`, `hoa_huong_duong` |
| **`Control`** | Đóng băng, Trói chân, Choáng, Mê hoặc, Hút trọng lực gom quái. | `bang_gia`, `huyen_thoai_rong_bang`, `than_rung`, `vu_tru_tinh_van`, `lan_su_rong`, `phu_thuy` |
| **`Hybrid`** | Đa nhiệm (vừa Tank/DPS hoặc Buff/Sát thương), thay đổi trạng thái. | `hoang_kim_thanh_long` (Heo ↔ Rồng V5.2), `thai_cuc_than_thu` (Âm ↔ Dương), `cau_vong`, `chi_ton_vu_tru` |

---

### 1.5. Hệ thống Đặc điểm Di truyền (`Genetic Traits`: Cố định vs Biến đổi)

| Phân tầng | Thuộc tính cụ thể | Bản chất | Ghi chú áp dụng |
| :--- | :--- | :--- | :--- |
| **A. Đặc tính CỐ ĐỊNH của Giống** *(Species Fixed — giống nhau ở mọi cá thể cùng `speciesId`)* | 1. Ngoại hình 3D gốc (`GLB/SVG`), `Rarity`, `Primary Clan`<br>2. Nguyên tố gốc (`Primary Element`)<br>3. Bộ 2 Kỹ năng chính (Đánh thường + Tuyệt kỹ loài)<br>4. Công thức sinh sản gốc | Không thay đổi khi lai; giữ nguyên 100% thiết kế hình ảnh đã duyệt. | Không làm rối hay biến dạng mô hình 3D của 66 loài. |
| **B. Đặc tính BIẾN ĐỔI theo Cá thể** *(Individual Genetics — lưu trên `user_pigs`, di truyền từ Bố/Mẹ)* | 1. **Ngoại hình phụ / Biến thể (`Shiny Tint / Aura Slot`)**: Thừa hưởng hào quang hiếm hoặc ánh màu đặc biệt (`1–3%` đột biến).<br>2. **Nguyên tố Lặn (`Secondary Element`)**: Thừa hưởng từ bố/mẹ khác hệ (`+15%` sát thương phụ hoặc kháng hệ đó).<br>3. **Đặc tính Thụ động (`Passive Trait`)**: Kế thừa `1` passive (VD: *Phàm Ăn +10% HP*, *Nhanh Nhẹn +8% SPD*, *Chiêu Tài +10% Gold*).<br>4. **Chỉ số Tiềm năng (`IV Grade`: C → B → A → S → SS)**: Hệ số nhân chỉ số (`0.85x` → `1.25x`), lai 2 bố mẹ IV cao hoặc dùng Catalyst cho sàn IV cao hơn.<br>5. **Đột biến Hiếm (`Mutation Trait`)** & **Gen Ẩn (`Recessive Gene`)**: Mang mầm gen của đời ông bà để kích hoạt công thức bí mật thế hệ F2/F3. | Tạo giá trị khác biệt giữa hai chú heo cùng loài (VD: *Heo Hiệp Sĩ Gen Lửa IV-S* khác *Heo Hiệp Sĩ thường*). | Giải quyết triệt để vấn đề 7 giống con có 2 công thức khác nhau. |

---

### 1.6. Hệ thống Tiềm năng Tiến hóa (`Evolution Potential`)
*(Đánh giá lý thuyết thiết kế; KHÔNG tự tạo hình thái 3D mới trong nhiệm vụ Read-Only này)*:
1. **Tiến hóa theo Bậc loài (`Species Promotion`):** Dùng bản sao trùng + Đá nguyên liệu để nâng bậc hoặc mở khóa nhánh kế tiếp trong cùng chuỗi (VD: `heo_tuong_quan → heo_hiep_si → heo_chien_than_khong_gian`; `heo_hong` thức tỉnh thành hệ Nguyên tố).
2. **Mở khóa Hình thái Đặc biệt (`Form Shift / Awakening`):** Nhân rộng cơ chế biến hình idle/skill như **Thanh Long Hoàng Kim V5.2 (`Dragon Form`)** cho các Mythic/Celestial đỉnh cao (*Chu Tước*, *Bạch Hổ*, *Huyền Vũ*, *Hồ Ly 9 Đuôi*, *Thái Cực*).
3. **Biến đổi nhờ Vật phẩm Boss (`Boss Catalyst Transformation`):** Tiêu thụ lõi Boss rơi từ Dungeon (VD: *Lõi Băng Vĩnh Cửu*, *Ngọc Hắc Long*) trong lúc ấp trứng hoặc thức tỉnh để chuyển hướng sang nhánh Huyền thoại/Bí mật.
4. **Mở khóa Giống Lai Bí mật (`Secret Hybrid`):** Lai 2 cá thể thỏa mãn điều kiện ẩn (Đúng cặp Gia tộc + Thời tiết `snow/rain/night` + Gen ẩn) để mở công thức ngoài bảng chính.


---

## PHẦN 2 – BẢNG PHÂN LOẠI ĐẦY ĐỦ 66 GIỐNG HEO

> **Nguyên tắc đối chiếu:** Mọi nhận định ở cột **Lý do phân loại** đều dẫn chiếu trực tiếp từ mô tả (`description`), cấu hình ngoại hình (`visualConfig`), phụ kiện/hào quang và cây công thức (`BF-001..BF-060`) trong `server/src/seed.ts`. Những giống không có manh mối nguyên tố trong dữ liệu thật được giữ là `Neutral / Chưa xác định` kèm mức chắc chắn `Low` hoặc `Medium`.

| # | ID & Tên (`[Hiện có]`) | Rarity (`[Hiện có]`) | Clan đề xuất (Chính / Phụ) | Element đề xuất | Theme (Đa nhãn) | Combat Role | Genetic Traits (Cố định & Tiềm năng) | Evolution Potential | Lý do phân loại (Dữ liệu thật `seed.ts`) | Mức độ chắc chắn |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | `heo_hong` (Heo Hồng Mũm Mĩm) | `common` | `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Farm & Rural` | `Hybrid` *(Tân thủ)* | Cố định: Neutral. Di truyền: Phôi sạch 100%, dễ nhận Gen Nguyên tố từ đối tác lai. | Thức tỉnh thành phôi Nguyên tố sơ cấp bằng Đá Boss hoặc giữ làm nhánh gốc Shop. | `seed.ts`: "Chú heo hồng mập mạp kinh điển, tính tình hiền lành và rất ham ăn"; `pat=none, acc=none`. Không có yếu tố phép thuật/nguyên tố. | **High** (Clan) / **Low** (Combat) |
| 2 | `heo_sua` (Heo Bò Sữa) | `uncommon` | `MEADOW_CRITTER` / `GOURMET` | `Neutral` *(Chưa xác định)* | `Farm & Rural`, `Cosplay & Pet` | `Support` | Cố định: Bò sữa (`cow`). Di truyền: Bị động *Nguồn Sữa (+Hồi phục nhẹ)*. | Có thể sản xuất Sữa nguyên liệu cho nhánh Ẩm thực; tiến hóa thành Heo Bò Tót/Phục vụ. | `seed.ts`: "Bộ lông trắng điểm đốm đen ngộ nghĩnh, luôn vui vẻ chạy quanh chuồng"; làm mẹ của `BF-001,003,006,008,020,031`. Thiếu yếu tố nguyên tố. | **Medium** |
| 3 | `heo_dau` (Heo Dâu Tây) | `uncommon` | `NATURE_SEA` / `GOURMET` | `Nature` | `Nature & Flora`, `Sweet & Culinary` | `Healer` | Cố định: Hoa quả (`leaf+spots`). Di truyền: Bị động *Hương Dâu (+% Hồi máu)*. | Tiến hóa/nâng cấp nguyên liệu cây ăn quả; mẹ tạo `heo_matcha`, `heo_mochi_dau`. | `seed.ts`: "Màu đỏ hồng ngọt ngào kèm chiếc lá xanh trên đầu trông hệt quả dâu chín mọng" (`acc=leaf`). Thuộc thực vật/thiên nhiên rõ. | **High** |
| 4 | `heo_vang` (Heo Mơ Vàng) | `common` | `MEADOW_CRITTER` / `NATURE_SEA` | `Neutral` *(hoặc Nature nhẹ)* | `Farm & Rural`, `Nature & Flora` | `Support` | Cố định: Hoa (`flower`). Di truyền: Tăng nhẹ Gold/May mắn. | Thức tỉnh thành nhánh Hoa hướng dương / Tài lộc nếu dùng vật phẩm Boss. | `seed.ts`: "Làn da vàng kem óng ả như nắng mai, mang lại không khí ấm áp"; `acc=flower`. Không nên gán vội sang `Light` chỉ vì màu vàng. | **Low** |
| 5 | `heo_xam` (Heo Đám Mây Xám) | `common` | `MEADOW_CRITTER` | `Neutral` *(Chưa đủ cơ sở)* | `Farm & Rural` | `Tank` *(Chậm/Ngủ)* | Cố định: Lông xù (`fluffy+stripes`). Di truyền: Tăng HP nền, ngủ gật hồi sức. | Có thể mở khóa nhánh Mây/Gió hoặc Bão trong tương lai (hiện là mẹ của `heo_panda`, `heo_bang_gia`). | `seed.ts`: "Tròn lẳn như cục bông xám mềm mịn, thích nằm ngủ gà ngủ gật dưới nắng". Chỉ mang nghĩa bóng "mây xám", không khẳng định nguyên tố Gió/Băng. | **Low** |
| 6 | `heo_cam` (Heo Quýt Ngọt) | `common` | `NATURE_SEA` / `GOURMET` | `Nature` | `Nature & Flora`, `Sweet & Culinary` | `Support` | Cố định: Quả có múi (`leaf+spots`). Di truyền: Hồi năng lượng đầu trận. | Kết nối sang `heo_trung_thu` (`BF-014`) và `heo_socola` (`BF-003`). | `seed.ts`: "Mũm mĩm màu cam rực rỡ với mùi hương trái cây tươi mát"; `acc=leaf`. Gắn thực vật/quả tương tự `heo_dau`. | **Medium** |
| 7 | `heo_panda` (Heo Gấu Trúc) | `rare` | `NATURE_SEA` | `Nature` *(hoặc Earth)* | `Nature & Flora`, `Cosplay & Pet` | `Tank` | Cố định: Tre trúc (`pat=panda, acc=leaf`). Di truyền: Chỉ số HP/DEF cao. | Gợi ý mở biến thể Võ Sư Gấu Trúc (Warrior/Tank) bằng nguyên liệu Boss Rừng. | `seed.ts`: "cực kỳ mê tre non và ngủ trưa", ngoại hình gấu trúc + lá tre rõ chủ đề Thiên nhiên. | **High** |
| 8 | `heo_matcha` (Heo Trà Xanh) | `uncommon` | `GOURMET` / `NATURE_SEA` | `Nature` | `Sweet & Culinary`, `Japanese/Culture` | `Support` | Cố định: Trà xanh (`acc=bow, aura=sparkle`). Di truyền: Giảm debuff / Thanh tẩy nhẹ. | Gốc của 7 công thức (nhiều nhất nhánh Ẩm thực & Hoa hướng dương / Thần rừng). | `seed.ts`: "Mang sắc xanh thanh mát dịu nhẹ và chiếc nơ xinh xắn đậm chất Nhật Bản". Có tính lá trà thiên nhiên + đồ ngọt. | **High** |
| 9 | `heo_socola` (Heo Sô-cô-la) | `uncommon` | `GOURMET` | `Neutral` *(Chưa xác định)* | `Sweet & Culinary` | `Support` | Cố định: Đầu bếp (`acc=hat_chef, aura=hearts`). Di truyền: Tăng buff nấu ăn/tiêu hao. | Tiến hóa theo nghề Đầu bếp / Barista (`heo_tra_sua`, `heo_ca_phe_sua`). | `seed.ts`: "Ngọt ngào như viên kẹo truffle", đội `hat_chef`. Không có nguyên tố tự nhiên rõ → giữ `Neutral`. | **Medium** (Clan) / **Low** (Element) |
| 10 | `heo_nong_dan` (Heo Bác Nông Dân) | `rare` | `MEADOW_CRITTER` | `Earth` *(hoặc Neutral)* | `Farm & Rural` | `Tank` / `Support` | Cố định: Nón rơm (`hat_straw`). Di truyền: Tăng năng suất thu hoạch & DEF bảo vệ chuồng. | Nâng cấp thành Trưởng Thôn / Đồn Điền; mở nhánh Chiến binh (`BF-035` → Tiểu Tướng Quân). | `seed.ts`: "Đội nón lá rơm đi tuần tra chuồng mỗi sáng, bảo vệ đàn heo con". Đã duyệt Baseline chuẩn. | **High** (Clan/Role) / **Medium** (Element) |
| 11 | `heo_tieu_thu` (Heo Tiểu Thư Nơ Hồng) | `rare` | `ROYAL_KNIGHT` | `Neutral` *(hoặc Light)* | `Royal & Noble` | `Healer` / `Support` | Cố định: Nơ lớn (`bow, aura=hearts`). Di truyền: Tăng hồi máu nhận vào. | Là mẹ của `heo_thien_than` (`BF-009/010`) và `heo_hoang_tu` (`BF-013`). | `seed.ts`: "Duyên dáng, kiêu kỳ với đôi mắt lấp lánh và chiếc nơ lụa ngoại cỡ". Không có manh mối nguyên tố trong mô tả. | **High** (Clan) / **Low** (Element) |
| 12 | `heo_bang_gia` (Heo Băng Giá) | `rare` | `FROST` | `Ice` | `Winter & Ocean`, `Magic & Occult` | `Control` | Cố định: Băng pha lê (`aura=frost, pat=star`). Di truyền: Tỷ lệ *Làm chậm* mục tiêu. | Hạt nhân của toàn bộ nhánh Băng (`chim_canh_cut`, `noel_tuyet`, `ky_si_bang`, `bach_ho`). | `seed.ts`: "Toát ra làn sương mát lạnh giữa ngày hè, da xanh pha lê lấp lánh"; `aura=frost`. Bằng chứng nguyên tố Ice 100%. | **High** |
| 13 | `heo_thien_than` (Heo Thiên Thần) | `epic` | `RADIANT` | `Light` | `Heavenly & Angel` | `Healer` | Cố định: Cánh trắng + hào quang (`acc=halo`). Di truyền: Hồi máu & Giải trừ 1 debuff. | Tiến hóa trực tiếp thành `heo_thien_su` (Celestial) hoặc lai tạo `heo_cau_vong` / `heo_phuong_hoang`. | `seed.ts`: "Sở hữu đôi cánh trắng muốt và vòng hào quang thánh thiện tỏa sáng". | **High** |
| 14 | `heo_ac_quy` (Heo Tiểu Ác Quỷ) | `epic` | `SHADOW_MAGIC` | `Dark` *(phụ Fire)* | `Magic & Occult`, `Dark/Demon` | `Damage Dealer` | Cố định: Sừng + đuôi nhọn (`horns, devil, aura=fire`). Di truyền: *Hút máu* hoặc *Bạo kích*. | Tiến hóa thành Đại Ác Ma (khi mở rộng Dark Clan); hiện lai ra `rong_lua`, `cau_vong`, `phu_thuy`. | `seed.ts`: "cặp sừng nhỏ và đuôi mũi tên... `aura=fire`"; đại diện hiếm hoi cho phe Hắc Ám. | **High** |
| 15 | `heo_phi_hanh_gia` (Heo Phi Hành Gia) | `epic` | `COSMOS` | `Lightning` *(hoặc Neutral/Sci-Fi)* | `Space & Sci-Fi` | `Damage Dealer` | Cố định: Mũ vũ trụ (`helmet_astro, pat=galaxy`). Di truyền: Tăng Tốc độ & Xuyên giáp. | Tiến hóa thẳng lên `heo_vu_tru_tinh_van` & `heo_ngan_ha` (Celestial). | `seed.ts`: "Du hành qua dải ngân hà trên chiếc mũ kính vũ trụ". Rõ Clan Cosmos; chưa rõ nguyên tố trong 8 hệ chuẩn (tạm gắn giả định `Lightning` cho công nghệ/tia năng lượng, cần chốt). | **High** (Clan) / **Low** (Element) |
| 16 | `heo_hoang_tu` (Heo Hoàng Tử) | `epic` | `ROYAL_KNIGHT` | `Light` *(hoặc Neutral)* | `Royal & Noble` | `Support` | Cố định: Vương miện (`crown, aura=gold_coins`). Di truyền: Buff +ATK% toàn đội. | Mở khóa nhánh Lãnh đạo (`than_tai`, `hoang_de_banh_quy`, `su_tu_nho`, `tuong_quan`, `hiep_si`). | `seed.ts`: "Mang dòng máu hoàng gia với vương miện vàng ròng và phong thái quý tộc". | **High** (Clan) / **Medium** (Element) |
| 17 | `heo_trung_thu` (Heo Đèn Lồng Trung Thu) | `epic` | `FESTIVAL` | `Fire` *(hoặc Light)* | `Festival & Seasonal` | `Support` / `Damage Dealer` | Cố định: Đèn lồng (`lantern, aura=fire`). Di truyền: Buff ánh sáng/đốt cháy nhẹ ban đêm. | Cầu nối nhánh Lễ hội tạo ra `heo_rong_lua`, `heo_than_tai`, `heo_noel_tuyet`. | `seed.ts`: "Mang theo ánh sáng ấm áp của đêm hội trăng rằm"; `aura=fire`. | **High** (Clan) / **Medium** (Element) |
| 18 | `heo_rong_lua` (Heo Hỏa Long Vương) | `legendary` | `DRAGON` | `Fire` | `Dragon`, `Mythology` | `Damage Dealer` | Cố định: Vảy & đuôi rồng (`wings, dragon, aura=fire`). Di truyền: *Thiêu đốt AoE*. | Tiến hóa thành `heo_hoang_dao_rong` (Mythic) hoặc `heo_phuong_hoang` / `heo_rong_ngoc`. | `seed.ts`: "vảy rồng rực cháy và đôi cánh uy nghiêm"; `aura=fire, pat=scales`. | **High** |
| 19 | `heo_than_tai` (Heo Thần Tài Vàng Ròng) | `legendary` | `FESTIVAL` | `Earth` *(hoặc Neutral/Kim)* | `Festival & Seasonal`, `Mythology & Eastern` | `Support` | Cố định: Thỏi vàng + mão (`aura=gold_coins`). Di truyền: Passive *+Gold & Loot Drop*. | Mở khóa `heo_hoang_dao_rong` (`BF-034`) & `heo_thien_su` (`BF-044`). | `seed.ts`: "Ôm thỏi vàng lớn mang tài lộc dồi dào". Đã duyệt Baseline chuẩn. Do `Earth` đại diện kim loại/kho báu trong 8 hệ (hoặc `Neutral`), xếp Medium ở Element. | **High** (Clan) / **Medium** (Element) |
| 20 | `heo_cau_vong` (Heo Kỳ Lân Cầu Vồng) | `legendary` | `RADIANT` | `Light` | `Heavenly & Angel`, `Mythology` | `Hybrid` *(Buff + Cleanse)* | Cố định: Cánh mây (`aura=rainbow`). Di truyền: Phản chiếu 7 màu / Thanh tẩy. | Tiến hóa lên `heo_thien_ha_ky_lan` (Celestial) hoặc lai tạo `heo_ky_lan_bien`, `heo_vu_tru_tinh_van`. | `seed.ts`: "Tỏa sắc cầu vồng nhiệm màu và đôi cánh mây bồng bềnh"; `aura=rainbow`. | **High** |
| 21 | `heo_shiba` (Heo Hóa Trang Cún Shiba) | `rare` | `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Cosplay & Pet` | `Damage Dealer` *(Nhanh nhẹn)* | Cố định: Cosplay cún (`aura=sparkle`). Di truyền: +Tốc độ / +Tỷ lệ tìm kho báu. | Cầu nối tạo Thú/Linh thú: `heo_meo_may_man`, `heo_su_tu_nho`, `heo_ho_ly_tinh`. | `seed.ts`: "mặc bộ đồ cún Shiba cam mật ong với cặp tai tam giác vểnh tinh nghịch". Không rõ nguyên tố → giữ `Neutral`. | **High** (Clan) / **Low** (Element) |
| 22 | `heo_tra_sua` (Heo Trà Sữa Trân Châu) | `epic` | `GOURMET` | `Water` *(hoặc Neutral)* | `Sweet & Culinary` | `Support` | Cố định: Ly trà sữa (`aura=hearts`). Di truyền: Hồi Mana/Stamina cho tổ đội. | Gợi ý tiến hóa thẳng thành `heo_nu_hoang_tra_sua` (hiện chưa có công thức nối). | `seed.ts`: "Đội nắp vòm trà sữa trân châu đường đen và ôm ly trà sữa". Thuộc đồ uống ngọt; gán Water/Neutral còn cần chốt. | **High** (Clan) / **Low** (Element) |
| 23 | `heo_mochi_dau` (Heo Bánh Mochi Dâu Tây) | `epic` | `GOURMET` / `NATURE_SEA` | `Nature` *(hoặc Neutral)* | `Sweet & Culinary` | `Healer` | Cố định: Cốc kem mochi (`aura=sparkle`). Di truyền: Tạo Khiên mềm + Hồi HP nhẹ. | Nối lên `heo_hoang_de_banh_quy` (`BF-027`). | `seed.ts`: "Nằm gọn trong cốc bánh ngọt phủ kem trắng và quả dâu tây". Có liên kết dòng `heo_dau` (`BF-022`). | **Medium** |
| 24 | `heo_meo_may_man` (Heo Mèo Thần Tài) | `legendary` | `FESTIVAL` / `MEADOW_CRITTER` | `Neutral` *(Chưa xác định)* | `Cosplay & Pet`, `Festival & Seasonal`, `Japanese` | `Support` | Cố định: Chuông vàng + đồng Koban (`aura=gold_coins`). Di truyền: Tăng Luck rơi đồ Boss. | Cụt nhánh (`parentUses=0`). Gợi ý mở công thức bí mật kết hợp `heo_than_tai` hoặc `heo_phi_hanh_gia`. | `seed.ts`: "Hóa thân Maneki-neko đeo chuông vàng, vẫy tay chiêu tài và ôm đồng Koban". Thuần Tài lộc/Thú cưng, không có nguyên tố tự nhiên. | **High** (Clan) / **Low** (Element) |
| 25 | `heo_nu_hoang_tra_sua` (Heo Nữ Hoàng Trân Châu Vàng) | `legendary` | `GOURMET` / `ROYAL_KNIGHT` | `Water` *(hoặc Neutral)* | `Sweet & Culinary`, `Royal & Noble` | `Support` | Cố định: Vương miện & trượng trân châu (`aura=gold_coins`). Di truyền: Hồi Mana diện rộng. | **Cô lập (`childOf=NONE, parentUses=0`)** — Nên mở tiến hóa từ `heo_tra_sua` + nguyên liệu/event. | `seed.ts`: "Siêu phẩm Độc Quyền Piggy Pass Mùa 1! Đội vương miện trà sữa hoàng kim". | **High** (Clan) / **Low** (Element) |
| 26 | `heo_tien_hoa_anh_dao` (Heo Tiên Hoa Anh Đào) | `legendary` | `NATURE_SEA` / `RADIANT` | `Nature` | `Nature & Flora`, `Magic & Occult` | `Healer` | Cố định: Cánh bướm anh đào (`aura=hearts`). Di truyền: Hồi máu + giải hiệu ứng. | **Cô lập (`childOf=NONE, parentUses=0`)** — Tiềm năng làm mẹ nhánh Tiên/Rừng hoặc công thức bí mật mùa Xuân. | `seed.ts`: "Đôi cánh bướm anh đào trong suốt và vòng hoa xuân bay bổng". | **High** |
| 27 | `heo_phi_hanh_gia_meo` (Heo Phi Hành Gia Mèo) | `legendary` | `COSMOS` / `MEADOW_CRITTER` | `Lightning` *(hoặc Neutral/Sci-Fi)* | `Space & Sci-Fi`, `Cosplay & Pet` | `Damage Dealer` | Cố định: Mũ phi hành gia tai mèo (`aura=sparkle`). Di truyền: +Tốc độ +Chí mạng. | **Cô lập (`childOf=NONE, parentUses=0`)** — Có thể là nhánh bí mật của `phi_hanh_gia` + `meo_may_man`. | `seed.ts`: "Mũ phi hành gia tai mèo dễ thương du hành qua ngân hà kẹo ngọt". Trùng mô-típ với `phi_hanh_gia`. | **High** (Clan) / **Low** (Element) |
| 28 | `heo_lan_su_rong` (Heo Lân Sư Rồng) | `epic` | `FESTIVAL` / `FOUR_SYMBOLS` | `Fire` | `Festival & Seasonal`, `Mythology & Eastern` | `Control` / `Support` | Cố định: Đầu lân đỏ vàng + trống hội (`aura=fire`). Di truyền: Đánh trống làm *Choáng* & Buff sĩ khí. | **Cô lập (`childOf=NONE, parentUses=0`)** — Hợp mở tiến hóa Lễ hội hoặc Boss Sự kiện Tết/Trung thu. | `seed.ts`: "đội đầu lân đỏ-vàng rực rỡ bên trống hội và chuông may mắn"; `aura=fire`. | **High** |
| 29 | `heo_tho_ngoc` (Heo Thỏ Ngọc Cung Trăng) | `legendary` | `FESTIVAL` / `RADIANT` | `Light` | `Festival & Seasonal`, `Mythology & Eastern` | `Support` / `Healer` | Cố định: Tai thỏ trắng + trăng rằm (`aura=sparkle`). Di truyền: Buff đặc biệt vào ban đêm (`night`). | **Cô lập (`childOf=NONE, parentUses=0`)** — Hợp công thức bí mật kết hợp `heo_trung_thu` vào ban đêm. | `seed.ts`: "Đôi tai thỏ ngọc trắng muốt, ôm bánh trung thu dưới ánh trăng rằm". | **High** |
| 30 | `heo_banh_macaron` (Heo Bếp Trưởng Macaron) | `rare` | `GOURMET` | `Neutral` *(Chưa xác định)* | `Sweet & Culinary` | `Support` | Cố định: Mũ đầu bếp + macaron (`aura=sparkle`). Di truyền: Chế biến nhanh/Buff HP trước trận. | Tiến hóa nghề Bếp → `heo_hoang_de_banh_quy` (`BF-028`) & `heo_thien_nga_trang` (`BF-029`). | `seed.ts`: "Đội mũ đầu bếp trắng tinh ôm bánh macaron dâu". Đã duyệt Batch 1. | **High** (Clan) / **Low** (Element) |
| 31 | `heo_ca_phe_sua` (Heo Cà Phê Sữa Đá) | `epic` | `GOURMET` | `Water` *(hoặc Ice nhẹ)* | `Sweet & Culinary`, `Vietnamese` | `Support` | Cố định: Nâu caramel + ly cà phê đá (`aura=sparkle`). Di truyền: Tăng Tốc độ hành động (*Haste*). | Tiến hóa thành `heo_hoang_de_banh_quy` (`BF-028`). | `seed.ts`: "ly cà phê sữa đá mát lạnh". Đã duyệt Batch 2A (`fc01548`). Gán yếu tố Đá/Nước nhẹ hoặc Neutral. | **High** (Clan) / **Low** (Element) |
| 32 | `heo_hoang_de_banh_quy` (Heo Hoàng Đế Bánh Quy) | `legendary` | `GOURMET` / `ROYAL_KNIGHT` | `Earth` *(hoặc Neutral)* | `Sweet & Culinary`, `Royal & Noble` | `Hybrid` *(Tank/Support)* | Cố định: Áo choàng + vương miện bánh gừng (`aura=gold_coins`). Di truyền: Buff đồng đội Gourmet. | Cụt nhánh (`parentUses=0`). Nên làm Thủ lĩnh nhóm Bánh ngọt. | `seed.ts`: "Khoác áo choàng hoàng gia và vương miện bánh quy gừng vàng óng". | **High** (Clan) / **Low** (Element) |
| 33 | `heo_may_keo_bong` (Heo Mây Kẹo Bông) | `epic` | `GOURMET` | `Neutral` *(Chưa đủ cơ sở)* | `Sweet & Culinary` | `Tank` / `Support` | Cố định: Mây kẹo bông (`aura=rainbow`). Di truyền: Giảm sát thương vật lý nhận vào (nệm bông). | **Cô lập (`childOf=NONE, parentUses=0`)** — Trùng tông ngọt ngào. | `seed.ts`: "bồng bềnh như đám mây kẹo bông ngọt ngào giữa tiệm bánh pastel". Thiếu nguyên tố chuẩn trong 8 hệ. | **Medium** (Clan) / **Low** (Element) |
| 34 | `heo_rong_vang_hoang_hon` (Heo Rồng Vàng Hoàng Hôn) | `legendary` | `DRAGON` | `Fire` *(phụ Light)* | `Dragon`, `Mythology` | `Damage Dealer` | Cố định: Vảy cam rực + hào quang hoàng hôn (`aura=fire`). Di truyền: Bắn cầu lửa tầm xa. | **Cô lập (`childOf=NONE, parentUses=0`)** — Có thể nối làm biến thể của `rong_lua` hoặc `hoang_dao_rong` vào lúc `sunset`. | `seed.ts`: "Vảy rồng ánh cam rực rỡ hòa cùng vầng hào quang hoàng hôn ấm áp"; `aura=fire`. | **High** |
| 35 | `heo_thien_nga_trang` (Heo Thiên Nga Trắng) | `epic` | `NATURE_SEA` / `RADIANT` | `Water` *(hoặc Light)* | `Royal & Noble`, `Nature & Flora` | `Healer` / `Support` | Cố định: Vương miện ngọc trai + cánh thiên nga (`aura=sparkle`). Di truyền: Né tránh + Hồi máu nhẹ. | Cụt nhánh (`parentUses=0`). Có thể nối làm cầu lai với `heo_tien_ca_ngoc` hoặc `heo_thien_su`. | `seed.ts`: "vương miện ngọc trai cùng đôi cánh thiên nga trắng muốt thanh lịch". | **Medium** |
| 36 | `heo_su_tu_nho` (Heo Sư Tử Nhí) | `legendary` | `MEADOW_CRITTER` / `ROYAL_KNIGHT` | `Fire` *(hoặc Earth)* | `Cosplay & Pet`, `Warrior` | `Damage Dealer` / `Tank` | Cố định: Bờm cam vàng (`aura=fire`). Di truyền: Tiếng gầm giảm công địch. | Lai tạo trực tiếp thành `heo_bach_ho` (Mythic, `BF-057`). | `seed.ts`: "Hóa trang bờm sư tử cam vàng oai vệ nhưng vẫn tròn ủm"; `aura=fire`. | **Medium** |
| 37 | `heo_chim_canh_cut` (Heo Chim Cánh Cụt) | `epic` | `FROST` / `NATURE_SEA` | `Ice` *(phụ Water)* | `Winter & Ocean`, `Cosplay & Pet` | `Damage Dealer` / `Control` | Cố định: Áo chim cánh cụt + khăn len (`aura=frost`). Di truyền: Đánh nhanh trên băng. | Cụt nhánh (`parentUses=0`). Nên nối với hệ Thủy/Băng (`ky_lan_bien`, `tien_ca_ngoc`). | `seed.ts`: "Mùa Đông Bắc Cực! khoác bộ áo chim cánh cụt xanh trắng"; `aura=frost`. Đã duyệt Batch 2A. | **High** |
| 38 | `heo_ky_lan_bien` (Heo Kỳ Lân Biển Cả) | `mythic` | `NATURE_SEA` | `Water` | `Winter & Ocean`, `Mythology` | `Damage Dealer` / `Healer` | Cố định: Sừng ngọc trai + vây cá (`aura=rainbow`). Di truyền: Điều khiển thủy triều AoE. | Tiến hóa / lai tiếp lên `heo_huyen_thoai_rong_bang` (`BF-050`) & `heo_tien_ca_ngoc` (`BF-053`). | `seed.ts`: "Huyền Thoại Đại Dương! Sừng kỳ lân ngọc trai... vây cá tiên". | **High** |
| 39 | `heo_hoa_huong_duong` (Heo Hoa Hướng Dương) | `epic` | `NATURE_SEA` / `RADIANT` | `Nature` *(phụ Light)* | `Nature & Flora` | `Support` / `Healer` | Cố định: Vòng hoa hướng dương (`aura=sparkle`). Di truyền: Hồi mana mạnh khi đánh ban ngày (`day`). | Tiền thân trực tiếp của `heo_than_rung` (`BF-042`) & `heo_thai_duong` (`BF-047`). | `seed.ts`: "đội vòng hoa hướng dương vàng óng luôn hướng về mặt trời". Đã duyệt Batch 2A. | **High** |
| 40 | `heo_hoang_dao_rong` (Heo Hoàng Đạo Kim Long) | `mythic` | `DRAGON` | `Light` *(hoặc Fire)* | `Dragon`, `Mythology & Eastern` | `Damage Dealer` | Cố định: Vảy kim long + ngọc châu (`aura=gold_coins`). Di truyền: Long ấn tăng Chí mạng. | Tiến hóa trực tiếp thành **`heo_hoang_kim_thanh_long`** (`BF-056`). | `seed.ts`: "Vảy kim long rực rỡ cùng ngọc châu mang lại đại cát". | **High** (Clan) / **Medium** (Element) |
| 41 | `heo_tuong_quan` (Heo Tiểu Tướng Quân) | `epic` | `ROYAL_KNIGHT` | `Earth` *(hoặc Fire)* | `Knight & Warrior`, `Mythology & Eastern` | `Tank` / `Support` | Cố định: Giáp tướng + cờ chiến thắng (`aura=fire`). Di truyền: Buff sĩ khí tuyến đầu. | Tiền thân của `heo_hiep_si` (`BF-037`). | `seed.ts`: "đội mũ giáp tướng quân oai phong cầm cờ chiến thắng". | **High** (Clan/Role) / **Medium** (Element) |
| 42 | `heo_vu_tru_tinh_van` (Heo Tinh Vân Vũ Trụ) | `celestial` | `COSMOS` | `Dark` *(hoặc Cosmos/Light)* | `Space & Sci-Fi` | `Control` / `Damage Dealer` | Cố định: Lông tím ngân hà + tinh vân (`aura=rainbow`). Di truyền: Hút trọng lực gom quái. | Tạo ra `heo_phu_thuy` (`BF-039`), `heo_ngan_ha` (`BF-046`), `heo_chien_than_khong_gian` (`BF-054`). | `seed.ts`: "lông tím ngân hà lấp lánh ánh sao và vầng tinh vân huyền ảo". Không khớp hẳn 1 trong 8 nguyên tố; có liên kết tạo `phu_thuy`. | **High** (Clan) / **Low** (Element) |
| 43 | `heo_hiep_si` (Heo Hiệp Sĩ Hoàng Kim) | `epic` | `ROYAL_KNIGHT` | `Light` *(hoặc Earth)* | `Knight & Warrior` | `Tank` | Cố định: Giáp vàng + khiên trái tim (`aura=sparkle`). Di truyền: Khiên bảo vệ đồng minh thấp máu. | Tiến hóa sang `heo_ky_si_bang` (`BF-041`) hoặc `heo_chien_than_khong_gian` (`BF-054`). | `seed.ts`: "khoác giáp vàng lấp lánh, khiên trái tim và mũ chiến binh". | **High** (Clan/Role) / **Medium** (Element) |
| 44 | `heo_noel_tuyet` (Heo Ông Già Noel Tuyết) | `legendary` | `FROST` / `FESTIVAL` | `Ice` | `Winter & Ocean`, `Festival & Seasonal` | `Support` | Cố định: Râu trắng + mũ Noel + túi quà (`aura=frost`). Di truyền: Ném hộp quà buff ngẫu nhiên đồng đội. | Cụt nhánh (`parentUses=0`). Giữ vai trò Tướng Sự Kiện Mùa Đông / Boss Giáng Sinh. | `seed.ts`: "Huyền Thoại Mùa Đông!... túi quà giáng sinh"; `aura=frost`. | **High** |
| 45 | `heo_phu_thuy` (Heo Phù Thủy Bóng Đêm) | `epic` | `SHADOW_MAGIC` | `Dark` | `Magic & Occult` | `Control` / `Damage Dealer` | Cố định: Nón phù thủy tím + đũa sao đêm (`aura=sparkle`). Di truyền: Lời nguyền giảm giáp/hồi máu. | Tiến hóa lên `heo_ho_ly_tinh` (`BF-051`); tiềm năng mở nhánh Hắc Ám mới. | `seed.ts`: "Phép Thuật Bí Ẩn! Đội nón phù thủy tím... cây đũa sao đêm". Đã duyệt Baseline chuẩn. | **High** |
| 46 | `heo_phuong_hoang` (Heo Phượng Hoàng Lửa) | `mythic` | `RADIANT` / `FOUR_SYMBOLS` | `Fire` | `Mythology` | `Damage Dealer` / `Hybrid` | Cố định: Cánh chim lửa + đuôi phượng (`aura=fire`). Di truyền: *Niết Bàn (Hồi sinh 1 lần/trận)*. | Nối lên `heo_thai_duong` (`BF-047`) & `heo_chu_tuoc` (`BF-059`). | `seed.ts`: "Đôi cánh lửa vàng cam rực cháy mang nguồn sinh khí bất diệt". Đã duyệt trực tiếp. *(Lưu ý trùng mô-típ với Chu Tước)*. | **High** |
| 47 | `heo_ky_si_bang` (Heo Kỵ Sĩ Băng Giá) | `epic` | `FROST` / `ROYAL_KNIGHT` | `Ice` | `Knight & Warrior`, `Winter & Ocean` | `Damage Dealer` / `Control` | Cố định: Giáp pha lê băng + kiếm tuyết (`aura=frost`). Di truyền: Đóng băng đơn mục tiêu. | Tiến hóa lên `heo_huyen_thoai_rong_bang` (`BF-050`) & `heo_huyen_vu` (`BF-055`). | `seed.ts`: "Hiệp Sĩ Phương Bắc! Khoác bộ giáp pha lê băng... thanh kiếm tuyết". | **High** |
| 48 | `heo_than_rung` (Heo Thần Rừng Cổ Thụ) | `mythic` | `NATURE_SEA` | `Nature` | `Nature & Flora`, `Mythology` | `Control` / `Tank` | Cố định: Vương miện cành lá phát sáng (`aura=sparkle`). Di truyền: Triệu hồi rễ cây trói Boss. | Cụt nhánh (`parentUses=0`). Rất hợp làm **Boss Zone 3 (Rừng Cổ)**. | `seed.ts`: "Huyền Thoại Rừng Xanh! Mang vương miện cành lá... linh khí thiên nhiên". | **High** |
| 49 | `heo_rong_ngoc` (Heo Rồng Ngọc Lục Bảo) | `epic` | `DRAGON` / `NATURE_SEA` | `Nature` | `Dragon`, `Mythology` | `Hybrid` *(Warrior/Tank)* | Cố định: Vảy ngọc lục bảo + sừng pha lê (`aura=sparkle`). Di truyền: Giáp vảy ngọc kháng phép. | Tạo ra `heo_ngoc_bich` (`BF-049`); có tiềm năng làm Rồng hệ Mộc trung cấp. | `seed.ts`: "Vảy ngọc lục bảo lấp lánh cùng cặp sừng pha lê xanh biếc". | **High** |
| 50 | `heo_thien_su` (Heo Thiên Sứ Ánh Sáng) | `celestial` | `RADIANT` | `Light` | `Heavenly & Angel` | `Healer` / `Support` | Cố định: Cánh thiên sứ vàng + hào quang (`aura=gold_coins`). Di truyền: Hồi máu + giải trừ toàn đội. | Bố mẹ chủ chốt tạo `chi_ton_vu_tru`, `thanh_long`, `nu_than_anh_sang`. | `seed.ts`: "Đôi cánh thiên sứ vàng rực cùng vầng hào quang thánh thiện tỏa sáng". | **High** |
| 51 | `heo_ho_phach` (Heo Hổ Phách Cổ Đại) | `epic` | `NATURE_SEA` *(hoặc Dinosaur)* | `Earth` | `Dinosaur/Prehistoric`, `Nature & Flora` | `Tank` | Cố định: Lông mật ong chứa tinh thể cổ đại (`aura=sparkle`). Di truyền: Hóa đá giảm 30% sát thương. | Nối lên `heo_huyen_vu` (`BF-055`). **Hạt nhân tiềm năng để mở nhánh Khủng Long / Tiền sử!** | `seed.ts`: "Kho Báu Hổ Phách!... ẩn chứa tinh thể cổ đại lấp lánh". Đã duyệt Batch 2A. | **High** |
| 52 | `heo_ngan_ha` (Heo Ngân Hà Vũ Trụ) | `celestial` | `COSMOS` | `Light` *(hoặc Cosmos)* | `Space & Sci-Fi` | `Damage Dealer` | Cố định: Dải sao tím xanh + hành tinh xoay (`aura=rainbow`). Di truyền: Gọi mưa sao băng AoE. | Hợp nhất tạo `heo_chi_ton_vu_tru` (`BF-048`) & `heo_thien_ha_ky_lan` (`BF-052`). | `seed.ts`: "Khoác dải sao tím xanh lung linh và vòng hành tinh xoay quanh". | **High** (Clan) / **Medium** (Element) |
| 53 | `heo_thai_duong` (Heo Thái Dương Thần Thú) | `mythic` | `RADIANT` | `Fire` *(phụ Light)* | `Mythology`, `Heavenly` | `Damage Dealer` / `Support` | Cố định: Hào quang mặt trời vàng rực (`aura=fire`). Di truyền: Đốt cháy toàn sân + tăng ATK đội. | Nối lên `heo_nu_than_anh_sang` (`BF-058`) & `heo_chu_tuoc` (`BF-059`). | `seed.ts`: "Thần Thoại Mặt Trời! Khoác vầng hào quang thái dương vàng rực rỡ". | **High** |
| 54 | `heo_chi_ton_vu_tru` (Heo Chí Tôn Khởi Nguyên) | `celestial` | `COSMOS` / `RADIANT` | `Light` *(hoặc All/Cosmos)* | `Space & Sci-Fi`, `Mythology` | `Hybrid` *(Boss/DPS)* | Cố định: Ngự trên ngân hà + vương miện tinh tú (`aura=rainbow`). Di truyền: Kỹ năng tối thượng bỏ qua kháng. | Cụt nhánh (`parentUses=0`). Đỉnh cao hệ Cosmic; có thể là Raid Boss Vũ Trụ. | `seed.ts`: "Chí Tôn Tối Thượng! Ngự trên dải ngân hà khởi nguyên với vương miện tinh tú". | **High** |
| 55 | `heo_ngoc_bich` (Heo Ngọc Bích Hoàng Gia) | `epic` | `ROYAL_KNIGHT` / `NATURE_SEA` | `Water` *(hoặc Earth)* | `Royal & Noble`, `Eastern` | `Support` / `Tank` | Cố định: Xanh ngọc bích + trâm ngọc (`aura=sparkle`). Di truyền: Kháng phép thuật. | Nối lên `heo_tien_ca_ngoc` (`BF-053`). | `seed.ts`: "Quý Tộc Phương Đông! Bộ lông xanh ngọc bích mượt mà cùng trâm ngọc". Không rõ hẳn Nước hay Đất. | **Medium** |
| 56 | `heo_huyen_thoai_rong_bang` (Heo Băng Long Chí Tôn) | `celestial` | `DRAGON` / `FROST` | `Ice` | `Dragon`, `Winter & Ocean`, `Mythology` | `Control` / `Damage Dealer` | Cố định: Cánh pha lê tuyết + sừng băng long (`aura=frost`). Di truyền: Bão tuyết đóng băng AoE. | Cụt nhánh (`parentUses=0`). Thủ lĩnh nhánh Băng & Boss Đỉnh Băng. | `seed.ts`: "Chí Tôn Băng Giá! Đôi cánh pha lê tuyết vĩnh cửu và sừng băng long". | **High** |
| 57 | `heo_ho_ly_tinh` (Heo Hồ Ly Chín Đuôi) | `mythic` | `FOUR_SYMBOLS` / `SHADOW_MAGIC` | `Fire` *(Lửa lam)* | `Mythology & Eastern`, `Magic & Occult` | `Control` / `Damage Dealer` | Cố định: Tai cáo + 9 đuôi lửa lam (`aura=fire`). Di truyền: *Mê hoặc* Boss/Địch tự đánh nhau. | Cụt nhánh (`parentUses=0`). Có tiềm năng thức tỉnh hình thái Cửu Vĩ Thiên Hồ hoặc Boss Mê Cung. | `seed.ts`: "Đôi tai hồ ly trắng hồng cùng 9 chiếc đuôi lửa lam huyền bí". Đã duyệt Baseline chuẩn. | **High** |
| 58 | `heo_thien_ha_ky_lan` (Heo Thiên Hà Kỳ Lân) | `celestial` | `RADIANT` / `COSMOS` | `Light` | `Mythology`, `Space & Sci-Fi` | `Damage Dealer` / `Hybrid` | Cố định: Sừng pha lê ánh trăng + cánh sao băng (`aura=rainbow`). Di truyền: Xuyên giáp theo tốc độ. | Cụt nhánh (`parentUses=0`). Hợp làm thú cưỡi/tướng tốc độ ánh sáng. | `seed.ts`: "Chí Tôn Kỳ Lân! Sừng pha lê ánh trăng và đôi cánh sao băng". | **High** |
| 59 | `heo_tien_ca_ngoc` (Heo Tiên Cá Ngọc Trai) | `mythic` | `NATURE_SEA` | `Water` | `Winter & Ocean`, `Mythology` | `Healer` / `Support` | Cố định: Đuôi tiên cá + vương miện san hô (`aura=sparkle`). Di truyền: *Khúc Hát Đại Dương* hồi phục & tạo khiên. | Cụt nhánh (`parentUses=0`). Hợp làm **Thủ hộ Zone 4 (Aqua / Đáy Biển)**. | `seed.ts`: "Thần Thoại Biển Sâu! Đuôi tiên cá lấp lánh ngọc trai cùng vương miện san hô". | **High** |
| 60 | `heo_chien_than_khong_gian` (Heo Chiến Thần Không Gian) | `celestial` | `COSMOS` / `ROYAL_KNIGHT` | `Lightning` *(hoặc Energy)* | `Space & Sci-Fi`, `Knight & Warrior`, `Mecha-adjacent` | `Damage Dealer` | Cố định: Giáp năng lượng ánh sao + cánh tinh vân (`aura=rainbow`). Di truyền: Sát thương bùng nổ. | Cụt nhánh (`parentUses=0`). Cầu nối tiềm năng sang **Chủ đề Robot / Mecha**. | `seed.ts`: "Giáp năng lượng ánh sao và đôi cánh tinh vân tối thượng". | **High** (Clan/Role) / **Medium** (Element) |
| 61 | `heo_huyen_vu` (Heo Huyền Vũ Băng Thạch) | `mythic` | `FOUR_SYMBOLS` / `FROST` | `Water` *(phụ Earth/Ice)* | `Mythology & Eastern`, `Winter & Ocean` | `Tank` | Cố định: Mai ngọc bích cổ văn + băng tinh (`aura=sparkle`). Di truyền: Phản đòn + Giảm 40% sát thương. | Nối lên `heo_thai_cuc_than_thu` (`BF-060`). Là 1 trong Tứ Linh Phương Đông. | `seed.ts`: "Thần thú phương Bắc mang mai ngọc bích khắc cổ văn và băng tinh vĩnh cửu". | **High** |
| 62 | `heo_hoang_kim_thanh_long` (Heo Hoàng Kim Thánh Long) | `celestial` | `DRAGON` / `FOUR_SYMBOLS` | `Lightning` *(hoặc Light/Wind)* | `Dragon`, `Mythology & Eastern` | `Hybrid` *(Boss-tier DPS/Buff)* | Cố định: Vảy vàng + sừng ngọc + **Form Rồng V5.2** (`aura=rainbow`). Di truyền: Khí tức Thánh Long cộng toàn chỉ số. | Cụt nhánh (`parentUses=0`), đã có **Hình thái Biến Rồng 4 pha V5.2 Option A**. Cần giữ nguyên bản 100%! | `seed.ts`: "Thánh long vảy vàng rực rỡ và sừng ngọc cổ đại tối thượng". Đã duyệt Baseline V5.2. | **High** (Clan/Form) / **Medium** (Element) |
| 63 | `heo_bach_ho` (Heo Bạch Hổ Lôi Thần) | `mythic` | `FOUR_SYMBOLS` | `Lightning` | `Mythology & Eastern` | `Damage Dealer` | Cố định: Lông bạch kim **sọc sấm xanh** (`aura=sparkle`). Di truyền: *Chuỗi Sét* đánh lan 3 mục tiêu. | Nối lên `heo_thai_cuc_than_thu` (`BF-060`). **Giống duy nhất hiện tại thể hiện rõ nguyên tố Sét (`Lightning`)!** | `seed.ts`: "Thần thú phương Tây lông bạch kim sọc sấm xanh, uy nghi và dễ mến". | **High** |
| 64 | `heo_nu_than_anh_sang` (Heo Nữ Thần Ánh Sáng) | `celestial` | `RADIANT` | `Light` | `Heavenly & Angel`, `Mythology` | `Support` / `Healer` | Cố định: Vương miện nhật quang + cánh ánh sáng (`aura=rainbow`). Di truyền: Bất tử tạm thời 1 lượt. | Cụt nhánh (`parentUses=0`). Thủ lĩnh tối cao của Thiên Giới Quang Minh. | `seed.ts`: "Vương miện nhật quang rạng ngời và cánh ánh sáng thánh khiết". | **High** |
| 65 | `heo_chu_tuoc` (Heo Chu Tước Lửa Thiêng) | `mythic` | `FOUR_SYMBOLS` | `Fire` | `Mythology & Eastern` | `Damage Dealer` | Cố định: Lông cánh phượng lửa thiêng phương Nam (`aura=sparkle`). Di truyền: Bão lửa AoE + giảm hồi máu địch. | **Cụt nhánh (`parentUses=0`)** — Bị bỏ sót khỏi `BF-060` Thái Cực Thần Thú (rất cần bổ sung mối liên kết Tứ Linh!). | `seed.ts`: "Thần thú phương Nam rực cháy lửa thiêng, lông cánh phượng hoàng lộng lẫy". | **High** |
| 66 | `heo_thai_cuc_than_thu` (Heo Thái Cực Thần Thú) | `celestial` | `FOUR_SYMBOLS` / `SHADOW_MAGIC` | `Light` + `Dark` *(Âm Dương)* | `Mythology & Eastern` | `Hybrid` *(Đổi thế Âm/Dương)* | Cố định: Âm Dương Bát Quái (`aura=rainbow`). Di truyền: Thế Dương tăng Công/Hồi, Thế Âm tăng Bạo/Khống chế. | Cụt nhánh (`parentUses=0`), đỉnh cao cột mốc loài 66. Có tiềm năng mở Form biến hóa Âm-Dương (nhưng chưa tạo model mới). | `seed.ts`: "Hợp nhất Âm Dương Bát Quái, uy lực tối thượng Tứ Linh". Đã duyệt trực tiếp từ Chủ dự án. | **High** |


---

## PHẦN 3 – BẢN ĐỒ QUAN HỆ (CLAN – NGUYÊN TỐ – LAI TẠO – TIẾN HÓA)

### 3.1. Sơ đồ Quan hệ giữa 11 Gia tộc (Liên minh, Giao thoa & Đối lập)

```mermaid
flowchart LR
  MEADOW["MEADOW_CRITTER (Phôi Gốc 7)"] -->|"Sinh trưởng / Thuần hóa"| NATURE["NATURE_SEA (10)"]
  MEADOW -->|"Nghề nghiệp / Quý tộc"| ROYAL["ROYAL_KNIGHT (5)"]
  MEADOW -->|"Chế biến nguyên liệu"| GOURMET["GOURMET (9)"]
  ROYAL <-->|"Bảo trợ / Lễ nghi"| FESTIVAL["FESTIVAL (5)"]
  NATURE <-->|"Thủy - Hàn Giao thoa"| FROST["FROST (4)"]
  NATURE <-->|"Sinh khí & Nhật quang"| RADIANT["RADIANT (7)"]
  RADIANT <-->|"Đối lập Nhị nguyên"| SHADOW["SHADOW_MAGIC (2 - Rất thiếu)"]
  RADIANT <-->|"Thiên hà & Thánh quang"| COSMOS["COSMOS (6)"]
  ROYAL -->|"Thăng hoa Chiến thần"| COSMOS
  DRAGON["DRAGON (6)"] <-->|"Thanh Long / Tứ Tượng"| FOUR["FOUR_SYMBOLS (5)"]
  SHADOW -.->|"Hội tụ Âm Dương"| FOUR
```

### 3.2. Sơ đồ Tương khắc & Cộng hưởng 8 Nguyên tố

```mermaid
flowchart TB
  FIRE["Fire (Hỏa)"] -->|"Khắc"| NATURE["Nature (Mộc)"]
  FIRE -->|"Tan chảy / Khắc"| ICE["Ice (Băng)"]
  NATURE -->|"Hút / Khắc"| EARTH["Earth (Thổ)"]
  NATURE -->|"Cách điện / Khắc"| LIGHTNING["Lightning (Lôi)"]
  EARTH -->|"Chặn dòng / Khắc"| WATER["Water (Thủy)"]
  EARTH -->|"Nối đất / Khắc"| LIGHTNING
  WATER -->|"Dập tắt / Khắc"| FIRE
  LIGHTNING -->|"Truyền dẫn / Khắc"| WATER
  LIGHTNING -->|"Phá vỡ / Khắc"| ICE
  ICE -->|"Đóng băng / Khắc"| NATURE

  LIGHT["Light (Quang)"] <-->|"Tương khắc 2 chiều (+25% DMG)"| DARK["Dark (Ám)"]
  NEUTRAL["Neutral (Phôi Sạch - 0 Khắc)"] -.->|"Tiếp nhận Gen 100%"| LIGHT
  NEUTRAL -.->|"Tiếp nhận Gen 100%"| FIRE
  NEUTRAL -.->|"Tiếp nhận Gen 100%"| WATER
```

### 3.3. Bản đồ Nhánh Lai tạo & Tiến hóa Tiềm năng (Kèm Cầu Nối 7 Giống Cô Lập)

```mermaid
flowchart TD
  SHOP["6 Giống Shop G0: hong, sua, dau, vang, xam, cam"] --> F1["Tầng F1 (Rare/Uncommon): panda, nong_dan, tieu_thu, bang_gia, matcha, socola, shiba, macaron"]
  F1 --> BR1["Nhánh Thiên Giới: thien_than -> cau_vong -> thien_su -> nu_than_anh_sang / thien_ha_ky_lan"]
  F1 --> BR2["Nhánh Rồng & Tứ Tượng: ac_quy/trung_thu -> rong_lua -> hoang_dao_rong -> hoang_kim_thanh_long (V5.2)"]
  F1 --> BR3["Nhánh Tứ Tượng Kết Hợp: ho_phach/ky_si_bang -> huyen_vu + su_tu_nho/bang_gia -> bach_ho -> thai_cuc_than_thu"]
  F1 --> BR4["Nhánh Vũ Trụ: phi_hanh_gia -> vu_tru_tinh_van -> ngan_ha -> chi_ton_vu_tru"]
  F1 --> BR5["Nhánh Biển & Băng: ky_lan_bien -> tien_ca_ngoc & huyen_thoai_rong_bang"]
  F1 --> BR6["Nhánh Ẩm Thực & Lễ Hội: tra_sua / ca_phe_sua / mochi_dau -> hoang_de_banh_quy | than_tai / meo_may_man"]

  BR1 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: trung_thu + Night"| ISO_THO["tho_ngoc (Hiện cô lập)"]
  BR2 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: rong_lua + Sunset"| ISO_RONGHH["rong_vang_hoang_hon (Hiện cô lập)"]
  BR2 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: trung_thu + Đá Boss"| ISO_LAN["lan_su_rong (Hiện cô lập)"]
  BR4 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: phi_hanh_gia + meo_may_man"| ISO_MEO["phi_hanh_gia_meo (Hiện cô lập)"]
  BR6 -.->|"ĐỀ XUẤT TIẾN HÓA: tra_sua ->"| ISO_TS["nu_hoang_tra_sua (Hiện cô lập)"]
  BR6 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: mochi + may_xam"| ISO_KEO["may_keo_bong (Hiện cô lập)"]
  F1 -.->|"ĐỀ XUẤT NỐI BÍ MẬT: hoa_huong_duong + thien_than"| ISO_DAO["tien_hoa_anh_dao (Hiện cô lập)"]
```

---

## PHẦN 4 – CÁC VẤN ĐỀ PHÁT HIỆN & KHOẢNG TRỐNG CẦN QUYẾT ĐỊNH

### 4.1. Thống kê Tổng hợp Mức độ Chắc chắn Dữ liệu trên 66 Giống

| Mức độ chắc chắn | Số lượng giống | Ý nghĩa kiểm toán | Danh sách đầy đủ (`66/66`) |
| :--- | :---: | :--- | :--- |
| **`High` (Đủ dữ liệu rõ)** | **34 / 66** | Clan, Element, Role khớp chặt với `description` & `visualConfig/aura` thực tế trong `seed.ts`. | `dau`, `panda`, `matcha`, `bang_gia`, `thien_than`, `ac_quy`, `rong_lua`, `cau_vong`, `tien_hoa_anh_dao`, `lan_su_rong`, `tho_ngoc`, `rong_vang_hoang_hon`, `chim_canh_cut`, `ky_lan_bien`, `hoa_huong_duong`, `noel_tuyet`, `phu_thuy`, `phuong_hoang`, `ky_si_bang`, `than_rung`, `rong_ngoc`, `thien_su`, `ho_phach`, `thai_duong`, `chi_ton_vu_tru`, `huyen_thoai_rong_bang`, `ho_ly_tinh`, `thien_ha_ky_lan`, `tien_ca_ngoc`, `huyen_vu`, `bach_ho`, `nu_than_anh_sang`, `chu_tuoc`, `thai_cuc_than_thu` |
| **`Medium` (Rõ Clan/Theme, Mờ Element/Role)** | **16 / 66** | Rõ gia tộc & chủ đề, nhưng nguyên tố chỉ mang tính suy luận gần đúng hoặc có 2 phương án cần Chủ dự án chọn. | `sua`, `cam`, `nong_dan`, `hoang_tu`, `trung_thu`, `than_tai`, `mochi_dau`, `thien_nga_trang`, `su_tu_nho`, `hoang_dao_rong`, `tuong_quan`, `hiep_si`, `ngan_ha`, `ngoc_bich`, `chien_than_khong_gian`, `hoang_kim_thanh_long` |
| **`Low` (Thiếu dữ liệu Nguyên tố / Chiến đấu)** | **16 / 66** | Không có căn cứ nguyên tố rõ ràng trong mô tả/ngoại hình thực tế (`Neutral` hoặc hệ tạm gán); nhiều loài thuộc nhóm Nông trại/Ẩm thực/Vũ trụ cần Chủ dự án xác nhận. | `hong`, `vang`, `xam`, `socola`, `tieu_thu`, `phi_hanh_gia`, `shiba`, `tra_sua`, `meo_may_man`, `nu_hoang_tra_sua`, `phi_hanh_gia_meo`, `banh_macaron`, `ca_phe_sua`, `hoang_de_banh_quy`, `may_keo_bong`, `vu_tru_tinh_van` |

### 4.2. Các Nhóm Bị Trùng Lặp Chủ đề / Ngoại hình
1. **Nhóm Ẩm Thực / Đồ Ngọt (`10` loài — chiếm `15.1%` Pokedex):** `sua`, `dau`, `socola`, `matcha`, `banh_macaron`, `tra_sua`, `mochi_dau`, `ca_phe_sua`, `hoang_de_banh_quy`, `nu_hoang_tra_sua`, `may_keo_bong` *(11 loài nếu tính cả Dâu Tây)*. Thiếu bản sắc chiến đấu tách biệt nhau.
2. **Nhóm Ánh Sáng / Thiên Giới (`14` loài):** Tập trung quá dày ở vai trò Healer/Light, gây mất cân bằng khắc hệ khi thiếu phe đối trọng Bóng Tối.
3. **Cặp Trùng Mô-típ Trực Tiếp:**
   - `heo_phi_hanh_gia` (Epic) vs `heo_phi_hanh_gia_meo` (Legendary, cô lập).
   - `heo_phuong_hoang` (Mythic, Lửa) vs `heo_chu_tuoc` (Mythic, Lửa — đều là Thần điểu Lửa!).
   - `heo_hoang_dao_rong` (Mythic) vs `heo_rong_vang_hoang_hon` (Legendary, cô lập — đều là Rồng Vàng!).
   - `heo_than_tai` vs `heo_meo_may_man` (cùng chủ đề Tài lộc, aura `gold_coins`).

### 4.3. Kiểm Tra 5 Điểm Nóng Trong Hệ Thống Lai Tạo (Không Tự Sửa — Chỉ Phân Tích)

#### 1) 7 Giống Bị Cô Lập Hoàn Toàn (`childOf = NONE`, `parentUses = 0`)
- Danh sách: `heo_nu_hoang_tra_sua` (Pass M1), `heo_tien_hoa_anh_dao` (Gacha S1), `heo_phi_hanh_gia_meo` (Gacha S1), `heo_lan_su_rong` (Event), `heo_tho_ngoc` (Event), `heo_may_keo_bong` (Gacha S2), `heo_rong_vang_hoang_hon` (Gacha S2).
- **Tác động:** Người chơi bỏ công/tiền sở hữu nhưng chỉ dùng để trưng bày hoặc lấy vàng thụ động, không tham gia vào vòng lặp di truyền hay tiến hóa.
- **Đề xuất phương án:** Giữ nguyên độ hiếm & nguồn phát hành giới hạn, nhưng **cho phép làm bố/mẹ trong Công Thức Bí Mật** (hoặc là đích tiến hóa có điều kiện từ bản thường như `heo_tra_sua → heo_nu_hoang_tra_sua`).

#### 2) 23 Giống Cụt Nhánh (`parentUses = 0`)
- Gồm 7 giống cô lập ở trên + 16 giống cuối nhánh:
  - *Epic (2):* `heo_thien_nga_trang`, `heo_chim_canh_cut`.
  - *Legendary (3):* `heo_meo_may_man`, `heo_hoang_de_banh_quy`, `heo_noel_tuyet`.
  - *Mythic (4):* `heo_than_rung`, `heo_ho_ly_tinh`, `heo_tien_ca_ngoc`, `heo_chu_tuoc`.
  - *Celestial (7):* `heo_chi_ton_vu_tru`, `heo_huyen_thoai_rong_bang`, `heo_thien_ha_ky_lan`, `heo_chien_than_khong_gian`, `heo_hoang_kim_thanh_long`, `heo_nu_than_anh_sang`, `heo_thai_cuc_than_thu`.
- **Điểm bất hợp lý lớn nhất:** **`heo_chu_tuoc` (Chu Tước)** là 1 trong Tứ Linh Phương Đông nhưng lại bị bỏ cụt nhánh, không nối vào `BF-060` (`heo_thai_cuc_than_thu`, hiện chỉ lai từ `huyen_vu + bach_ho`), cũng như `heo_hoang_kim_thanh_long` đứng ngoài công thức Thái Cực. Trong khi đó `heo_than_rung` và `heo_tien_ca_ngoc` là 2 Mythic đẹp rất hợp nối tiếp với nhánh Thiên nhiên/Biển.

#### 3) 7 Trường Hợp Nhiều Công Thức Tạo Cùng 1 Kết Quả
- `heo_tieu_thu`: `BF-005` (`hong+dau`) & `BF-008` (`hong+sua`)
- `heo_bang_gia`: `BF-006` (`xam+sua`) & `BF-007` (`xam+dau`)
- `heo_thien_than`: `BF-009` (`tieu_thu+panda`) & `BF-010` (`tieu_thu+matcha`)
- `heo_trung_thu`: `BF-014` (`cam+matcha`) & `BF-015` (`nong_dan+socola`)
- `heo_cau_vong`: `BF-018` (`thien_than+phi_hanh_gia`, không thuốc) & `BF-019` (`thien_than+ac_quy`, **cần Thuốc Đột Biến**)
- `heo_ca_phe_sua`: `BF-025` (`socola+nong_dan`) & `BF-026` (`socola+tra_sua`)
- `heo_hoang_de_banh_quy`: `BF-027` (`hoang_tu+mochi_dau`, không thuốc) & `BF-028` (`ca_phe_sua+banh_macaron`, **cần Thuốc Đột Biến**)
- **Đề xuất:** Khi áp dụng Hệ Gen 4-Slot, các công thức đòi hỏi độ khó/Thuốc Đột Biến cao hơn (`BF-019`, `BF-028`, `BF-026`) sẽ **đảm bảo sàn IV cao hơn (`A/S`) hoặc truyền Passive/Gen nguyên tố đặc biệt** để phần thưởng xứng đáng với chi phí.

#### 4) 4 Cặp Bố Mẹ Tạo Kết Quả Cạnh Tranh
- `heo_sua + heo_xam` → `BF-001: panda (w=65)` vs `BF-006: bang_gia (w=50)`
- `heo_nong_dan + heo_socola` → `BF-015: trung_thu (w=60)` vs `BF-025: ca_phe_sua (w=60)`
- `heo_hoang_tu + heo_shiba` → `BF-023: meo_may_man (w=55, cat)` vs `BF-030: su_tu_nho (w=60, cat)`
- `heo_matcha + heo_vang` → `BF-024: banh_macaron (w=60)` vs `BF-033: hoa_huong_duong (w=60)`
- **Đề xuất:** Không xóa công thức nào; thay vào đó trong HeoDex 2.0 hiển thị rõ tỷ lệ % của cả 2 nhánh cho người chơi hiểu, hoặc tách điều kiện môi trường (VD: thời tiết `snow` ưu tiên ra `bang_gia`).

#### 5) 2 Công Thức Hiện Tượng Giảm Độ Hiếm Đời Con
- **`BF-039`:** `heo_ac_quy` (`epic`) + `heo_vu_tru_tinh_van` (`celestial`, phí ấp `1.200G` + cooldown 30p) → **`heo_phu_thuy` (`epic`)**.
- **`BF-043`:** `heo_rong_lua` (`legendary`, phí `600G`) + `heo_matcha` (`uncommon`) → **`heo_rong_ngoc` (`epic`)**.
- **Đề xuất (Chờ duyệt):** Vì `BF-039` cần giữ đường mở khóa `phu_thuy`, có thể giữ nguyên công thức hoặc về lâu dài bổ sung 1 đường thay thế dùng cặp Epic (`ac_quy + banh_macaron/trung_thu` hoặc `ac_quy + than_rung`) để người chơi không phải hy sinh lượt hồi chiêu quý giá của `Celestial` chỉ để lấy `Epic`.

### 4.4. Khoảng Trống Hệ Thống & Bảng Quyết Định Dành Cho Chủ Dự Án

| Hạng mục cần Chủ dự án quyết định | Vấn đề hiện tại | Lựa chọn đề xuất |
| :--- | :--- | :--- |
| **Q1. Tên Clan Thiên Giới** | Trùng tên `Celestial` với Rarity bậc 7. | Chọn **`Radiant Clan` (Thiên Giới Quang Minh)** hay giữ tên khác? |
| **Q2. Hệ Nguyên tố cho Nhóm Nông Trại / Ẩm Thực / Vũ Trụ** | 12–16 loài chưa có nguyên tố trong lore. | Giữ là **`Neutral` (Phôi sạch nhận Gen từ bố/mẹ)** hay gán cứng 1 nguyên tố mặc định cho nhóm Vũ trụ (`Lightning`) & Ẩm thực (`Water/Earth`)? |
| **Q3. Cách nối 7 Giống Độc Quyền (Pass/Gacha/Event)** | Đang cô lập 100%, không lai được. | Cho phép làm **Bố/Mẹ trong Công thức Bí mật** (còn việc mở khóa chúng vẫn chỉ qua Pass/Gacha/Event để giữ giá trị độc quyền)? |
| **Q4. Cặp Trùng Mô-típ (`Phượng Hoàng` vs `Chu Tước`, `Rồng Vàng Hoàng Hôn` vs `Hoàng Đạo Kim Long`)** | Gần nhau về hình tượng. | Giữ nguyên hình dáng 100%, phân tách bằng **Clan/Element/Vai trò Chiến đấu** khác biệt? |
| **Q5. Thứ tự bù Khoảng trống Chủ đề mới** | Mới có 0 Hải tặc, 0 Ninja, 0 Robot, 0 Khủng long; rất ít Bóng tối (2) & Điện (1). | Ưu tiên làm cụm **Bóng Tối & Điện** trước (để cân bằng 8 Nguyên tố chiến đấu), sau đó tới **Hải tặc (Zone 4)** và **Khủng long (từ Hổ phách)**? |

---

## PHẦN 5 – ĐỀ XUẤT THỨ TỰ TRIỂN KHAI TIẾP THEO (CHỜ PHÊ DUYỆT)

Khi Chủ dự án phê duyệt bản thiết kế HeoDex 2.0 này, lộ trình triển khai an toàn được chia thành **5 bước tuần tự** để không bao giờ làm hỏng hệ thống farm hiện tại:

### Bước 1: HeoDex 2.0 (`Metadata + UI`) — *Rủi ro rất thấp*
- Bổ sung bảng/cấu hình tĩnh `PigTaxonomy` (gắn `clan`, `secondaryClan`, `element`, `themes[]`, `combatRole`, `lore`) cho toàn bộ 66 loài hiện có vào `shared/`.
- Nâng cấp `HeoDexModal.tsx`: thêm bộ lọc theo **Gia tộc** và **Nguyên tố**, hiển thị thẻ vai trò, cây quan hệ gia phả và cảnh báo công thức cạnh tranh (`BF-001/006`, v.v.).
- *Không đụng tới công thức lai tạo hay cân bằng Vàng/Gem.*

### Bước 2: Hệ thống Di truyền (`4-Slot Genetics`) — *Rủi ro trung bình*
- Mở rộng bảng `user_pigs` (backward-compatible, các heo cũ mặc định IV `B` sạch): thêm `iv_grade`, `recessive_element`, `inherited_passive`, `hidden_gene`.
- Nâng cấp `resolveBreeding()` giữ nguyên 60 công thức đầu ra, bổ sung logic di truyền 4 gen từ Bố/Mẹ (công thức khó/Catalyst cho sàn IV cao hơn).

### Bước 3: Lai tạo Bí mật (`Secret Breeding`) — *Rủi ro trung bình*
- Tận dụng ngay hệ thống `ambiance` (`day/sunset/night`, `clear/rain/petals/snow`) sẵn có để mở công thức biến thể thời tiết và cầu nối cho **7 giống Độc quyền** làm bố mẹ ẩn.
- Không xóa bất kỳ công thức nào trong `BF-001..BF-060`.

### Bước 4: Vật phẩm & Đột biến từ Boss (`Boss Drops & Evolution`) — *Rủi ro trung bình–cao*
- Kết nối Zone 3 Crop + Zone 4 Aqua với Nguyên liệu Boss để chế tạo **Đá Thức Tỉnh Nguyên Tố** (biến phôi `Neutral` thành nguyên tố mong muốn), **Xúc tác Huyết thống** và **Tiến hóa bản sao trùng** (tiêu thụ bản sao dư → giải quyết luôn bài toán lạm phát/dư thừa heo).

### Bước 5: Chiến đấu & Dungeon (`Squad Combat & Zone Bosses`) — *Lớp gameplay mới hoàn chỉnh*
- Triển khai chế độ Tổ đội 4 Heo (tận dụng tối đa `Clan Synergy` của 11 Gia tộc, bảng Khắc hệ 8 Nguyên tố và 6 Vai trò chiến đấu).
- Triển khai Dungeon/Boss gắn trực tiếp với từng Zone bản đồ (`Thần Rừng` ở Z3, `Thủy Quái` ở Z4, `Băng Long` ở Đỉnh tuyết, `Hắc Ám` mở khóa Zone 6) để khép kín vòng lặp: **Nuôi & Trồng → Chế biến Buff → Săn Boss → Rơi Xúc tác → Lai tạo Bí mật & Tiến hóa Heo**.
