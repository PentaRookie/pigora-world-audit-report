# PIGORA WORLD — CREATURE SYSTEM 3.0: DANH TÍNH CÁ THỂ & BỘ SƯU TẬP (`IDENTITY & COLLECTION` — HỆ THỐNG F)

**Mã nhiệm vụ:** `CREATURE-001` — Hệ thống F (`Creature Identity & Collection`)  
**Kiểm chứng UI trực quan:** [`proto_04_creature_profile_ui.png`](proto_04_creature_profile_ui.png)  
**Chế độ:** `READ-ONLY / DESIGN & PROTOTYPE VALIDATED`

---

## 1. Cấu trúc Lưu trữ Danh tính Độc nhất (`CreatureIdentity` — Đủ 11 Trường Bắt buộc)

Mỗi cá thể sinh ra được cấp một UUID bất biến (`Creature ID`). Ngay cả khi **hai cá thể có 10/10 bộ phận ngoại hình giống hệt nhau**, chúng vẫn có **ID, Phả hệ, Huyết tộc %, Kỹ năng, Lịch sử và Tên gọi riêng biệt**.

```json
{
  "creatureId": "CR-006",
  "name": "Thanh Thiên Long Mẫu 2.2",
  "parentIds": ["CR-001", "CR-002"],
  "generation": 1,
  "bodyParts": {
    "head": "head_dragon", "ears": "ears_rabbit", "eyes": "eyes_light",
    "snout": "snout_pig", "body": "body_dragon", "coat": "coat_white",
    "legs": "legs_rabbit", "tail": "tail_dragon", "horns": "horns_crown",
    "special": "spec_angel_wings"
  },
  "bloodlines": { "Fire": 60, "Dragon": 40 },
  "skills": [
    { "skillId": "fireball", "level": 1 },
    { "skillId": "shield", "level": 1 }
  ],
  "ivScore": 84,
  "unlockedForms": ["base", "dragon_form", "infinity_form"],
  "activeForm": "base",
  "equippedSkin": "skin_pirate",
  "ownedSkins": ["none", "skin_pirate"],
  "rarity": "Legendary",
  "createdAt": "2026-12-18T05:00:00Z",
  "historyLog": [
    "Nở từ Trứng Thế hệ 1 (CR-001 × CR-002)",
    "Đạt Bond Lv.5",
    "Mở khóa Dragon Form bằng Dragon Scale"
  ],
  "achievements": ["first_hybrid_gen1", "form_awakener"]
}
```

### Bảng 11 Trường Dữ liệu Bắt buộc & Tác dụng
1. **`Creature ID`:** Khóa chính độc nhất toàn hệ thống (không trùng lặp dù giống ngoại hình).
2. **`Parent IDs`:** Mảng `[parentA_Id, parentB_Id]` (tổ phụ đầu tiên `[null, null]`) để dựng **Cây Phả Hệ đa đời**.
3. **`Generation`:** Thế hệ (`Gen 0`, `Gen 1`, `Gen 2`...) tự động tăng `max(Gen_A, Gen_B) + 1`.
4. **`10 Body Parts`:** Lưu `10` ID bộ phận gốc dùng cho Assembler 3D.
5. **`Bloodline Composition`:** Bản đồ `%` tối đa `3` huyết tộc (`sum = 100%`).
6. **`Skills`:** Danh sách kỹ năng đã mở & cấp độ (`Lv.1–Lv.5`) của riêng cá thể đó.
7. **`IV / Chỉ số Phát triển`:** Chỉ số bẩm sinh (`ivScore`) + `Bond Level` (tùy chọn khóa gọn bằng huy hiệu, không bắt người chơi đọc bảng số dài).
8. **`Form Unlocks`:** Danh sách Form đã thức tỉnh (`unlockedForms`) + `activeForm`.
9. **`Equipped Skin` & `Owned Skins`:** Skin đang mặc trên cá thể đó.
10. **`Creation Date` (`createdAt`):** Dấu thời gian sinh nhật cá thể.
11. **`Rarity Classification`:** Xếp hạng sưu tầm (`Common → Celestial`).

---

## 2. Thiết kế Giao diện `Creature Profile` & `Collection Book` (Mục 7)

*(Đã dựng thực tế bản thử nghiệm tại `proto_04_creature_profile_ui.png`)*:

```mermaid
flowchart LR
  P["Creature Profile (Chi Tiết 1 Cá Thể)"]
  P --> VP["Cửa Sổ 3D Xoay 360° + Tên + Rarity + Nút Đổi Form / Skin"]
  P --> BL["Thanh Phân Bổ Huyết Tộc (%)"]
  P --> BP["Lưới 10 Huy Hiệu Body Parts (Gọn, Có Rarity Bộ Phận)"]
  P --> SK["Bảng Kỹ Năng (Lv.1-5) + IV/Bond + Lịch Sử / Thành Tích"]
  P --> TR["Tab Phả Hệ (Cây Bố Mẹ -> Ông Bà)"]
  CB["Collection Book (Sổ Sưu Tập Toàn Tài Khoản)"] -->|"Bộ lọc Huyết tộc / Bộ phận / Rarity"| P
```

- **Quy tắc Tối giản cho Mobile Portrait (`390×844`):**
  - Mặc định chia thành **3 Tab nhỏ gọn** bên dưới khung 3D: `[Hồ Sơ & Gen]` (10 bộ phận + Bloodline %), `[Kỹ Năng & Form/Skin]` (chuyển Form/Skin tức thì), `[Phả Hệ & Thành Tích]` (lịch sử cá nhân).
  - **Collection Book** tách làm **2 tầng**: (1) Sưu tập **Kho Bộ Phận Đã Khám Phá** (VD: đã mở `32/44` Body Parts, `8/8` Bloodlines) và (2) **Tủ Cá Thể Độc Nhất** (nơi lưu kỷ niệm các bé tự lai được kèm bộ lọc theo Huyết tộc, Thế hệ, Form).
