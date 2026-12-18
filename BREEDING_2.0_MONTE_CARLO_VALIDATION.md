# PIGORA WORLD — BREEDING-002: KIỂM CHỨNG MONTE CARLO (`1.000`, `10.000`, `100.000` LƯỢT)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ F  
**Mã nguồn tái lập:** [`sim/run_breeding_002_sim.mjs`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/run_breeding_002_sim.mjs)  
**Cấu hình đầu vào:** [`genetics_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/genetics_config.json), [`pity_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/pity_config.json), [`economy_config.json`](file:///c:/Users/Admin/Downloads/SOURCE/SoucePigFarmGame/docs/game_audit/breeding_002/sim/config/economy_config.json)  
**Lệnh chạy kiểm chứng:**
```bash
node docs/game_audit/breeding_002/sim/run_breeding_002_sim.mjs
```
*(Kết quả xuất toàn bộ ra `docs/game_audit/breeding_002/sim/output/sim_results.json` — exit code `0`)*

---

## 1. Điều tra Pháp y Con số `15.22%` trong `BREEDING-001` (Giới hạn `15.00%`)

Nhiệm vụ yêu cầu xác minh xem con số **`IV SS = 15.22%`** tại `N = 10.000` (so với trần lý thuyết `15.00%`) ở `BREEDING_2.0_SIMULATION_REPORT.md` là **(a) Sai số lấy mẫu**, **(b) Lỗi mô hình**, hay **(c) Lỗi triển khai công thức**.

### 1.1. Kết luận Thống kê (Với từng kịch bản đơn lẻ)
- Với xác suất lý thuyết $p = 0.15$ và cỡ mẫu $n = 10.000$:
  - **Sai số chuẩn (Standard Error):** $SE = \sqrt{\frac{0.15 \times 0.85}{10.000}} = 0.003571$ (**`0.357%`**).
  - **Khoảng tin cậy `95%`:** $[14.30\%, 15.70\%]$.
  - **Kiểm định `z`:** $z = \frac{0.1522 - 0.1500}{0.003571} = +0.616$ (`|z| < 1.96`, $p \approx 0.538$).
- **Kết luận về công thức trần `SS <= 15%`:** Con số `15.22%` **KHÔNG phải lỗi công thức** (chỉ lệch `+0.22%` = `+0.616 SE`, hoàn toàn nằm trong dao động lấy mẫu nhị thức tự nhiên!).

### 1.2. Phát hiện Lỗi Kỹ thuật Thực nghiệm trong `BREEDING-001` (**Shared-Seed Artifact**)
Tuy nhiên, khi kiểm tra sâu vì sao cả **3 kịch bản khác nhau (`CASE03`, `CASE04`, `CASE05B`) trong `BREEDING-001` lại ra trùng khít cùng một con số `15.22%` (`1522/10000`)**, kết quả điều tra xác nhận **một lỗi phương pháp triển khai mô phỏng trong `simulate_breeding_2_0.mjs`**:
- Script cũ truyền **cùng một seed `202610000`** cho mọi scenario `10K`, và mỗi vòng lặp `i` rút đúng 3 số `rng()` (`species`, `gene`, `iv`), nên biến cố `IV` ở mọi scenario đều nhận **cùng một chuỗi số ngẫu nhiên thứ `3i`**! Do `norm[4] = 0.15` nằm ở cuối mảng CDF, mọi giá trị `r >= 0.85` rơi vào `SS` ở cả 3 kịch bản đều là **cùng một tập 1.522 chỉ số `i` giống hệt nhau**!

### 1.3. Kết quả Chạy lại Với Seed Độc lập Từng Kịch bản (`BREEDING-002`)
Sau khi sửa lỗi dùng **seed riêng biệt (`2003002`, `2004002`, `2005002`)**:

| Kịch bản (`N = 10.000`) | Seed Độc lập | Số lần `SS` | Thực nghiệm `%` | Trần Lý thuyết | `95%` Wilson CI | `z`-score | Kết luận |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`CASE03` (`avg=3.8, boost=0.25`)** | `2003002` | `1.508` | **`15.08%`** | `15.00%` | `[14.392%, 15.795%]` | `+0.224` | Đạt (trong `95%` CI) |
| **`CASE04` (`avg=4.0, boost=0.25`)** | `2004002` | `1.493` | **`14.93%`** | `15.00%` | `[14.245%, 15.642%]` | `-0.196` | Đạt (trong `95%` CI) |
| **`CASE05B` (`avg=4.0, boost=0.20`)** | `2005002` | `1.506` | **`15.06%`** | `15.00%` | `[14.372%, 15.774%]` | `+0.168` | Đạt (trong `95%` CI) |

---

## 2. Kết quả Kiểm chứng Đa quy mô (`1.000` / `10.000` / `100.000` Lượt)

### 2.1. Phân ly Mendel Lưỡng bội (`DRG/none × DRG/none` → Lý thuyết `25% DD / 50% Dn / 25% nn`)

| Quy mô (`N`) | Seed | Thực nghiệm (`DD / Dn / nn`) | Sai lệch `DD` | `95%` Wilson CI của `DD` | `z`-score `DD` | Kiểm định $\chi^2$ (`df=2`, ngưỡng `<5.99`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.000`** | `1001001` | `25.00% / 50.20% / 24.80%` | `0.00%` | `[22.415%, 27.776%]` | `0.000` | `0.0240` *(Pass)* |
| **`10.000`** | `1001002` | `24.30% / 49.94% / 25.76%` | `-0.70%` | `[23.469%, 25.150%]` | `-1.617` | `4.2776` *(Pass)* |
| **`100.000`** | `1001003` | `24.84% / 50.03% / 25.13%` | **`-0.16%`** | `[24.574%, 25.110%]` | `-1.161` | `1.6769` *(Pass)* |

### 2.2. Kiểm chứng Trần `IV SS = 15.00%` (`CASE03`: `C 0.01% / B 1.08% / A 21.57% / S 62.33% / SS 15.00%`)

| Quy mô (`N`) | Seed | Số mẫu (`C / B / A / S / SS`) | Thực nghiệm `SS` | Sai số chuẩn (`SE`) | `95%` Wilson CI (`SS`) | `z`-score | $\chi^2$ (`df=4`, ngưỡng `<9.49`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.000`** | `2003001` | `0 / 13 / 217 / 628 / 142` | **`14.200%`** | `±1.129%` | `[12.173%, 16.501%]` | `-0.708` | `0.9745` *(Pass)* |
| **`10.000`** | `2003002` | `1 / 117 / 2.105 / 6.269 / 1.508` | **`15.080%`** | `±0.357%` | `[14.392%, 15.795%]` | `+0.224` | `2.2447` *(Pass)* |
| **`100.000`** | `2003003` | `6 / 1.079 / 21.583 / 62.275 / 15.057` | **`15.057%`** | **`±0.113%`** | **`[14.837%, 15.280%]`** | `+0.505` | **`0.7740`** *(Pass)* |

---

## 3. Tóm tắt Kiểm định Tái lập
1. Khi tăng cỡ mẫu từ `1.000 → 100.000`, sai số chuẩn giảm đúng theo quy luật $1/\sqrt{N}$ (`1.129% → 0.357% → 0.113%`), mọi chỉ số thực nghiệm đều nằm gọn trong khoảng tin cậy `95%` và vượt qua kiểm định Chi-square ($\chi^2 < \chi^2_{0.05}$).
2. Toàn bộ mã nguồn (`sim/run_breeding_002_sim.mjs`), 3 file cấu hình JSON, random seeds cố định và kết quả xuất `sim_results.json` đã được lưu công khai trong thư mục `docs/game_audit/breeding_002/sim/` để kiểm toán lại bất kỳ lúc nào.
