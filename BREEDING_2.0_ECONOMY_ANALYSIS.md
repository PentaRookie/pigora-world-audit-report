# PIGORA WORLD — BREEDING-001: PHÂN TÍCH KINH TẾ, THỜI GIAN & CHỐNG LẠM PHÁT

**Mã nhiệm vụ:** `BREEDING-001`  
**Cảnh báo minh bạch (Mục 7):** Mọi con số đề xuất cho cơ chế mới (`Phí Khóa Gen`, `Phí Nghi Thức`, `Giảm % giá bán heo lai`, `Heritage Points`, `Cap tích trữ`) đều là **`[GIẢ ĐỊNH MÔ PHỎNG — CHƯA CHỐT]`**, chưa áp dụng vào game và **chờ Chủ dự án phê duyệt** tại [`BREEDING_2.0_DECISION_LOG.md`](BREEDING_2.0_DECISION_LOG.md).

---

## 1. Dữ liệu Kinh tế & Thời gian Gốc Trong Source Code (`Baseline`)

Trích xuất nguyên bản từ `shared/retention.ts`, `shared/hatchery.ts`, `shared/items.ts`, `shared/butler.ts`, `FULL_TEXT_REVIEW_REPORT.md`:

| Bậc Hiếm | Phí Ổ Ấp (`BREED_NEST_FEE_GOLD`) | Phí Mượn Hàng Xóm (`NEIGHBOR_BORROW_FEE_GOLD`) | Cooldown Lai Bố Mẹ (`RARITY_BREED_COOLDOWN_MS`) | Thời Gian Ấp (`RARITY_INCUBATION_SECONDS`) | Hệ số Bán (`RARITY_SELL_PRICE_MULTIPLIER`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `common` | `50G` | `~` | `45 giây` | `8 giây` | `1.0x` |
| `uncommon` | `100G` | `~` | `90 giây` | `20 giây` | `1.25x` |
| `rare` | `150G` | `~` | `3 phút` | `120 giây (2 phút)` | `1.6x` |
| `epic` | `350G` | Theo `shared/retention.ts` | `8 phút` | `1.200 giây (20 phút)` | `2.2x` |
| `legendary` | `600G` | *(Chủ heo nhận `30%`)* | `15 phút` | `2.700 giây (45 phút)` | `3.2x` |
| `mythic` | `850G` | Giới hạn `3 lượt/ngày` | `20 phút` | `4.500 giây (75 phút)` | `4.5x` |
| `celestial` | `1.200G` | | `30 phút` | `7.200 giây (2 giờ)` | `6.5x` (`~11–12K G` bán) |

* **Lỗ hổng Kinh tế Hiện tại (`AUD-03 CRITICAL` từ `FULL_TEXT_REVIEW_REPORT.md`):**
  - Toàn bộ Gold Sink cố định hiện tại chỉ đạt **`54.100 Vàng`** (`11.800G` mở chuồng `8→20` chỗ + `26.100G` nâng 3 trạm chuồng `Lv.1→5` + `500G` lập Guild + `12.900G` Cosmetics + linh tinh).
  - Trong khi bán **`4–5` con Celestial** (`~12.000G` lãi/con) đã vượt toàn bộ Gold Sink cả game! Nếu đưa Breeding 2.0 vào mà **giữ nguyên giá bán Vàng `100%` cho heo đẻ ra**, hệ thống lai tạo sẽ trở thành **máy in Vàng khổng lồ**.

---

## 2. Phân tích 7 Hạng mục Kinh tế & Thời gian (Mục 7)

### 2.1. Chi phí Mỗi lần Lai (`Gold + Vật phẩm`)
- **Lai Cơ bản (`Basic`):** Chỉ tốn `BREED_NEST_FEE_GOLD` (`50G–1.200G`), giúp người chơi mới dễ thử nghiệm không rào cản.
- **Lai Di truyền / Bí mật (`Genetic / Secret`) `[Giả định kịch bản cân bằng B]`:**
  - Nếu dùng **Bùa Khóa Gen (`Gen Lock Charm`)** để cố định `1` Passive hoặc `1` Gen Lặn: cộng thêm **`+600G` phí dịch vụ khóa** (`[Giả định]`) — tạo **Gold Sink lặp lại hằng ngày** cho người chơi cày Gen đỉnh cao.
  - Nếu dùng **Vật phẩm Boss** cho công thức Secret cấp Celestial: cộng thêm **`+1.500G` phí nghi thức ổn định phôi** (`[Giả định]`) + tiêu hao `1` vật phẩm Boss.

### 2.2. Nguồn Kiếm Nguyên liệu (Gắn Vào Gameplay, Không Bán Shop Thuần Túy)
1. **Zone 3 Crop (`shared/crops.ts`) & Zone 4 Aqua (`shared/aqua.ts`):** `carrot`, `corn`, `strawberry`, `golden_apple`, `koi_gold`, `lotus_shrimp`, `jade_carp`, `pearl_clam` làm nguyên liệu chế **Target Catalyst** (Xúc tác Chọn Đích) và **Thuốc Giảm Cooldown/Ấp Nhanh** — lần đầu tạo vòng tiêu thụ thật cho nông trại & thủy sản.
2. **Dungeon & Boss Rewards (`Stage 4+` `[Concept]`):** Rơi các vật dẫn cấp cao (*Dragon Scale*, *Ancient Dragon Horn*, *Dragon Heart*, *Phoenix Feather* — `[Ví dụ định hướng]`).
3. **Guild Shop & Weekly Bounty:** Cung cấp **Bùa Khóa Gen** bằng `Guild Coin + Vàng` để tăng gắn kết bang hội.
4. **Cấm bán vật phẩm Boss/Đột biến độc quyền trong Cash Shop** — giữ nguyên giá trị cày cuốc & Combat.

### 2.3. Giá trị Vật phẩm Boss Trong Hệ Sinh Thái
- **Vì sao Boss Item không bị mất giá nhanh?**
  1. Mỗi lần lai Secret/Đột biến chỉ tiêu hao **1 vật phẩm Boss**, tăng tỷ lệ ra huyết thống hiếm nhưng **không ép 100% ở lần 1** và vẫn giữ trần `IV SS <= 15%`.
  2. Boss Item không chỉ mở khóa Secret mới (1 lần), mà còn **liên tục được dùng để "ép Gen Lửa/Rồng Cổ Đại + IV cao"** cho đội hình Combat (`CASE 03`), giúp nguồn cầu Boss Item duy trì bền vững ngay cả sau khi người chơi đã full `66/66` HeoDex.

### 2.4. Thời gian Lai tạo & Chống Cơ chế Ép Đăng Nhập Liên Tục (Anti-FOMO)
- **Giữ nguyên các mốc nhanh ở tầng thấp (`8s` / `20s` / `120s` ấp; `45s` / `90s` / `3m` cooldown)** cho `common → rare`.
- **Chống FOMO (không bắt đăng nhập đúng giờ thực):**
  - Không khóa công thức theo khung giờ thực (`night`, `sunset`) hay thời tiết (`snow`); thay vào đó thời tiết chỉ cộng Soft Bonus nhẹ hoặc người chơi tự kích hoạt bằng xúc tác nông trại.
  - **Không dùng cơ chế "Hỏng trứng / Mất heo nếu không nhận kịp giờ"**: Trứng nở xong nằm an toàn vô thời hạn trong Ổ Ấp chờ người chơi mở game thu hoạch.
  - Hỗ trợ giảm thời gian ấp bằng nông sản Zone 3 (tặng thời gian chủ động cho người chơi tích cực).

### 2.5. Chi phí Khi Thất Bại (Giảm Ức Chế)
- Khi dùng **Target Catalyst** hoặc **Vật phẩm Boss** cho một công thức hợp lệ nhưng bị trượt về Fallback (rơi về bố/mẹ):
  1. Đời con Fallback **vẫn kế thừa `IV` & `Gen Lặn` từ cặp bố mẹ**, không phải "mất trắng thành rác".
  2. Tích lũy ngay **`+10%` `Soft-Pity Cộng hưởng`** cho công thức Secret đang nhắm (`BREEDING_2.0_SIMULATION_REPORT.md` — bảo đảm `99.9%` trúng trong `≤ 8` lần).
  3. **Bùa Khóa Gen** *(nếu đề xuất thông qua `BDEC-08`)* có tùy chọn **chỉ tiêu hao khi trúng đúng loài mục tiêu** hoặc **hoàn 50% mảnh bùa nếu trượt**, giảm tối đa cảm giác ức chế mất tiền oan.

### 2.6. Kiểm soát Tích trữ Vật phẩm (Anti-Hoarding)
Nếu không kiểm soát tích trữ, người chơi lâu năm có thể tích hàng trăm *Dragon Scale* hoặc `catalyst_mutation` rồi spam toàn bộ trong ngày ra mắt bản cập nhật:
- **Giới hạn Tồn Kho Vật phẩm Hiếm (`Stack Cap` `[Giả định]`):** Ví dụ tối đa `10–20` *Dragon Scale* hoặc *Bùa Khóa Gen* trong túi đồ cùng lúc (khuyến khích tiêu dùng thay vì đầu cơ); `catalyst_mutation` Shop có thể giữ giới hạn mua ưu đãi tuần hoặc không cần khóa nếu Vàng được rút tốt.
- **Thể lực / Lượt Rơi Boss Dungeon (`Daily/Weekly Boss Keys`):** Khống chế lượng vật phẩm Boss đưa vào server mỗi tuần thay vì cho auto-farm vô hạn.

### 2.7. 4 Van Kiểm soát Nguy cơ Lạm phát Giống hiếm & Tiền tệ
1. **Giảm giá bán Vàng thô của Heo sinh sản (`bred pig`) & Chuyển sang `Heritage Points` `[Giả định Kịch bản B]`:** Heo sinh sản khi thả đi nên ưu tiên thưởng **`Heritage Points` (Điểm Di Sản)** để đổi Xúc tác/Bùa Khóa Gen/Mở Kho (không in thêm Vàng vào thị trường), hoặc bán Vàng chỉ thu về **`65%` (hoặc `50%`)** so với giá gốc.
2. **Trần `IV SS <= 15%` & Cooldown Bố Mẹ (`15m–30m`):** Ngăn farm hàng loạt Celestial `IV SS` chỉ trong 1 đêm.
3. **Kho Lưu Trữ (`Sanctuary Vault` `150–200` chỗ):** Người chơi giữ các cá thể có giá trị kỷ niệm/Gen thay vì buộc phải bán tháo lấy Vàng.
4. **Hạn chế "Cửa hàng 24/7" cho Catalyst Boss:** Giữ vật phẩm đột biến gắn chặt với Dungeon & Zone 3–4.

---

## 3. So sánh 3 Kịch bản Kinh tế Định lượng (`[GIẢ ĐỊNH MÔ PHỎNG]`, `1.000` & `10.000` Lượt)

Kết quả thực nghiệm từ script `simulate_breeding_2_0.mjs` giả lập quần thể hỗn hợp (`35%` Cơ bản, `35%` Trung cấp, `20%` Catalyst Cao cấp, `10%` Boss/Secret):

| Chỉ số Kinh tế | Kịch bản A: Giữ Hiện Tại (`sellMult=1.0`, `liquidation=70%`, không Sink Gen) | Kịch bản B: Cân Bằng Khuyến Nghị (`sellMult=0.65`, `liquidation=50%`, có Phí Khóa Gen +600G / Nghi thức +1.500G) | Kịch bản C: Sink Mạnh (`sellMult=0.50`, `liquidation=45%`, phí cao hơn) |
| :--- | :---: | :---: | :---: |
| **Sink TB / 1 lượt (`1K` / `10K`)** | `635G` / `622G` | **`923G` / `922G`** | `1.266G` / `1.242G` |
| **Vàng thu về nếu bán TẤT CẢ (`1K` / `10K`)** | `2.218G` / `1.999G` | `1.314G` / `1.294G` | `991G` / `991G` |
| **Vàng in ra thực tế sau thanh lý (`1K` / `10K`)** | `1.504G` / `1.391G` | **`684G` / `645G`** | `409G` / `434G` |
| **Hệ số Bơm/Hút Vàng Thực tế (`netReturnRatioRealized`)** | **`2.369x` (`1K`) / `2.236x` (`10K`)** *(Lạm phát nặng `+124%`)* | **`0.741x` (`1K`) / `0.700x` (`10K`)** *(Hút ròng `-30%` Vàng an toàn)* | **`0.323x` (`1K`) / `0.349x` (`10K`)** *(Hút ròng `-65%`, nguy cơ thiếu Vàng mid-game)* |
| **Đánh giá Vận hành** | **Nguy hiểm:** Sau `10.000` lượt tự in thêm hơn `7.69 triệu Vàng` ròng, làm trầm trọng thêm lỗi `AUD-03`. | **Tối ưu:** Breeding 2.0 vừa giải quyết `AUD-03` vừa không làm người chơi phá sản. | Chỉ phù hợp cho giải đoạn cuối nếu thêm nhiều nguồn thưởng Vàng từ Dungeon. |

---

> **KẾT LUẬN KINH TẾ:** Trong 3 kịch bản giả định, **Kịch bản B** (`+Phí Khóa Gen/Nghi thức`, giảm giá bán Vàng heo lai xuống `65%` kết hợp Kho lưu giữ + `Heritage Points`) là phương án cân bằng nhất để dập tắt nguy cơ lạm phát `AUD-03` mà vẫn thân thiện với người chơi. Mọi thông số chính thức chờ Chủ dự án chọn tại [`BREEDING_2.0_DECISION_LOG.md`](BREEDING_2.0_DECISION_LOG.md).
