# 08. NGHỆ THUẬT, UI/UX, ÂM THANH & HIỆU NĂNG (ART, UX, AUDIO & PERFORMANCE)

---

## 1. Phong cách Nghệ thuật, Nhân vật 3D & Bảo tồn Golden Azure Dragon

| Hạng mục | Thực tế kỹ thuật đã kiểm chứng | Trạng thái |
| :--- | :--- | :--- |
| **Phong cách tổng thể** | **Premium Cute Cartoon 3D** (*Concept A – Cozy Enchanted Farm*): màu pastel ấm áp, kiến trúc kem – gỗ thông – mái sage, vật liệu matte-clay + PBR kết hợp ánh sáng Golden-Hour 3 điểm (`hemiLight`, `sunLight` `PCFSoftShadowMap`, `rimLight`). | `Đã hoàn thành và đang hoạt động` |
| **66 Loài Heo 3D (`sculptedPig3d.ts`, `pigRenderer.ts`)** | Thân heo điêu khắc mượt + 53 trang phục/chi tiết cosplay GLB nén Draco (`client/public/models/outfits/*.glb`, tổng `8.19 MB`, tối đa `216,964 B`), 25 texture KTX2/BasisU giải mã GPU, và 66 ảnh đại diện SVG sắc nét tại `server/uploads/skins/` (làm UI card / HeoDex / Công thức). | `Đã hoàn thành và đang hoạt động` |
| **6 Bậc Độ hiếm Thị giác** | Common (đổi màu), Rare (có trang phục), Epic (trang phục + phụ kiện), Legendary (+ hào quang), Mythic (+ lấp lánh / vật thể xoay), Celestial (+ idle animation đặc biệt). | `Đã hoàn thành và đang hoạt động` *(được giữ nguyên theo quy chuẩn)* |
| **Thanh Long Hoàng Kim V5.2 – Option A Final** | File `client/public/models/heo_hoang_kim_thanh_long_dragon_form.glb` (`664,532 B` / `0.63 MiB`, Draco+WebP), giải mã qua `/draco/draco_decoder.wasm` (`192,420 B`). Giữ nguyên hình hài Heo Thanh Long trước biến hình và chạy chu kỳ biến hình Rồng 4 pha (`DragonSoar`). | `Đã hoàn thành và đang hoạt động` *(Đã khóa chuẩn Production)* |
| **Hoạt ảnh, Biểu cảm & VFX** | Có animation đi lại tuần tra, xoay đầu về phía camera khi chạm, nhún nhảy khi cho ăn/tắm/Fever, hiệu ứng hạt tim/nước/vàng/sao (`vfx.ts`, `CelebrateBurst.tsx`). Tuy nhiên heo chưa có hoạt ảnh tương tác phức tạp với nhau (đùa giỡn theo cặp) hay tự chạy tới ăn ở máng / tắm ở bồn. | `Đã hoàn thành và đang hoạt động` (cơ bản); `Chưa triển khai` (hành vi AI tương tác công trình) |
| **Môi trường 3D (`worldV4Environment.ts`)** | 24 file GLB (`19.14 MB`), cỏ hoa InstancedMesh, 9 nền trời/sáng, thời tiết (mưa, cánh hoa, tuyết). Đối chiếu với Concept A: Zone 1 & Zone 2 rất giống mẫu và giàu chi tiết; Zone 3–5 có địa hình/nhà kính/hồ/đài tế đúng bố cục nhưng thiếu trạng thái gameplay sống động gắn trực tiếp lên vật thể. | `Đã hoàn thành và đang hoạt động` |

---

## 2. Phân tích UI/UX (Desktop, Mobile Landscape & Portrait `390x844`)

### 2.1. Điểm mạnh đã đạt được
- Hỗ trợ đủ 3 kích thước kiểm thử không tràn ngang (`overflow=0px` ở 23/23 kiểm tra trong `reports/qa_l2_007_multi_viewport/multi_viewport_audit.json`): Desktop `1280x720`, Mobile Landscape `844x390`, Mobile Portrait Playable `390x844` (camera FOV tự điều chỉnh từ `42°` lên tối đa `56°` qua `computeAdaptiveCameraFov`).
- **Quick-Ready Badges** (`Stage 4 FEAT-L2-004` ở `c23285d`): Hiển thị dấu chấm/số trạng thái sẵn sàng cho Crop/Aqua/Sanctuary/Hub ngay trên HUD mà không cần mở từng modal để kiểm tra.
- **Wave 219 (Uncommitted) cải thiện UX trực tiếp:** Tối ưu `BarnStationsModal` cho Portrait kèm thanh tiến độ tiến hóa 3D (`Lv.1 → Lv.3 → Lv.5`), thêm toggle bật/tắt tên heo (`showPigNames`), nâng bảng tên Heo Quản Gia lên `512x144`, đổi tên showroom mẫu thành `GM • Gamemaster` Top 20.

