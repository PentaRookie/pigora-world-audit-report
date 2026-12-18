# PIGORA WORLD — BREEDING-002: KIỂM ĐỊNH CƠ CHẾ SOFT PITY (`SOFT PITY AUDIT`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ C  
**Cấu hình & Số liệu thực nghiệm:** [`sim/config/pity_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/pity_config.json) → `sim_results.json`

---

## 1. Phân tích & Trả lời 6 Câu hỏi Kiểm định (Mục 4)

| # | Câu hỏi Kiểm định | Kết luận Audit & Cơ sở Dữ liệu |
| :---: | :--- | :--- |
| **1** | **Pity được lưu theo tài khoản, công thức hay cặp bố mẹ?** | Bắt buộc lưu theo **Tài khoản × Mục tiêu Công thức Bí mật (`user_id, target_secret_rule_id`)** (*Per-Target-Rule*). **Cấm tuyệt đối** lưu chung toàn tài khoản (*Account-wide*), và cũng **không nên** lưu hẹp theo cặp ID cá thể cụ thể (khiến người chơi không dám đổi bố mẹ khác có IV tốt hơn). |
| **2** | **Có thể lợi dụng bằng cách đổi bố mẹ hoặc đổi công thức không?** | - **Nếu lưu Account-wide (Lỗ hổng lớn):** Thực nghiệm `10.000` lần chứng minh người chơi gian lận có thể cố tình lai trượt `4` lần bằng cặp `Common` giá **`50G`** (`4 × 50G = 200G`) để đẩy Pity từ `22% → 50.97%`, rồi mới chuyển sang ghép công thức Celestial đắt đỏ (`3.100G`). Chi phí trung bình giảm từ **`9.106G → 6.459G` (gian lận lời tới `29.07%` chi phí!)**.<br>- **Nếu lưu Per-Target-Rule:** Chỉ những lượt thử hợp lệ thỏa mãn ít nhất **khung điều kiện của công thức Secret mục tiêu** mới tích lũy `misses` cho riêng `target_secret_rule_id` đó → **triệt tiêu `100%` hành vi đổi sang Common để tích Pity**. |
| **3** | **Khi thành công thì reset như thế nào?** | Reset **`misses = 0` chỉ cho đúng `target_secret_rule_id` vừa khám phá thành công** (và khóa vĩnh viễn Pity cho công thức đó vì nó đã chuyển sang trạng thái **"Công thức đã khám phá"**). Các công thức bí mật khác của tài khoản không bị ảnh hưởng. |
| **4** | **Khi đổi công thức thì Pity được giữ hay mất?** | Với mô hình **Per-Target-Rule**: giữ nguyên tiến trình `misses` đã tích cho công thức A trong DB (`user_secret_pity`), người chơi chuyển sang thử công thức B thì tích lũy riêng cho B — **không mất oan công sức** và **không truyền chéo sang B**. |
| **5** | **Người chơi có thể nhìn thấy tiến trình Pity không?** | **KHÔNG hiện thanh số % hay bộ đếm kiểu máy quay Gacha** (làm mất cảm giác khám phá thế giới sinh vật). Thay vào đó chỉ hiển thị **3 mức Cộng Hưởng Định Tính** bằng ánh sáng trên Phôi Trứng:<br>- *Chưa cộng hưởng* (`0–1` lần)<br>- *Đang tích tụ linh khí* (`2–3` lần)<br>- *Cộng hưởng rực sáng* (`>= 4` lần, báo hiệu rất gần). |
| **6** | **Soft Pity có làm mất cảm giác khám phá công thức bí mật không?** | - Nếu dùng **Hard-Pity (`100%` sau đúng `N` lần)** hoặc **`+10%` tuyến tính cộng thẳng tới gần `100%`**: **CÓ**, vì biến khám phá thành đếm đủ số lượt là chắc chắn ra.<br>- Nếu dùng **Asymptotic Soft-Pity tiệm cận** (`P_cap = 65% < 100%`): **KHÔNG**, vì người chơi vẫn cần **tự suy luận đúng Tag/Vật phẩm để kích hoạt Rule**, kết quả không bao giờ chắc chắn `100%` máy móc, nhưng vẫn chặn được chuỗi xui 50–100 lần. |

---

## 2. Phân tách 4 Loại Lai tạo Trong Phạm vi Pity

| Phân loại | Có áp dụng Soft Pity không? | Lý do thiết kế |
| :--- | :---: | :--- |
| **1. Công thức Bí mật Chưa Khám Phá** *(Undiscovered Secret Recipes)* | **CÓ (Per-Target-Rule Asymptotic)** | Giảm ma sát ở giai đoạn khám phá sinh vật mới (`avgTries = 2.938`), tắt vĩnh viễn sau khi đã mở khóa HeoDex lần đầu. |
| **2. Công thức Đã Biết** *(60 `SEED_RECIPES` / Secret đã mở)* | **KHÔNG** *(Giữ `72%` / `92%` + `catalyst_mutation`)* | Người chơi đã có `Target Catalyst` / `catalyst_mutation` (`92%–99%`) để chủ động tăng tỷ lệ; không cần Pity trùng lặp. |
| **3. Đột biến Gen & `Shiny`** *(Element/Bloodline/`s`/Passive)* | **KHÔNG** | Đột biến và `Shiny` là phần thưởng hiếm của di truyền tự nhiên và chọn lọc nhiều đời (`Chain 3`, `Chain 5`); nếu có Pity thì `Shiny` và `IV SS` sẽ lạm phát mất giá trị. |
| **4. Lai tạo Thông thường / Fallback** | **KHÔNG** | Dữ liệu rơi về bố/mẹ theo `FALLBACK_HIGHER_RARITY_CHANCE_BY_GAP` (`shared/retention.ts`) chạy ổn định không cần Pity. |

---

## 3. So sánh 4 Phương án & Kết quả Kiểm chứng (`N = 10.000` Khám phá)

Công thức **Asymptotic Soft-Pity** cải tiến từ `BREEDING-001` (bỏ trần `72%` tuyến tính, dùng đường cong tiệm cận mượt luôn nằm dưới `65%`):
$$P_k = P_{\text{cap}} - (P_{\text{cap}} - P_0) \cdot e^{-\lambda \cdot k},\quad \text{với } P_0 = 0.22,\; P_{\text{cap}} = 0.65,\; \lambda = 0.28$$

| Phương án | Cơ chế | Số lần TB (`10K`) | `%` trong `≤5` lần | `%` trong `≤8` lần | Vẫn không ép `100%`? | Rủi ro Exploit |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **1. Không Pity (`P=22%` cố định)** | Hình học thuần | `4.545` | `71.1%` | `86.3%` *(~1.7% quá 16 lần!)* | Có | Không |
| **2. Hard Pity (`100%` ở lần 5)** | Cố định số lượt | `3.15` | `100%` | `100%` | **KHÔNG** *(Cảm giác máy quay)* | Có nếu Account-wide |
| **3. Account-wide Soft Pity** | Dùng chung tài khoản | ~`2.9` *(nếu chơi thật)* | ~`91%` | ~`99%` | Có | **CAO — Tiết kiệm `29.07%` vàng bằng spam Common `50G`** |
| **4. Per-Target-Rule Asymptotic *(Khuyến nghị)*** | Riêng từng công thức Secret, chỉ bật khi chưa khám phá | **`2.938`** (`max = 16`) | **`91.61%`** | **`99.31%`** (`>10`: `0.15%`) | **CÓ (`P <= 65%`)** | **KHÔNG (0% exploit đổi Common)** |

**Khuyến nghị cuối cùng cho Nhiệm vụ C:** Chuyển từ Soft-Pity tuyến tính sang **Phương án 4 — Per-Target-Rule Asymptotic (`P_0=22%, P_cap=65%, λ=0.28`)**, **chỉ áp dụng cho Công thức Bí mật chưa mở khóa**, ẩn thanh số chi tiết và chỉ hiển thị mức sáng Cộng Hưởng trên UI.
