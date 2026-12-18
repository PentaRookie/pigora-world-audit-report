# CREATURE-002 — BENCHMARK HIỆU NĂNG & RUNTIME MERGE (`PERFORMANCE BENCHMARK` — TASK F)

**Mã nhiệm vụ:** `CREATURE-002` — Task F  
**Dữ liệu Raw JSON:** [`prototype/data/benchmark_results.json`](./prototype/data/benchmark_results.json)  
**Trạng thái:** **`CONDITIONAL PASS`** *(Chứng minh giảm **`84.8%–88.8%`** Draw Calls & giữ **`60 FPS`** trên Desktop/Mobile 4× CPU; cần test thêm trên smartphone Mali/Adreno thật trước production)*

---

## 1. Kiến trúc Tối ưu Đã Triển khai & Kiểm chứng Thực tế

Trong `prototype/src/engine.mjs`, chế độ **`OPTIMIZED`** kết hợp đồng thời **5 kỹ thuật thật** thay vì tắt animation:
1. **`SkinnedMesh` Runtime Geometry Merge (`BufferGeometryUtils.mergeGeometries`):** Gộp toàn bộ `8–9` bộ phận da/đầu/tai/mõm/chân/đuôi/sừng/cánh của cùng một cá thể thành **`1` `MergedCoatSkinnedMesh` duy nhất** (remap `skinIndex` khớp 27 xương chuẩn) + `1` `MergedEyeSkinnedMesh`.
2. **Shared PBR Material & Texture Cache:** Chia sẻ chung `7` file PNG texture cho toàn bộ `40` cá thể thay vì nhân bản texture mỗi con.
3. **2-Tier LOD (`LOD0` < `9.0m` vs `LOD1` >= `9.0m`):** Các cá thể ở xa tự động nạp bản `LOD1` giảm `~45%–55%` số đa giác mà mắt thường gần như không phân biệt được.
4. **Frustum Culling:** Bật `frustumCulled = true` trên mọi mesh đã merge và tắt `castShadow` cho cá thể ở xa (`> 9.5m` khi số lượng `> 20`).
5. **Distance-Tiered Animation Throttling:** Vẫn giữ **`100%` cá thể đều đang chạy animation** (`< 8.5m` cập nhật `60Hz`; `8.5–15m` cập nhật `30Hz`; `> 15m` cập nhật `15Hz`).

---

## 2. Thiết bị Kiểm thử & Giới hạn Phép đo (Báo cáo Trung thực)

* **Máy kiểm thử thật:** `Intel Core i5-14400F` · `15.8 GB RAM` · GPU `NVIDIA GeForce RTX 3070 (Direct3D11 ANGLE)` · Chrome Headless (`Three.js 0.187.0`).
* **Cấu hình giả lập Mobile:** Viewport `390×844` (`DPR = 2`) + CDP `Emulation.setCPUThrottlingRate(4)` (*lưu ý trung thực: giả lập nghẽn CPU `4×` và mật độ điểm ảnh cao, nhưng rasterizer phần cứng vẫn dùng GPU RTX 3070*).
* **Cấu hình Tham chiếu GPU Yếu (`SwiftShader CPU Rasterizer`):** Chạy `count = 10 & 40` ở `390×844 DPR 2` hoàn toàn bằng CPU software renderer để lộ giới hạn khi không có GPU rời.
* **Giới hạn chưa đo:** Chưa chạy benchmark trực tiếp trên điện thoại Android/iOS thực tế (chip Snapdragon/MediaTek Mali hoặc Apple A-series).

---

## 3. Số liệu Benchmark Thật (`1` / `10` / `20` / `40` Cá thể Đang Chạy Animation)

### A. Desktop Profile (`1280×720`, `DPR=1`, Full CPU)

