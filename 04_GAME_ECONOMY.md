# 04. HỆ THỐNG KINH TẾ GAME (GAME ECONOMY ANALYSIS)

> Toàn bộ số liệu trong tài liệu này được trích xuất trực tiếp từ `shared/*.ts` và `server/src/*.ts` (`c23285d` + ghi chú riêng phần đổi mới ở Wave 219 Uncommitted). **Không sử dụng bất kỳ dữ liệu tài khoản người chơi thật nào.**

---

## 1. Các Loại Tiền Tệ trong PIGORA WORLD

| Tiền tệ | Vai trò | Nguồn kiếm chính | Nơi tiêu chính | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **Vàng (`gold`)** | Tiền tệ mềm (Soft Currency) | Khởi đầu `600G`; Quà Cảm Ơn; Bán heo; Hũ Heo Đất; Crop/Aqua/Sanctuary; Nhiệm vụ/Checkin/Bounty/Mini-game/Guild; Nựng/Hàng xóm/Fashion Vote | Mua heo (`100–180G`), Thức ăn/Xà phòng/Thuốc Đột Biến (`15–400G`), Phí lai & mượn giống, Mở rộng chuồng (`400–5.500G`), Nâng Trạm 3D (`600–4.500G`), Mua Theme/Prop/Phụ kiện thường, Vé Gacha tuần (`2.500G`), Góp Guild, Hạt giống/Thủy sản | `Đã hoàn thành và đang hoạt động` |
| **Kim Cương (`gems`)** | Tiền tệ cứng (Hard / Premium Currency) | Khởi đầu `25 Gems`; Mở loài mới HeoDex (`+3` → `+50 Gems`); Thưởng sinh sản hiếm (`BREED_GEM_DAILY_CAP = 100/ngày`); Lên cấp (`+3 Gems/lv`); Onboarding (`35`); Check-in; Quests; Bounty (`61/tuần`); Achievements (`151`); Sanctuary Celestial (`1/4h`); Daily Share (`10`); Referral (`25`/`15`); Store IAP Sandbox | Theme/Prop/Phụ kiện/Aura cao cấp (`50–280 Gems`); Gacha (`40` x1 / `360` x10); Piggy Pass VIP (`420 Gems`); Helper Pass (`280 Gems`); Heo Quản Gia Vĩnh Viễn (`290 Gems`) | `Đã hoàn thành và đang hoạt động` *(mua nạp tiền thật chạy Sandbox)* |
| **Bánh Quy Cầu Vồng (`gacha_tokens`)** | Token bảo hiểm Gacha | Quay Gacha ra đồ trùng (`3/15/45/120` token theo tier) hoặc thưởng mốc Supply (`+3`) | Đổi thẳng trong `GACHA_TOKEN_EXCHANGE_SHOP` (`60` Rare / `150` Epic / `300` Legendary) | `Đã hoàn thành và đang hoạt động` |
| **Vé Hộp Quà Skin (`gacha_ticket`)** | Vé quay Gacha miễn phí | Onboarding (`2`), Piggy Pass, Event, Shop tuần (`2.500G`) | Quay Banner Gacha Mùa 1 / Mùa 2 (`1 vé = 1 lượt`) | `Đã hoàn thành và đang hoạt động` |
| **Lồng Đèn May Mắn (`event_tokens`)** | Token sự kiện mùa | Chăm heo/Thu quà/Hàng xóm (`EVENT_DAILY_DROP_CAP = 30/ngày`) | Đổi Heo/Theme/Prop/Vé/Vàng sự kiện (`EventModal`) | `Đã hoàn thành và đang hoạt động` |
| **Pass XP (`pass_xp`)** | Điểm tiến trình mùa | Check-in (`20`), Daily Quest (`25`), Hàng xóm (`8`), Nựng (`2`, cap `20/ngày`), Lai (`15`), Weekly Quests (`420/tuần`) | Mở khóa 25 bậc `Piggy Pass` (`100 Pass XP/bậc`) | `Đã hoàn thành và đang hoạt động` |

