# PIGORA WORLD — BREEDING-002: KIỂM ĐỊNH CHỊU TẢI KINH TẾ (`ECONOMY STRESS TEST`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ D  
**Cấu hình & Số liệu thực nghiệm:** [`sim/config/economy_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/economy_config.json) → `sim_results.json`  
**Chế độ:** `READ-ONLY` *(Không sửa bảng giá hoặc economy production)*

---

## 1. Dữ liệu Giá bán & Phí Lai Tạo Thực tế Từ Source Code (`Baseline`)

Trích xuất chính xác từ `server/src/seed.ts` và công thức `computePigSellPriceGold()` (`shared/retention.ts:L231-242` với `stage='adult'`, `stageMultiplier=1.25`, `weightRatio=1.0`):

| Bậc Hiếm | SL Loài | `sellPriceGold` TB (`seed.ts`) | Giá bán Thực tế `Adult` (`retention.ts`) | Phí Ổ Ấp (`BREED_NEST_FEE_GOLD`) | Lãi ròng / 1 lần bán (`Adult - Phí Ổ`) | Mục đích kinh tế hợp lý? |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `common` | `4` | `80G` | **`100G`** | `50G` | **`+50G`** | Hợp lý (làm quen tân thủ) |
| `uncommon` | `4` | `216G` | **`287G`** | `100G` | **`+187G`** | Hợp lý |
| `rare` | `6` | `363G` | **`522G`** | `150G` | **`+372G`** | Hợp lý |
| `epic` | `20` | `824G` | **`1.339G`** | `350G` | **`+989G`** | Hơi cao nếu lai hàng loạt |
| `legendary` | `12` | `1.904G` | **`3.689G`** | `600G` | **`+3.089G`** | Cao — tạo động lực cày farm |
| `mythic` | `10` | `2.490G` | **`5.836G`** | `850G` | **`+4.986G`** | **Rủi ro lạm phát mạnh** |
| `celestial` | `10` | `3.545G` *(max `4.600G`)* | **`10.524G`** *(max `13.656G`)* | `1.200G` | **`+9.324G`** *(max `12.456G`)* | **MÁY IN VÀNG NGHIÊM TRỌNG (`AUD-03`)** |

*Ghi chú:* Ngay cả một bé **Celestial vừa đẻ ở trạng thái `baby`** (`stageMultiplier = 0.6`, không cần tốn thức ăn nuôi lớn) đã bán ngay được **`~5.052G`** (lãi `+3.852G` nếu không tốn catalyst)!

---

## 2. Kết quả Stress Test 30 Ngày (6 Nhóm Người Chơi × 4 Chính sách)

### 2.1. Bảng So sánh Tích lũy Vàng 30 Ngày (`netGold30d` & `breedReturnRatio`)

| Nhóm Người Chơi (`30 ngày`) | **M1: Hiện Tại (`100%` giá bán)** | **M2: `BREEDING-001` (`65%` phẳng + Phí Gen)** | **M3: Khuyến nghị `BREEDING-002` (Bảo vệ Newbie + Quota `3`/ngày + Lũy tiến)** | **M4: Cực đoan (`0 Gold` heo lai)** |
| :--- | :---: | :---: | :---: | :---: |
| **1. Người chơi mới (`60` lần)** | `+9.510G` (`1.320x`) | `+6.917G` (**Lỗ lai `-1.183G`**, `0.737x`) | **`+7.858G`** (`0.949x` — Bảo vệ Newbie `90–100%`) | `+3.400G` (`-4.700G` lai) |
| **2. Người chơi casual (`90` lần)** | `+22.385G` (`1.382x`) | `+11.411G` (**Lỗ lai `-4.189G`**, `0.779x`) | **`+13.700G`** (`0.908x`) | `-10.750G` *(Phá sản)* |
| **3. Người chơi thường xuyên (`180` lần)** | `+161.802G` (`2.599x`) | `+60.673G` (`1.250x`) | **`+2.458G`** (`0.728x`) | `-73.600G` *(Phá sản)* |
| **4. Tối ưu hóa lai tạo (`360` lần)** | **`+932.339G`** (`4.412x`) | **`+444.917G`** (`2.051x`) | **`+61.556G`** (`1.073x` — Cân bằng) | `-336.750G` *(Phá sản)* |
| **5. Chuyên săn cá thể hiếm (`300` lần)** | **`+818.671G`** (`3.884x`) | **`+281.779G`** (`1.507x`) | **`-9.053G`** (`0.896x` — Tiêu Vàng thật cho Gen!) | `-444.400G` *(Phá sản)* |
| **6. Người chơi cũ / Nhiều sự kiện (`450` lần)** | **`+2.093.217G`** (`5.374x`) | **`+973.896G`** (`2.169x`) | **`+122.823G`** (`1.083x` — Kiểm soát sạch) | `-703.000G` *(Phá sản)* |
| **Khoảng cách `Veteran / Newbie` (`30d`)** | **`220.11x`** *(Vỡ trần)* | **`140.80x`** *(Vẫn vỡ)* | **`15.63x`** *(Giảm 14 lần!)* | Âm (`Phá sản`) |

### 2.2. Phản biện Trực diện Đề xuất `50–65%` & `Heritage Points` của `BREEDING-001`
Số liệu kiểm thử ở trên **bác bỏ đề xuất giảm giá phẳng `50–65%` mọi bậc hiếm (`M2`)** vì 3 lý do thực nghiệm:
1. **Là "Thuế Lũy Thoái" đánh vào Tân thủ:** Khi cắt `65%` giá bán của `common/uncommon/rare`, người mới (`-1.183G`) và casual (`-4.189G`) **bị lỗ tiền ngay khi làm nhiệm vụ lai tạo** — tạo ức chế tài chính sớm.
2. **Không chặn được lạm phát Celestial:** Ở mức `65%` (`10.524G × 65% = 6.841G` – phí `1.200G` = lãi **`+5.641G`/con**, ngay cả ở `50%` vẫn lãi **`+4.062G`/con**!), một Optimizer/Veteran vẫn ung dung in ròng **`+410.417G` đến `+912.396G` mỗi tháng** từ lai bán Celestial, gấp `7.5x–17x` toàn bộ Gold Sink `54.100G` hiện tại của game (`AUD-03`)!
3. **`Heritage Points` dễ biến thành tiền tệ vô nghĩa nếu thiếu đầu ra hữu ích:** Nếu chỉ đổi được vài món trang trí hoặc bình xúc tác, người chơi giàu sẽ tràn `Heritage Points` sau 2 tuần và tiếp tục bán heo lấy Vàng. `Heritage Points` chỉ phát huy tác dụng khi nối với **Sửa IV / Nâng Kho / Đổi Bùa Khóa Gen / Vật phẩm Tiêu hao Chiến đấu** (`M3`).

---

## 3. Giải đáp 8 Câu hỏi Kiểm định Kinh tế (Nhiệm vụ D)

| # | Câu hỏi | Kết quả Phân tích & Bằng chứng |
| :---: | :--- | :--- |
| **1** | **Gold được tạo ra từ đâu?** | (a) Quà Cảm Ơn thụ động + Vuốt ve Fever; (b) Hứng Táo minigame; (c) Nông sản `shared/crops.ts` (`~420G/ngày`), Thủy sản `shared/aqua.ts` (`~480G/ngày`), Sanctuary 4h (`~280G/lần`); (d) Bounty Tuần (`880G/tuần`); **(e) Nguồn lớn nhất: Bán heo sinh sản** (`3.689G` Leg, `5.836G` Mythic, `10.524G` Celestial). |
| **2** | **Gold tiêu hao vào hoạt động nào?** | Sink cố định toàn game chỉ `54.100G` (`AUD-03`). Sink tuần hoàn mới chỉ có Vé Gacha (`2.500G/tuần`), Phí ổ ấp (`50–1.200G`), Catalyst (`400G`), và Cống hiến Guild. Trong `BREEDING-002`: **Phí Khóa Gen (`600G`), Phí Nghi thức Boss (`1.500G`), Phí mở rộng Kho `Sanctuary Vault`**, và **Tiêu hao Rèn/Nâng cấp kỹ năng** sẽ đóng vai trò Gold Sink dài hạn. |
| **3** | **Lai tạo hàng loạt có làm lạm phát Gold không?** | **CÓ — CỰC KỲ NGHIÊM TRỌNG ở `M1` (`+2.09M G`/tháng/veteran) và `M2` (`+974K G`)** nếu không áp dụng `Daily Quota` + giảm mạnh giá bán bậc `Mythic/Celestial`. |
| **4** | **Người chơi có thể kiếm lời bằng cách bán heo lai tạo không?** | Với **`M1` (`100%`)** hoặc **`M2` (`65%`)**, ROI lai Mythic/Celestial đạt `2.05x → 5.37x` (**siêu lợi nhuận**). Với **`M3`**, sau 3 lượt bán hưởng giá hỗ trợ/ngày, các con thứ 4 trở đi chỉ nhận `30%` Vàng + `Heritage Points`, ép ROI về **`0.90x–1.08x`** (tự cung tự cấp hoặc tiêu hao nhẹ ở nhóm săn Gen hiếm `0.896x`), triệt tiêu việc nuôi heo công nghiệp để in tiền. |
| **5** | **Giá trị heo `Common → Celestial` có hợp lý không?** | Hiện tại **KHÔNG hợp lý theo đường cong**: `common` (`100G`) → `celestial` (`10.524G`) chênh **`105 lần`**, trong khi Phí Ổ Ấp chỉ tăng `24 lần` (`50G → 1.200G`). Đề xuất nén đường cong bán heo lai theo `M3` (`common 100%` đến `celestial 35%`, và tối đa `30%` khi vượt quota ngày). |
| **6** | **Vật phẩm Boss có thể bị tích trữ và làm mất giá trị không?** | **CÓ nếu rơi không giới hạn:** Người chơi cũ cày Dungeon 100 lần tích trữ *Dragon Scale* để farm/bán. Giải pháp: **(a) Giới hạn Túi đồ `Stack Cap` (VD tối đa `15` *Dragon Scale* / `10` *Bùa Khóa Gen*)** buộc tiêu dùng lưu thông; **(b) Ràng buộc `Dungeon Key` theo ngày/tuần**; **(c) Tiêu hao Boss Item ngay cả sau khi mở khóa HeoDex để rèn IV/Compound Traits**. |
| **7** | **Tài nguyên sự kiện có thể bị khai thác quá mức không?** | **CÓ** nếu 7 loài LiveOps cũ (`shared/events.ts`, `shared/liveops.ts`) cho lai vô hạn hoặc sự kiện rơi `100+` vật phẩm lai/ngày. Bắt buộc: (a) giữ **Legacy Vault trễ ≥1–2 mùa**; (b) đánh dấu cá thể từ sự kiện có **Cooldown hoặc giới hạn số lần truyền Bloodline sự kiện** (`VD: 5 lần/tuần`) hoặc tiêu tốn Xúc tác sự kiện giới hạn theo mùa. |
| **8** | **Người chơi cũ có thể tạo khoảng cách quá lớn với người mới không?** | Hiện tại khoảng cách tích lũy Vàng 30 ngày lên tới **`220.11x`** (`M1`). Khi áp dụng **`M3`** (bảo vệ tân thủ `100%` bán Common/Uncommon + giới hạn `Quota 3 con/ngày` cho việc bán + Soft-Pity giúp người mới mở Secret trong ~`2.94` lần), khoảng cách thu hẹp về **`15.63x`** — vừa giữ tự tôn công sức cày cuốc của Veteran, vừa không bỏ rơi Newbie. |

---

> **KHUYẾN NGHỊ KINH TẾ (`NHIỆM VỤ D`):** Bác bỏ mô hình cắt phẳng `50–65%` (`M2`) và mô hình cấm bán (`M4`); kiến nghị chuyển sang **Kịch bản `M3` (Bảo vệ `Common/Uncommon 100%` + Quota `3` lần bán/ngày + Trần lũy tiến `Mythic/Celestial 35–38%` + Phí Khóa Gen/Boss + Đổi dư thừa sang `Heritage Points` có ích)**.
