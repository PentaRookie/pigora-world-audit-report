# CREATURE-002 Technical Art Phase 2 — Standalone Prototype Guide

Thư mục này chứa toàn bộ mã nguồn, tài sản 3D Pure-Quad, bộ xương dùng chung (`PigoraQuadrupedRig_v1`), 10 animation NLA, bộ kiểm định lai tạo 10 cặp × 3 con (`30` con), và công cụ benchmark 1/10/20/40 cá thể chạy **độc lập hoàn toàn** (không chạm code production, DB hoặc server).

---

## 1. Cấu trúc Thư mục

* `scripts/build_phase2_rig_and_parts.py` — Script Blender 5.3.1 tạo 7 procedural PBR texture maps, Shared Rig 27 xương + 10 NLA clips, và 36 bộ phận × 2 LOD (`72` file `.glb` Pure-Quad, 0 cone, 0 cylinder, 0 n-gon) + `data/topology_report.json`.
* `assets/rig/pigora_quadruped_shared_rig_v1.glb` — Bộ xương chuẩn 27 xương kèm 10 AnimationClips (`Idle`, `Walk`, `Run`, `Eat`, `Sleep`, `Sit`, `Jump`, `Happy`, `Attack`, `WingFlutter`).
* `assets/parts/*_lod0.glb` & `*_lod1.glb` — Kho 72 file bộ phận modular đã gán weight đúng thứ tự 27 xương.
* `assets/textures/` — 7 file PNG PBR (`coat_detail_albedo.png`, `coat_roughness.png`, `coat_micro_normal.png`, `pattern_spots/stripes/scales/stars.png`).
* `config/part_taxonomy_registry.json` — Registry chuẩn 6 lớp (`A`→`F`) và đủ 9 trường metadata cho mỗi bộ phận.
* `src/breeding_assembler.mjs` — Sinh 10 cặp bố mẹ × 3 con (`30` con trong `data/offspring_30_test.json`) + kiểm chứng tổ hợp & xác suất đột biến.
* `src/engine.mjs` — Engine Three.js (`0.187.0`): gắn `SkeletonUtils.clone`, `SkinnedMesh` Runtime Geometry Merge (`BufferGeometryUtils.mergeGeometries`), Shared Coat Materials, 2-tier LOD, Frustum Culling, Distance-Tiered Animation Mixer & CPU-Skinned Clearance Verifier.
* `src/viewer.html` — Trình xem WebGL độc lập hỗ trợ mọi góc kiểm định (`?view=hero_turnaround`, `before_after`, `parts_showcase`, `rig_animations`, `anim_video`, `required_hybrid`, `offspring_pairs_1`, `offspring_pairs_2`, `benchmark`).
* `scripts/capture_evidence_and_benchmark.mjs` — Khởi chạy HTTP server cô lập (`127.0.0.1:4198`), chụp đủ ảnh PNG, quay video `.webm` và chạy benchmark `1 / 10 / 20 / 40` (Desktop GPU, Mobile 390×844 4× CPU throttle, SwiftShader reference).

---

## 2. Hướng dẫn Chạy Độc lập & Tái tạo Kết quả

Mở PowerShell tại thư mục gốc repo `c:\Users\Admin\Downloads\SOURCE\SoucePigFarmGame`:

```powershell
# Bước 1 (Tùy chọn nếu muốn build lại toàn bộ GLB & PBR textures từ đầu bằng Blender 5.3):
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python "docs\game_audit\CREATURE_002_TECHNICAL_ART_PHASE2\prototype\scripts\build_phase2_rig_and_parts.py"

# Bước 2: Sinh & kiểm định 10 cặp x 3 con (30 cá thể con) + kiểm tra toán tổ hợp:
node "docs\game_audit\CREATURE_002_TECHNICAL_ART_PHASE2\prototype\src\breeding_assembler.mjs"

# Bước 3: Chạy full Capture 3D PNGs + Video WebM + Animation Clearance + Benchmark 1/10/20/40:
node "docs\game_audit\CREATURE_002_TECHNICAL_ART_PHASE2\prototype\scripts\capture_evidence_and_benchmark.mjs"
```

> **Lưu ý:** Server tạm trong `capture_evidence_and_benchmark.mjs` chỉ phục vụ đọc-chỉ trên cổng `127.0.0.1:4198` trong lúc chụp/benchmark và tự động đóng ngay khi hoàn tất, không liên quan đến server production (`PID 22972`) hay Cloudflare Tunnel (`PID 9220`).