---

## 2. Bảng Số Liệu Kinh Tế Heo theo 7 Bậc Độ Hiếm (`server/src/seed.ts`, `shared/retention.ts`, `shared/cosmetics.ts`, `shared/hatchery.ts`)

| Độ hiếm | Số loài | Giá mua Shop (G) | Giá bán cơ bản `seed.ts` (G) | Cân nặng Trưởng thành (kg) | Tăng trưởng (`RARITY_GROWTH_SECONDS` / `seed.ts`) | Quà Cảm Ơn (`G/giờ`, Adult) | Phí Ổ Ấp (`BREED_NEST_FEE_GOLD`) | Phí Mượn Hàng Xóm (`NEIGHBOR_BORROW_FEE`) | Cooldown Lai tạo (`RARITY_BREED_COOLDOWN`) | Thời gian Ấp trứng (`RARITY_INCUBATION`) | Gem mở HeoDex lần đầu / Bonus lai hiếm |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Common** | 4 | `100–140` | `65–92` | `40–65` | `120s` (2p) | `12` | `50G` | `100G` | `45s` | `8s` | `+3G` / `+0` |
| **Uncommon** | 4 | `160–180` *(2 loài)* | `80–350` | `70–105` | `240s` (4p) | `16` | `100G` | `125G` | `90s` | `20s` | `+4G` / `+0` |
| **Rare** | 6 | N/A | `320–420` | `110–160` | `165–185s` *(seed)* / `420s` | `20` | `150G` | `150G` | `3 phút` | `2 phút` | `+6G` / `+3` |
| **Epic** | 20 | N/A | `680–920` | `175–250` | `220–240s` *(seed)* / `900s` | `32` | `350G` | `220G` | `8 phút` | `20 phút` | `+12G` / `+6` |
| **Legendary** | 12 | N/A | `1.600–2.100` | `270–380` | `280–300s` *(seed)* / `1800s` | `45` | `600G` | `300G` | `15 phút` | `45 phút` | `+25G` / `+12` |
| **Mythic** | 10 | N/A | `1.700–3.100` | `420–580` | `2700s` (45p) | `62` | `850G` | `420G` | `20 phút` | `75 phút` | `+35G` / `+20` |
| **Celestial** | 10 | N/A | `1.900–4.600` | `650–900` | `3600s` (60p) | `85` | `1.200G` | `550G` | `30 phút` | `120 phút` | `+50G` / `+35` |

> **Công thức giá bán thực tế (`computePigSellPriceGold`):**  
> `round(baseSellPriceGold * weightRatio[0.85..1.2] * stageMultiplier[0.6/0.9/1.25] * rarityFactor)` với `rarityFactor = 1 + ((RARITY_SELL_PRICE_MULTIPLIER - 1) * 0.25)`:
> - Common `1.0x`, Uncommon `1.0625x`, Rare `1.15x`, Epic `1.30x`, Legendary `1.55x`, Mythic `1.875x`, Celestial `2.375x`.
> - Ví dụ 1 bé Celestial trưởng thành (`baseSell = 4.600G`, `1.25x` adult, `2.375x` rarityFactor, `1.0x` cân nặng trung bình) bán được tới **`~13.656 Vàng`** (so với phí ấp `1.200G + 400G` thuốc = **`+12.000G` lãi ròng mỗi lần lai Celestial**!).

---

## 3. Giá Vật phẩm, Thức ăn & Chi phí Chăm sóc (`shared/items.ts`)