### 2.2. Các Lỗi & Điểm yếu UX hiện tại (Xác minh từ ảnh thực tế của Chủ dự án & mã nguồn)
1. **Rối chữ & Quá tải nút chức năng trên HUD:** Quá nhiều badge/chữ số/cửa sổ Popover cùng lúc. Ở các màn hình hẹp Portrait, thông báo Toast Combo / Thông báo game có lúc che vùng trên của HUD (đã giảm bớt nhưng mật độ thông tin vẫn dày đặc cho người mới).
2. **Thiếu Hướng dẫn Tân thủ Tương tác (Guided Spotlight Tutorial):** Chủ dự án ghi nhận ở bản chơi thực tế rằng nhìn icon `Sinh Sản` không đoán ra ngay đó là sinh sản, nút `Bán Heo` từng dễ nhầm thành `Nhận Vàng`, và khi bấm nhận quà thiếu cảm giác hướng dẫn chỉ tay. `QuickGuideModal.tsx` mới chỉ giải quyết ở mức mở bảng đọc chữ tĩnh.
3. **Nặng thao tác Modal (`35+` Modal):** Người chơi phải liên tục chuyển qua lại giữa cửa sổ Shop, Hatchery, Breeding, Quests, Daily, Bounty, Pass, Gacha, Event, Crop, Aqua, Sanctuary, BarnStations, Hub... thay vì tương tác tự nhiên ngay trên nền 3D.
4. **Cửa sổ Trạm Chuồng ở `c23285d` chưa tối ưu Portrait & thiếu preview hình thái:** Đã được xử lý trong Working Tree Wave 219 nhưng chưa lên Production.

---

## 3. Âm thanh (`client/src/audio.ts`, `client/public/audio/manifest.json`)

- **Thực tế kiến trúc:** Wave 218 (`UX-L2-105`) đã xây dựng **Hybrid Audio Engine 2.0** hỗ trợ tải file nhạc nền (BGM) & hiệu ứng (SFX) từ `/audio/manifest.json`, đồng thời fallback về **Web Audio API procedural synth** khi thiếu file âm thanh.
- **Tình trạng hiện tại:** File `client/public/audio/manifest.json` hiện chỉ là:
  ```json
  { "bgm": {}, "sfx": {} }
  ```
  Nghĩa là **100% âm thanh đang phát ra là synth nhân tạo lập trình bằng Web Audio API**, không có file nhạc nền thu âm/sản xuất hay tiếng kêu heo/nước/tiền thật (`.mp3/.ogg`). Điều này khớp 100% với phản hồi từ playtester & Chủ dự án rằng *"âm thanh game hơi chán"*.
- **Trạng thái:** Engine tải âm thanh `Đã hoàn thành và đang hoạt động`; **Kho tài nguyên BGM & SFX thực tế = `Chưa triển khai` (`NOT IMPLEMENTED`)**.

---

## 4. Hiệu năng PC & Mobile WebGL (Số liệu đo thực tế)

### 4.1. WebGL Benchmark (`reports/phase2/2026-12-13_e2e_metrics.json`, chạy ngày 17/12/2026 trên Chrome + RTX 3070 ANGLE)

| Kịch bản | FPS TB | 1% Low FPS | Avg Draw Calls (Max) | Active Textures | Active Buffers | JS Heap (MB) | Collision / Clip |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **BENCH-1 (1 Heo)** | `60` | `59.5` | `164.1` (`166`) | `162` | `568` | `205.45` | `0 overlap / 0 clip` |
| **BENCH-10 (10 Heo)** | `60` | `59.2` | `241.8` (`245`) | `183` | `690` | `171.15` | `0 overlap / 0 clip` |
| **BENCH-20 (20 Heo)** | `58.8` | `59.5` | `251.6` (`256`) | `199` | `767` | `278.49` | `0 overlap / 0 clip` |
| **BENCH-40 (40 Heo)** | `60` | `59.5` | `252.4` (`263`) | `227` | `1108` | `434.73` | `0 overlap / 0 clip` |
| **T14 Landscape (844x390)** | `60` | `59.5` | `165` | `155` | `578` | `209.85` | — |
| **T14 Portrait (390x844)** | `59.9` | — | `122.4` | — | — | — | `0px overflow` |
| **T08 Stress (16 chu kỳ Modal)** | `60` | — | — | `texDelta=0` | `bufDelta=+4` | `heapDelta=-177.39` | `0 leak / 0 errors` |

### 4.2. Multi-Viewport Audit Mới Nhất (`reports/qa_l2_007_multi_viewport/multi_viewport_audit.json`, 17/12/2026)
- `desktop_1280x720`: `drawCalls=233`, `triangles=2,250,219`, `textures=186`, `programs=98`, `batchedSlots=0`.
- `mobile_landscape_844x390`: `drawCalls=229`, `triangles=2,266,157`, `textures=159`, `programs=55`, `pixelRatio=1.45`.
- `mobile_portrait_390x844`: `drawCalls=164`, `textures=150`, `programs=55`.

### 4.3. Cảnh báo & Khoảng trống Hiệu năng Thực tế
1. **Batching thân heo chưa bật (`batchedSlots=0`, `instancedBodies=0`):** Dù bóng tròn dưới chân heo đã dùng `InstancedMesh` (`instancedShadows = activePigRoots`), bản thân mesh thân heo và 2.25 triệu tam giác toàn cảnh vẫn chưa sử dụng `BatchedMesh`.
2. **Heap & Triangle Count còn cao:** `434.73 MB` JS Heap ở `BENCH-40` và `~2.25 triệu` triangles ở cảnh ban đầu sẽ rất nặng nếu chạy trên iPhone đời cũ (RAM 3–4GB, iOS Safari có ngưỡng kill tab WebGL nghiêm ngặt hơn desktop).
3. **Thiết bị Mobile vật lý = `UNTESTED` / `UNKNOWN`:** Mọi số liệu `60 FPS` hiện tại đều đo bằng Chrome trên PC GPU rời (`NVIDIA RTX 3070`); **chưa có bất kỳ log FPS hay Crash test nào trên iPhone Safari hay Android Chrome thật**.
