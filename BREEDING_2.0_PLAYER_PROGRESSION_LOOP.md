# PIGORA WORLD — BREEDING-002: VÒNG ĐỜI GIÁ TRỊ CÁ THỂ (`PLAYER PROGRESSION LOOP`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ E (`Giá trị lâu dài của từng cá thể sau khi lai tạo`)  
**Chế độ:** `READ-ONLY` *(Không sửa code/DB/gameplay production)*

---

## 1. Sơ đồ Vòng đời 8 Giai đoạn của Một Cá thể Heo

```mermaid
flowchart LR
  S1["1. Sinh ra (Gen 4 Locus + IV + Personality)"] --> S2["2. Nuôi dưỡng Chuồng (Food/Spa -> Bond Lv.1-10)"]
  S2 --> S3["3. Huấn luyện (Training Camp / Zone 1-2)"]
  S3 --> S4["4. Học Kỹ năng (Class Skill + Compound Trait)"]
  S4 --> S5["5. Trang bị Vật phẩm (Gear / Charm gắn Bond)"]
  S5 --> S6["6. Tham gia Dungeon & Boss Event (Zone 3-6)"]
  S6 --> S7["7. Thu thập Vật liệu Đặc biệt (Dragon Scale, Tinh thể...)"]
  S7 --> S8["8. Lai tạo Thế hệ Tiếp theo (Truyền Gen & Huyết thống)"]
  S8 -->|"Tạo thế hệ F2/F3 mạnh hơn"| S1
```

---

## 2. Chi tiết Vòng đời 8 Bước & Giá trị Sử dụng Lâu dài

| Giai đoạn | Hoạt động cụ thể của người chơi | Tạo ra Giá trị Gì cho Cá thể? | Vì sao khiến người chơi MUỐN GIỮ lại thay vì bán? |
| :--- | :--- | :--- | :--- |
| **1. Sinh ra từ lai tạo** | Nở trứng tại `HatcheryModal`, kiểm tra 4 Locus + `IV` (`C–SS`) + `Variant Shiny`. | Xác định **tiềm năng nền độc nhất**: cá thể *Hidden Carrier (`Ss`, `DRG/none`, `FIRE/ICE`)* dù là `Common` vẫn là tài sản gen quý giá. | Mất đi không dễ tìm lại cùng tổ hợp gen + `IV`. |
| **2. Nuôi dưỡng & Tăng trưởng** | Cho ăn, tắm, nựng (`Zone 2`), dùng nông sản Z3/Z4; tăng trưởng `Baby → Teen → Adult` và tích **`Bond Lv.1 → Lv.10`**. | `Bond` tăng trực tiếp **chỉ số thực chiến (`+2%` mỗi cấp, max `+20%`)** + mở khóa tương tác/câu thoại riêng và **`Heart Lock`** bảo vệ. | Một chú heo `Bond Lv.10` được nuôi từ nhỏ mạnh hơn con mới bắt cùng loài và mang kỷ niệm gắn bó. |
| **3. Huấn luyện (`Training`)** | Đưa cá thể trưởng thành vào rèn thể lực (tiêu tốn Gold/nông sản Z3 như `carrot`/`corn` → **tạo Gold Sink & Crop Sink**). | Nâng **Cấp Sao / Tinh Thông (`1★ → 5★`)** hoặc **tối ưu hóa chỉ số chiến đấu thứ cấp** (`ATK / DEF / SPD`), đặc biệt giúp `Common/Rare` bù khoảng cách chỉ số nền. | Công sức huấn luyện gắn vào chính **ID cá thể đó**; bán đi là mất toàn bộ tiến trình. |
| **4. Học Kỹ năng & Thức tỉnh** | Mở khóa kỹ năng bản mệnh loài + kích hoạt `Inherited Passive` từ Gen + **`Compound Trait`** (`SOLAR_DRAGON_RESONANCE`, `THERMAL_SHOCK`). | Tạo vai trò chiến thuật độc lập với Rarity (VD `heo_nong_dan` học chiêu *Kháng Choáng Toàn Đội*, `heo_matcha` học *Thanh Tẩy Độc*). | Cùng 1 loài nhưng con học được `Compound Trait` / `Passive` phù hợp đội hình có giá trị chiến thuật không thể thay thế. |
| **5. Trang bị Vật phẩm** | Gắn Charm / Bùa hộ mệnh / Trang bị nông trại & Dungeon (tối đa `1–2` ô gọn gàng). | Cộng thêm hiệu ứng đặc thù (VD *Mảnh Hổ Phách* tăng Giáp Tank, *Lông Phượng* tăng Hồi phục), có thể tháo lắp linh hoạt khi đổi đội hình. | Biến cá thể thành "tướng" hoàn chỉnh sẵn sàng chinh chiến. |
| **6. Tham gia Dungeon & Boss Event** | Xếp đội hình 4 heo (gồm **Chế độ Tự Do** và **Chế độ Chiến thuật `Cost Cap 14–16`**) + `2` slot **`Farm Assist`** hậu cần. | Thử thách Boss theo nguyên tố/Gia tộc (`Dragon Dungeon`, `Frozen Cavern`, `Celestial Trial`). | Buộc người chơi giữ **nhiều đội hình đa dạng** (Common/Rare cho `Cost Cap` & `Farm Assist`; Mythic/Celestial cho Raid Tự Do). |
| **7. Thu thập Vật liệu Đặc biệt** | Thắng Boss rơi *Dragon Scale*, *Dragon Heart*, *Phoenix Feather*, *Target Catalyst* (kèm `Dungeon Key` & `Stack Cap`). | Cung cấp vật liệu không thể mua bằng tiền mặt để **nâng cấp trang bị, chế tạo Catalyst và mở công thức Bí mật**. | Tạo động lực trực tiếp cho Combat/Dungeon thay vì chỉ ngồi click thu vàng trong chuồng. |
| **8. Lai tạo Thế hệ Tiếp theo** | Lấy chính cá thể đã tôi luyện (có `Bond` cao, `Passive` quý, `Bloodline` hiếm) làm Bố/Mẹ truyền cho F2/F3 hoặc đưa vào **Sổ Lai Ké (`Stud Registry`)**. | `Bond Lv.5+` cộng nhẹ `+3–5%` giữ tính cách tốt; cá thể có Gen hiếm có thể **đẻ ra nhiều lứa con mang alen quý** suốt vòng đời dài mà không bị tiêu hủy! | Bố/mẹ gen đẹp là **"cỗ máy di truyền lâu dài"** và mang lại thu nhập chia sẻ từ `Stud Registry`. |