| Vật phẩm | Giá mua | Tác dụng thực tế | Ghi chú kinh tế |
| :--- | :---: | :--- | :--- |
| `food_basic` (Cám Heo Thơm) | `20G` | +35 No, +6 Vui, +8% Lớn, +10 XP, +5G Hũ Heo Đất | Chi phí rất rẻ, lại nhận miễn phí từ Cà Rốt/Bắp & nhiệm vụ |
| `food_deluxe` (Tiệc Trái Cây) | `65G` | +75 No, +20 Vui, +22% Lớn, +22 XP, +5G Hũ Heo Đất | Giúp ép Common/Rare lớn nhanh để bán quay vòng |
| `soap_bubble` (Sữa Tắm Bọt Hồng) | `15G` | +60 Sạch, +12 Vui, hồi một phần cân nặng, +10 XP, +5G Hũ | Gần như không gây áp lực chi tiêu |
| `soap_herbal` (Tắm Thảo Dược) | `45G` | +100 Sạch, +25 Vui, hồi 100% cân nặng, +18 XP, +5G Hũ | Rẻ so với giá trị hồi cân nặng cho heo Celestial |
| `potion_growth` (Thần Dược Tăng Trọng) | `180G` | +50% Lớn, +25 No, +12 Vui, +30 XP | Nếu dùng `2` bình (`360G`) ép 1 bé Celestial lớn tức thì (tiết kiệm 60 phút) để bán lãi `~12.000G`, lợi nhuận cực cao |
| `catalyst_mutation` (Thuốc Đột Biến) | `400G` | Mở khóa 19 công thức hiếm + nâng tỷ lệ trúng công thức `72% → 92%` | Sink trung–cao cấp hợp lý nhất ở giai đoạn săn giống mới |

---

## 4. Kinh tế Nông trại Đa lĩnh vực (Z3 Crop, Z4 Aqua, Z5 Sanctuary) & Hoạt động

### 4.1. Zone 3 – Trồng trọt (`shared/crops.ts`) & Zone 4 – Thủy sản (`shared/aqua.ts`)

| Hệ thống | Tên giống | Phí giống (G) | Thời gian lớn (Tưới/Ăn `-25%`) | Thu hoạch Vàng | Lãi ròng / chu kỳ | Thưởng thêm |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Z3 Crop** | Cà Rốt | `15G` | `45s` (`33.75s`) | `28G` | **`+13G`** | `+10 XP`, `1x Cám` |
| **Z3 Crop** | Bắp Vàng | `35G` | `120s` (`90s`) | `62G` | **`+27G`** | `+20 XP`, `2x Cám` |
| **Z3 Crop** | Dâu Tây | `85G` | `300s` (`225s`) | `145G` | **`+60G`** | `+38 XP`, `1x Tiệc Trái Cây` |
| **Z3 Crop** | Táo Vàng | `180G` | `600s` (`450s`) | `310G` | **`+130G`** | `+70 XP`, `2x Tiệc Trái Cây` |
| **Z4 Aqua** | Cá Koi Vàng | `25G` | `60s` (`45s`) | `48G` | **`+23G`** | `+14 XP`, `1x Bọt Hồng` |
| **Z4 Aqua** | Tôm Hồ Sen | `60G` | `180s` (`135s`) | `110G` | **`+50G`** | `+28 XP`, `2x Bọt Hồng` |
| **Z4 Aqua** | Cá Chép Ngọc | `140G` | `360s` (`270s`) | `245G` | **`+105G`** | `+52 XP`, `1x Tắm Thảo Dược` |
| **Z4 Aqua** | Trai Ngọc | `280G` | `720s` (`540s`) | `490G` | **`+210G`** | `+95 XP`, `1x Thần Dược (giá 180G)` |

*Wave 219 (Uncommitted):* Heo Quản Gia tăng thêm `+20%` Vàng thu hoạch Crop/Aqua/Táo Vàng. Lưu ý: Z3/Z4 trả thẳng Vàng + Vật phẩm, **không có rủi ro mất mùa và gần như lãi 100% ở mọi chu kỳ**.

### 4.2. Zone 5 – Thánh Địa (`shared/sanctuary.ts`, thu mỗi 4 giờ)
- `Blossom Garden` (`>= Epic`): `45G + 15 XP`
- `Enchanted Meadow` (`>= Legendary`): `90G + 25 XP`
- `Moonstone Sanctuary` (`>= Mythic`): `160G + 40 XP`
- `Celestial Realm` (`Celestial`): `280G + 60 XP + 1 Gem`
- Full 4 bục: **`575G + 140 XP + 1 Gem / 4 giờ`** (`~3.450G + 6 Gems/ngày` nếu thu tối đa 6 lần).

