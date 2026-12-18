# PIGORA WORLD — CREATURE SYSTEM 3.0: HỆ THỐNG BIẾN ĐỔI HÌNH THÁI (`FORM TRANSFORMATION` — HỆ THỐNG D)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống D (`Form Transformation`)  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE VALIDATED`

---

## 1. Triết lý & Nguyên tắc Cốt lõi

Khác với tiến hóa một chiều xóa mất dạng cũ, **Form Transformation** cho phép một cá thể thức tỉnh các **hình thái sức mạnh cao hơn** khi hội tụ đủ điều kiện **Huyết tộc + Ngoại hình + Vật phẩm / Nhiệm vụ**:
1. **Không làm mất đặc điểm di truyền gốc (`bodyParts`, `bloodlines`, `generation`).**
2. **Giữ nguyên `creatureId`** (không tạo cá thể mới để thay thế cá thể cũ).
3. **Chuyển đổi tự do 2 chiều (`Base Form ↔ Dragon Form ↔ Infinity Form`)** cả trong chuồng nuôi (ví dụ hiệu ứng tuần hoàn 8s giống Thanh Long V5.2) lẫn trong Combat.
4. **Phân biệt dứt khoát với Skin Cosmetics:** Form là **sự tiến hóa/biến hình sức mạnh có gameplay**, không bán bằng tiền mặt trong Cash Shop.

---

## 2. Cơ chế Mở khóa, Lưu trữ Trạng thái & Chuyển đổi

```mermaid
flowchart LR
  BASE["Hình Thái Gốc (creatureId CR-006: 10 Body Parts + Gen)"]
  REQ1{"Dragon >= 30% + Dragon Part + Dragon Scale + Trial?"}
  DRG["Dragon Form (Nạp GLB V5.2 hoặc Dragon Apex Mesh + Animation DragonSoar)"]
  REQ2{"Dragon >= 30% + Light >= 25% + Dragon+Angel Parts + Infinity Quest?"}
  INF["Infinity Form (Hòa quyện Long - Thiên Sứ + Hào quang Vô Cực)"]

  BASE -->|"Đạt điều kiện D1 -> Mở khóa vĩnh viễn trên CR-006"| DRG
  DRG -->|"Chuyển đổi qua lại (0 mất dữ liệu)"| BASE
  BASE -->|"Đạt điều kiện I1 -> Mở khóa"| INF
  INF -->|"Chuyển đổi tự do"| BASE
```

### 2.1. Schema Lưu trữ Trạng thái Biến đổi
Trên đối tượng `CreatureIdentity` (đã chứng minh trong `creature_engine.mjs`):
```json
{
  "creatureId": "CR-006",
  "unlockedForms": ["base", "dragon_form", "infinity_form"],
  "activeForm": "infinity_form",
  "formLoadoutPolicy": {
    "inBarnMode": "cycle_every_8s",
    "inCombatMode": "activate_on_ultimate_or_start"
  }
}
```

### 2.2. Bảng Tham chiếu Định hướng Form *(Ví dụ thiết kế, không khóa cứng công thức)*
| Form | Điều kiện định hướng | Hiệu ứng & Animation | Cách hiển thị 3D |
| :--- | :--- | :--- | :--- |
| **`Base Form`** | Mặc định lúc nở | Hoạt ảnh chuồng cute chuẩn | Ghép trực tiếp 10 Modular Body Parts của cá thể |
| **`Dragon Form`** | Có Huyết tộc `Dragon >= 30%` + Ít nhất 1–2 bộ phận Rồng + Vật phẩm *Dragon Scale* | Animation bay lượn **`DragonSoar`** + Hào quang vảy rồng + Gầm Long Ấn | Chuyển sang **Form Override GLB** chất lượng cao (đã chứng minh nạp trực tiếp `/models/heo_hoang_kim_thanh_long_dragon_form.glb` trong `proto_03`) |
| **`Infinity Form`** | Kết hợp **`Dragon + Light (Angel)`** + Đủ vật phẩm Boss + Nhiệm vụ Đặc biệt | Vòng Hào Quang Vô Cực xoay + Cánh Thiên Sứ bùng sáng + Đòn đánh đa hệ | **Additive Form Overlay** giữ nguyên bộ phận lai gốc của cá thể nhưng nâng cấp hào quang, cánh và VFX |
| *Tương lai (`Phoenix`, `Abyss`...)* | Bổ sung entry mới trong `Form Registry` | Bộ VFX & Skill Form mới | Chỉ cần thêm rule mới vào `Asset Registry`, không viết lại code nhân vật |

---

## 3. Bảng Phân biệt Cứng: `Form Transformation` vs `Skin Cosmetics`

| Tiêu chí | `Form Transformation` (Hệ thống D) | `Skin Cosmetics` (Hệ thống E) |
| :--- | :--- | :--- |
| **Nguồn gốc** | Thành tựu **Gameplay** (Huyết tộc + Vật phẩm Boss + Nhiệm vụ) | **Thương mại / Sự kiện / Thành tựu** (Shop, Pass, Event) |
| **Ảnh hưởng Chiến đấu** | **Có** (Mở khóa hiệu ứng Form / Biến đổi kỹ năng theo vai trò) | **KHÔNG (`0%` Pay-to-Win)** — thuần túy thẩm mỹ |
| **Ảnh hưởng Gen & Phả hệ** | Bảo toàn 100% Gen gốc để tiếp tục lai tạo đời sau | Bảo toàn 100% Gen gốc; đời con **không thừa hưởng Skin mua** |
| **Cơ chế lưu trữ** | `unlockedForms[]`, `activeForm` gắn vĩnh viễn theo cá thể đó | `ownedSkins[]` (thuộc tài khoản/tủ đồ), `equippedSkin` gắn lên cá thể |
| **Ví dụ** | `Dragon Form`, `Infinity Form` | `Skin Hải Tặc`, `Skin Giáng Sinh`, `Skin Phù Thủy` |