---

## 3. Chứng minh 5 Trụ cột Chống "Độc Tôn Độ Hiếm"

1. **Heo `Common` vẫn có giá trị sử dụng suốt game:**
   - Là **Lò Rèn Gen (`Gene Forge`)** nhanh nhất game (`cooldown 45s`, `ấp 8s`) để đúc IV `S/SS` + cất giữ alen lặn (`DRG/none`, `FIRE/ICE`).
   - Đóng vai trò **chi phí siêu thấp (`1–2 Cost`)** bắt buộc trong Đấu trường `Cost Cap 14–16` và chiếm trọn **`2` slot `Farm Assist`** hậu cần nông trại (`Common/Uncommon/Rare` only).
   - Trạng thái `Neutral` kết hợp với `Recessive Element` cho phép tùy biến hệ linh hoạt theo Thức ăn Zone 3.
2. **Heo Hiếm (`Legendary / Mythic / Celestial`) có cơ chế riêng chứ không chỉ to máu hơn:**
   - Sở hữu bộ kỹ năng đa mục tiêu, **đổi hình thái (`Form Shift`: Thanh Long V5.2, Thái Cực Âm–Dương)**, và **Compound Traits** yêu cầu huyết thống cao cấp (`SOLAR_DRAGON_RESONANCE`).
   - Độ chênh lệch chỉ số nền với Common bị nén hợp lý (`1.35x–1.55x`), nên `Celestial` **vẫn cần `Common/Rare` hỗ trợ kỹ năng/Cost** thay vì một mình cân cả map.
3. **Cá thể có Gen tốt (`SS` / `Carrier` / `Compound`):** Giá trị vượt trội trong lai tạo (`Chain 1` vs `Chain 5` chứng minh mất `93.71%` gen quý nếu không giữ đúng cá thể).
4. **Cá thể có Kỹ năng tốt (`Passive` phù hợp vai trò):** Định đoạt khả năng vượt Boss khắc hệ / khống chế.
5. **Cá thể có Ngoại hình Đặc biệt (`Shiny` `ss` / `Ss` ẩn):** Giá trị trưng bày tại `Zone 5 Collection Sanctuary`, mở thành tựu `Variant Gallery`, và là nguồn gen lặn quý hiếm cho cộng đồng qua `Stud Registry`.