### 4.3. Chi phí Mở rộng & Nâng cấp (Major Gold Sinks)

| Hạng mục Sink | Chi tiết giá từng bậc | Tổng chi phí tối đa (Vàng) |
| :--- | :--- | :---: |
| **Mở rộng Chuồng** (`8 → 20` chỗ) | `400` (`8→10`) → `900` (`10→12`) → `1.800` (`12→14`) → `3.200` (`14→16`) → `5.500` (`16→20`) | **`11.800G`** |
| **Máng Ăn Tiện Nghi** (Lv.1→5) | `600 → 1.200 → 2.400 → 4.500` | **`8.700G`** |
| **Bồn Tắm Thảo Mộc** (Lv.1→5) | `600 → 1.200 → 2.400 → 4.500` | **`8.700G`** |
| **Ổ Ấp Cổ Thụ** (Lv.1→5) | `600 → 1.200 → 2.400 → 4.500` | **`8.700G`** |
| **Mở rộng Z3 Crop (ô 5 & 6)** | `350` + `900` | **`1.250G`** |
| **Mở rộng Z4 Aqua (hồ 3 & 4)** | `450` + `1.100` | **`1.550G`** |
| **Tạo Guild** | Phí lập hội | **`500G`** |
| **Toàn bộ Cosmetics mua được bằng Vàng** | `2` Themes (`2.800 + 4.500 = 7.300`) + `3` Props (`900 + 1.400 + 2.200 = 4.500`) + `2` Acc (`450 + 650 = 1.100`) | **`12.900G`** |
| **TỔNG GOLD SINK CỐ ĐỊNH TOÀN GAME** | Cộng tất cả nâng cấp vĩnh viễn + cosmetic Vàng | **`54.100G`** *(chưa tính góp Guild & Vé Gacha `2.500G/tuần`)* |

---

## 5. Nguồn Thu Thưởng & Gói Nạp

- **Phần thưởng Nhiệm vụ & Giữ chân:**
  - *Onboarding (12 bước):* `1.140G + 35 Gems + 2 Vé Gacha + vật phẩm`.
  - *Daily Quests (5 NV + 2 Rương):* `580G + 20 Gems + 180 XP/ngày`.
  - *Check-in 7 ngày/chu kỳ:* `820G + 40 Gems + vật phẩm + 1 heo hiếm (hoặc +20 Gems)`.
  - *Weekly Bounty (3 mốc):* `880G + 61 Gems + 120 XP/tuần`.
  - *Achievements (12 mốc):* `4.450G + 151 Gems`.
  - *Gem Perks (`shared/gemPerks.ts`):* Daily Share `+10 Gems + 50G/ngày`; Lai hiếm tối đa `+100 Gems/ngày`; Mời bạn `25 Gems` (tối đa `20` lượt = `500 Gems`).
- **Gói Nạp Sandbox (`shared/cosmetics.ts`, `shared/payments.ts`, `shared/liveops.ts`):**
  - `Starter Pack`: `29.000đ` (`150 Gems + 500G + 2 Cosmetic + 5 Food Deluxe + 3 Catalyst`).
  - `Gem Packs` (`StoreModal`): `19k` (`95G`), `49k` (`260G`), `99k` (`560G`), `199k` (`1.200G`). (`payments.ts` cũng định nghĩa `gems_120` 25k, `gems_350` 69k, `gems_800` 149k — hơi lệch 2 bảng với `StoreModal`!).
  - `Heo Quản Gia Vĩnh Viễn`: `49.000đ` / `$1.99` / `290 Gems`.
  - `Helper Pass (30 ngày)`: `49.000đ` / `280 Gems`.
  - `Piggy Pass VIP (28 ngày)`: `79.000đ` / `420 Gems`.

