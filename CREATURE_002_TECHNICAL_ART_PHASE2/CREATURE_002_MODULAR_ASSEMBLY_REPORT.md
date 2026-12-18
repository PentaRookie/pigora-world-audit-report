# CREATURE-002 — KIỂM ĐỊNH LẮP GHÉP & LAI TẠO 10 CẶP × 3 CON (`MODULAR ASSEMBLY` — TASK D)

**Mã nhiệm vụ:** `CREATURE-002` — Task D  
**Dữ liệu Kiểm toán:** [`prototype/data/offspring_30_test.json`](./prototype/data/offspring_30_test.json) (`10` Cặp · `30` Cá thể con · `0` Lỗi hợp lệ)  
**Trạng thái:** **`PASS`** *(Đã dựng 3D thực tế đủ 30 cá thể con + đa góc cho tổ hợp lai bắt buộc)*

---

## 1. Chứng minh Tổ hợp Bắt buộc (`OFF-01` — Task D Required Hybrid)

* **Cặp bố mẹ (`PAIR-01`):** `P_DRAGON_EMPEROR` (*Azure Dragon Sire*) × `P_ANGEL_BUNNY` (*Seraphim Bunny*, kết hợp gen *Hero Pig*).
* **Thành phần 3D thực tế của `OFF-01`:**
  * **Đầu:** `head_dragon_cute` *(Dragon Head)*
  * **Tai:** `ears_rabbit_plush` *(Rabbit Ears)*
  * **Mắt:** `eyes_light_radiant` *(Light Eyes)*
  * **Mõm:** `snout_pig_hero` *(Pig Snout)*
  * **Thân & Đuôi:** `body_pig_hero` + `tail_dragon_spade` + `horns_dragon_antler`
  * **Chân:** `legs_rabbit_paw` *(Rabbit Legs)*
  * **Đặc điểm đặc biệt:** `spec_angel_wings` *(Angel Wings)*
* **Kiểm chứng Không Che Khuất & Hài hòa Tỷ lệ:** Mõm heo gắn đúng `Snout` dưới 2 mắt Light không che tầm nhìn; tai thỏ lọt gọn giữa 2 gạc sừng rồng; đôi cánh thiên thần vươn cân đối sau vai với **`2` draw calls** sau khi merge.

![Required Hybrid Multi-Angle Proof](./prototype/renders/p2_06_required_hybrid.png)

---

## 2. Danh sách & Ảnh 3D Thực tế 10 Cặp Cha Mẹ × 3 Cá thể Con (`30` Offspring)

| Mã Cặp | Cặp Cha × Mẹ | 3 Cá thể Con Sinh ra (`offspring_30_test.json`) | Kết quả Kiểm tra Socket & Va chạm |
| :---: | :--- | :--- | :---: |
| **`PAIR-01`** | Azure Dragon Sire × Seraphim Bunny | `OFF-01` *(Required Hybrid)*, `OFF-02` *(5/9 A)*, `OFF-03` *(2/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-02`** | Hero Blush Pig × Azure Dragon Sire | `OFF-04` *(8/9 A)*, `OFF-05` *(5/9 A)*, `OFF-06` *(3/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-03`** | Hero Blush Pig × Seraphim Bunny | `OFF-07` *(7/9 A)*, `OFF-08` *(5/9 A)*, `OFF-09` *(4/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-04`** | Amber Kitsune × Hero Blush Pig | `OFF-10` *(7/9 A)*, `OFF-11` *(8/9 A)*, `OFF-12` *(5/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-05`** | Aqua Pearl Piggy × Azure Dragon Sire | `OFF-13` *(6/9 A)*, `OFF-14` *(6/9 A)*, `OFF-15` *(4/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-06`** | Meadow Ram Piggy × Seraphim Bunny | `OFF-16` *(7/9 A)*, `OFF-17` *(5/9 A)*, `OFF-18` *(3/9 A)* | **Hợp lệ 3/3** *(Conflict Shift +0.025m tai thỏ)* |
| **`PAIR-07`** | Nebula Shadow Fox × Amber Kitsune | `OFF-19` *(8/9 A)*, `OFF-20` *(8/9 A)*, `OFF-21` *(6/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-08`** | Solar Piggy × Aqua Pearl Piggy | `OFF-22` *(8/9 A)*, `OFF-23` *(6/9 A)*, `OFF-24` *(8/9 A)* | **Hợp lệ 3/3** *(Hide Dragon Dorsal under Fins)* |
| **`PAIR-09`** | Nebula Shadow Fox × Meadow Ram Piggy | `OFF-25` *(6/9 A)*, `OFF-26` *(5/9 A)*, `OFF-27` *(3/9 A)* | **Hợp lệ 3/3** |
| **`PAIR-10`** | Solar Piggy × Amber Kitsune | `OFF-28` *(4/9 A)*, `OFF-29` *(4/9 A)*, `OFF-30` *(4/9 A)* | **Hợp lệ 3/3** |

### Đợt 1: Cặp `PAIR-01 → PAIR-05` (`15` Cá thể Con 3D)
![Pairs 1 to 5 Offspring 3D](./prototype/renders/p2_07_offspring_pairs_1_5.png)

### Đợt 2: Cặp `PAIR-06 → PAIR-10` (`15` Cá thể Con 3D)
![Pairs 6 to 10 Offspring 3D](./prototype/renders/p2_08_offspring_pairs_6_10.png)