| Số Cá thể | Chế độ | Avg FPS (`Min`) | Draw Calls | Triangles | Anim Update (`ms`) | JS Heap (`MB`) | Load / Build (`ms`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1`** | `UNMERGED` | `60.0` (`57.8`) | `16` | `6,326` | `0.079` | `63.22` | `259.1 / 2.9` |
| **`1`** | `OPTIMIZED` | `59.9` (`57.8`) | **`5`** (`-68.8%`) | `5,414` | `0.120` | `51.77` | `294.7 / 3.3` |
| **`10`** | `UNMERGED` | `60.0` (`59.2`) | `162` | `75,382` | `0.163` | `48.77` | `251.7 / 7.7` |
| **`10`** | `OPTIMIZED` | `59.9` (`49.0`) | **`34`** (`-79.0%`) | `66,262` | `0.400` | `59.93` | `258.9 / 9.7` |
| **`20`** | `UNMERGED` | `60.0` (`59.2`) | `322` | `150,382` | `0.280` | `51.73` | `273.0 / 10.9` |
| **`20`** | `OPTIMIZED` | `60.0` (`45.9`) | **`64`** (`-80.1%`) | `107,254` | `0.537` | `69.82` | `262.3 / 14.3` |
| **`40`** | `UNMERGED` | `60.0` (`58.8`) | `652` | `300,534` | `0.684` | `57.21` | `259.0 / 16.4` |
| **`40`** | `OPTIMIZED` | **`60.0`** (`46.3`) | **`99`** (**`-84.8%`**) | **`138,306`** (**`-54.0%`**) | `0.610` | `77.98` | `263.5 / 22.1` |

### B. Mobile Viewport + `4×` CPU Throttle (`390×844`, `DPR=2`)

| Số Cá thể | Chế độ | Avg FPS (`Min`) | Draw Calls | Triangles | Anim Update (`ms`) | JS Heap (`MB`) | Load / Build (`ms`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1`** | `UNMERGED` | `59.9` (`33.3`) | `15` | `6,134` | `0.094` | `51.05` | `878.1 / 10.7` |
| **`1`** | `OPTIMIZED` | `59.9` (`32.5`) | **`5`** | `5,414` | `0.140` | `55.30` | `891.4 / 12.7` |
| **`10`** | `UNMERGED` | `60.0` (`41.7`) | `130` | `60,402` | `0.416` | `58.82` | `1033.5 / 32.5` |
| **`10`** | `OPTIMIZED` | `60.0` (`26.5`) | **`27`** (`-79.2%`) | `58,698` | `0.511` | `63.33` | `921.5 / 38.9` |
| **`20`** | `UNMERGED` | `59.9` (`53.5`) | `241` | `112,558` | `0.719` | `24.93` | `861.5 / 46.6` |
| **`20`** | `OPTIMIZED` | `60.0` (`57.5`) | **`46`** (`-80.9%`) | `83,390` | `0.556` | `32.48` | `858.1 / 57.9` |
| **`40`** | `UNMERGED` | `60.0` (`58.1`) | `480` | `222,914` | `1.367` | `33.62` | `861.4 / 71.4` |
| **`40`** | `OPTIMIZED` | **`59.9`** (`57.5`) | **`54`** (**`-88.8%`**) | **`89,882`** (**`-59.7%`**) | **`0.836`** (`-38.8%`) | `43.21` | `906.2 / 103.2` |

*(Ghi chú JS Heap: `OPTIMIZED n=40` cao hơn `~10–20 MB` do giữ bản buffer hình học gộp riêng mỗi cá thể + `geom.clone()` cho conflict rules; hoàn toàn nằm rất sâu dưới mức `434.73 MB` của `BENCH-40` hiện tại).*

### C. Stress Tham chiếu GPU Cực Yếu (`SwiftShader CPU Rasterizer`, `390×844 DPR=2`)

| Số Cá thể | Chế độ | Avg FPS | Frame Time (`ms`) | Draw Calls | Triangles | Chênh lệch Thực tế |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`10`** | `UNMERGED` | `15.4` | `64.76` | `130` | `60,402` | Baseline CPU rasterizer |
| **`10`** | `OPTIMIZED` | `15.8` | `63.27` | **`27`** | `58,698` | Fillrate trên CPU chiếm đa số khung hình ở 10 con |
| **`40`** | `UNMERGED` | `10.0` | `99.93` | `480` | `222,914` | Nghẽn nặng cả vertex lẫn draw call |
| **`40`** | `OPTIMIZED` | **`12.6`** | **`79.48`** | **`54`** | **`89,882`** | **Nhanh hơn `+26%`**, giảm `88.8%` draw calls & `59.7%` triangles |

---

## 4. Ảnh Đối chiếu Trực tiếp Benchmark `40` Cá thể (Chất lượng Giữ Nguyên, Draw Calls Giảm `84.8%`)

### Chế độ `OPTIMIZED` (`40` Cá thể = `99` Draw Calls · `138,306` Tris · `60 FPS`)
![40 Creatures Optimized Benchmark](./prototype/renders/p2_09_benchmark_40_optimized.png)

### Chế độ `UNMERGED` (`40` Cá thể = `652` Draw Calls · `300,534` Tris · `60 FPS`)
![40 Creatures Unmerged Benchmark](./prototype/renders/p2_10_benchmark_40_unmerged.png)