---

## 6. Đánh giá Nguy cơ Lạm phát, Tích trữ & Mất Cân bằng

1. **Nguy cơ Lạm phát Vàng Cực Mạnh ở Mid–Late Game (`HIGH`):**
   - Tổng toàn bộ nâng cấp & đồ trang trí cố định dùng Vàng chỉ tốn **`~54.100G`**. Trong khi đó, chỉ cần nuôi 10–15 heo Epic/Legendary/Mythic/Celestial:
     - Quà Cảm Ơn thu động đạt **`400–1.000+ G/giờ`** (`~5.000–12.000G/ngày`).
     - Bán 1 bé Celestial trưởng thành lời **`~12.000G`** (`~13.656G` giá bán trừ `1.600G` phí lai + thuốc), tức **chỉ cần bán 4 con Celestial đã dư mua toàn bộ nâng cấp cố định cả game**.
   - Sink lặp lại hàng tuần chỉ có `Vé Gacha 2.500G/tuần` và `Góp Guild (tối đa 2.000G/lần)`, quá nhỏ so với lượng Vàng sinh ra. Hệ quả: người chơi ngày 10+ sẽ bị **thừa Vàng vô nghĩa**.
2. **Bội thực Kim Cương F2P (`MEDIUM-HIGH`):**
   - Một người chơi tích cực có thể kiếm miễn phí: `66` loài HeoDex (~`1.000+ Gems` một lần) + `100 Gems/ngày` từ lai hiếm + `10 Gems/ngày` từ Share + `20 Gems/ngày` từ Daily Quest + `40 Gems/tuần` Checkin + `61 Gems/tuần` Bounty + `~110 Gems/28d` Pass Free + `1 Gem/4h` Celestial Sanctuary.
   - Tổng thu F2P dễ đạt **`60–130 Gems/ngày`** nếu tích cực lai hiếm! Với mức thu này, người chơi F2P mua được `Quản Gia Vĩnh Viễn (290 Gems)`, `Helper Pass (280 Gems)` và `Pass VIP (420 Gems)` chỉ sau **5–10 ngày chơi** mà không cần nạp tiền thật.
3. **Bất nhất giữa 2 bảng Gói Kim Cương (`LOW-MEDIUM`):**
   - `shared/cosmetics.ts` (`GEM_PACKS` dùng bởi `StoreModal`) bán `95 / 260 / 560 / 1200 Gems` giá `19k / 49k / 99k / 199k`, trong khi `shared/payments.ts` (`PAYMENT_PRODUCTS`) lại bán `120 / 350 / 800 Gems` giá `25k / 69k / 149k`. Cần thống nhất 1 bảng giá duy nhất trước khi mở cổng thanh toán thật.
4. **Lỗ hổng Quảng cáo Quản Gia ở bản `c23285d` (`ĐÃ SỬA Ở WAVE 219`):**
   - Tại `c23285d`, người chơi xem QC miễn phí `15 phút` là được hưởng toàn bộ buff Heo Quản Gia (`+25%` tốc lớn, `-30%` cooldown) để đem heo đi lai liên tục, làm mất giá trị gói trả phí `290 Gems / 49.000đ`. Wave 219 (Uncommitted) đã vô hiệu hóa route xem QC Quản Gia (`HTTP 410`) và chuyển sang **dùng thử 3 ngày 1 lần duy nhất**, đồng thời buff thêm `+15%` ra giống hiếm & `+20%` thu hoạch Crop/Aqua.
5. **Không có cơ chế tiêu hao / rủi ro kinh tế (Zero Risk Economy):**
   - Không có heo ốm chết, không có sâu bệnh cây trồng, không có thuế/phí bảo trì trang trại, Trai Ngọc (`280G`) còn đẻ thẳng `Thần Dược Tăng Trọng` (`180G`) cộng thêm `+210G` tiền mặt (= `+390G` giá trị mỗi `9–12` phút). Kinh tế chỉ có dòng chảy 1 chiều đi lên.
