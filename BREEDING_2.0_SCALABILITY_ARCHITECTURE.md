# PIGORA WORLD — BREEDING-002: KIẾN TRÚC & KHẢ NĂNG MỞ RỘNG (`SCALABILITY ARCHITECTURE`)

**Nhiệm vụ:** `BREEDING-002` — Nhiệm vụ G (`Mở rộng 66 → 100 → 200 → 500 → 1.000+ loài & Tương thích Hiện tại`)  
**Chế độ:** `READ-ONLY` *(Đề xuất kiến trúc tương lai, không chỉnh sửa code/DB hiện hữu)*

---

## 1. Phân tích Giới hạn Mở rộng Theo Quy mô (`66 → 1.000+ Loài`)

Hiện tại `server/src/simulation.ts:L316-364` đang duyệt cặp `(parent_a_species_id, parent_b_species_id)` trên bảng SQLite `breeding_recipes` (`60` dòng cho `66` loài). Nếu tiếp tục giữ thiết kế **"mọi loài mới đều viết cặp cứng hoặc code riêng"**:
- Ở **`100` loài**: cần ~`120–150` dòng công thức cứng; UI lọc `BreedingModal` / `HeoDexModal` bắt đầu chậm nếu quét mảng tuyến tính.
- Ở **`200` loài**: bảng cặp cứng phình `350–500` dòng; cây gia phả trở nên rối rắm, nhiều loài trùng nhánh hoặc bị bỏ quên.
- Ở **`500–1.000+` loài**: Số cặp bố mẹ khả dĩ đạt $\binom{1000}{2} = 499.500$ cặp! Bảng cặp cứng hoàn toàn sụp đổ về công sức thiết kế thủ công (`O(N^2)`), còn nếu viết `if/else` cho từng loài mới trong `simulation.ts` hay `sculptedPig3d.ts` thì codebase sẽ không thể bảo trì.

**Nguyên tắc Giải pháp:** Chuyển từ **Code-Hardcoded Pair Matrix ($O(N^2)$)** sang **Data-Driven Tag & Registry Engine ($O(R_{\text{active}})$)** — nơi **thêm loài thứ `1.000` chỉ là thêm `1` object JSON dữ liệu**, không đụng `1` dòng code nghiệp vụ.

---

## 2. Sơ đồ Kiến trúc Đề xuất & Tương thích Ngược (`Zero-Breakage`)

```mermaid
flowchart TD
  REG["Data-Driven Registries (JSON/DB Read-only Config)"]
  SP["Species Registry (66 -> 1000+ loai: Tags, Loci mac dinh, Visual GLB/SVG)"]
  GN["Gene Registry (4 Loci: Element, Bloodline, Passive, Coat + Compound Rules)"]
  IT["Item & Boss Drop Registry (Catalyst, Gen Lock, Dragon Scale -> Data Hooks)"]
  BM["Layer 1: Legacy 60 Pairs Matrix (SEED_RECIPES giu nguyen 100%)"]
  RE["Layer 2: Inverted-Index Tag Rule Engine (Clan/Bloodline/Elem/Item Rules)"]

  API["POST /api/game/pigs/breed (Compatibility Facade)"]
  DB1["Existing SQLite: user_pigs, breeding_recipes, user_eggs (Giu nguyen)"]
  DB2["Shadow Tables (De xuat): user_pig_genetics, user_secret_pity, sanctuary_vault"]

  REG --> SP
  REG --> GN
  REG --> IT
  API --> BM
  API --> RE
  SP --> RE
  GN --> RE
  IT --> RE
  API --> DB1
  API --> DB2
```

---

## 3. Đánh giá 7 Thành phần Mở rộng Cốt lõi (Nhiệm vụ G)

| # | Thành phần | Thiết kế Hiện tại | Kiến trúc Mở rộng `1.000+` Loài | Khả năng Mở rộng (`O`) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`Species Registry`** | Nằm rải rác ở `server/src/seed.ts` + mảng chuỗi cứng trong `client/src/game/sculptedPig3d.ts` (`127` tham chiếu theo ID). | Tách thành bảng dữ liệu chuẩn hóa: `id, rarity, clan, baseElement, visualConfig, assetPackId, isLiveOps`. Với `GLB`/`SVG`, dùng **Modular Asset Registry** (`body + accessory/cosplay/materialTint`) thay vì `switch(speciesId)`. | **`O(1)` tra cứu Map** (`1.000+` loài dễ dàng) |
| **2** | **`Gene Registry`** | **Chưa có (`0` cột trong `user_pigs`)**. | Định nghĩa tĩnh theo **4 Locus chuẩn (`Element`, `Bloodline`, `Passive`, `Coat`)** + danh mục `AlleleSpec` & `CompoundTraitSpec`. Dù thêm `1.000` loài vẫn chỉ xoay quanh `15–25` Bloodlines & `20–30` Passives dùng chung. | **`O(1)` theo Locus** |
| **3** | **`Breeding Matrix`** | Bảng 60 dòng `breeding_recipes` chỉ khớp chính xác `(speciesA, speciesB)`. | Giữ làm **Tầng Ưu Tiên 1 (`Exact Pair Lookup`)** với Index SQLite `(parent_a, parent_b)` để chạy nguyên `60` công thức cũ. | **`O(1)` SQLite B-Tree Index** |
| **4** | **`Rule Engine`** | **Chưa có**. | Dùng **Inverted Index theo Tag (`tag -> ruleIds`)**: Khi ghép 2 con, engine chỉ lấy tập Tag của Bố/Mẹ + Vật phẩm đang gắn (`~6–10` tags) rồi giao hợp (`Set Intersection`) thay vì duyệt toàn bộ hàng trăm Rule! | **`O(k)` (`k <= 10` tags)** — chạy `< 1ms` ngay cả với `500+` Rules |
| **5** | **`Mutation Rules`** | `mutated: false` trong `simulation.ts`. | Tách hoàn toàn **Lớp 6 (Đột biến Alen)** thành hàm thuần theo `Locus`: bất kỳ loài nào từ #1 tới #1.000+ đều dùng chung 1 bộ quy tắc phân ly & đột biến. | **Không cần viết thêm code cho loài mới** |
| **6** | **`Item Effects`** | Hardcode `if (useCatalyst)` cho duy nhất `'catalyst_mutation'` (`routes/game.ts:L784`). | Chuyển thành **Effect Hooks dữ liệu hóa**: `{ itemId, effectType: 'RULE_UNLOCK' | 'GAMETE_LOCK' | 'IV_DELTA' | 'PENETRANCE_BOOST', payload }`. Thêm `50` vật phẩm mới không cần viết lại `routes/game.ts`. | **Data-Driven 100%** |
| **7** | **`Boss Reward Integration`** | Mới có `Zone 3/4/5` cơ bản (`crops`, `aqua`, `sanctuary`), chưa có Dungeon Boss. | Bảng `boss_drop_tables` ánh xạ `bossId -> rewardItemIds` trỏ thẳng sang `Item Registry`. Thiết kế mới một Boss Dungeon chỉ là thêm JSON drop + 1 Rule liên kết. | **Tách rời hoàn toàn Combat & Breeding** |

### 3.1. Ví dụ Schema Dữ liệu Khai báo (Zero Hardcoded Logic)

```json
{
  "ruleId": "SEC_SOLAR_DRAGON_01",
  "category": "secret",
  "requires": {
    "parentAnyBloodline": ["DRG"],
    "parentOtherElementOrBloodline": ["LIGHT", "LIGHT_BLOOD"],
    "itemTags": ["DRAGON_CATALYST"],
    "minAvgIv": 60
  },
  "result": {
    "speciesId": "heo_hoang_kim_thanh_long",
    "baseChance": 0.22,
    "unlockCompound": "SOLAR_DRAGON_RESONANCE"
  }
}
```
*Với cấu trúc này, mọi loài từ #67 đến #1.000+ mang thẻ `["DRG"]` đều tự động tương thích với `SEC_SOLAR_DRAGON_01` mà không cần sửa code.*

---

## 4. Kiểm định Rủi ro Tương thích Kiến trúc Hiện tại (SQLite + Node + Three.js)

Không được giả định thay thế toàn bộ hệ thống cũ là không có rủi ro. Có **4 rủi ro kỹ thuật thực tế** cần kiểm soát bằng thiết kế Shadow Schema:

1. **Tương thích SQLite Single-Node (`server/data/un-in.db`) & Dữ liệu Người chơi Cũ:**
   - *Rủi ro:* Hàng nghìn `user_pigs` hiện hữu không có bản ghi `user_pig_genetics`; sửa cột trực tiếp vào `user_pigs` có thể làm gãy các query cũ hoặc E2E tests.
   - *Giải pháp An toàn:* Dùng **bảng mở rộng song song (`user_pig_genetics`, `user_secret_pity`, `sanctuary_vault`)** với `FOREIGN KEY (pig_id) REFERENCES user_pigs(id) ON DELETE CASCADE`. Bất kỳ bé heo cũ nào chưa có dòng trong `user_pig_genetics` sẽ tự suy diễn **lười (`lazy backfill`)** về `IV: B (50)`, `Coat: S/S`, và Element mặc định theo loài.
2. **Tương thích API & Giao diện `BreedingModal.tsx` (`814` dòng):**
   - *Rủi ro:* Request `POST /api/game/pigs/breed` hiện chỉ nhận `{ pigAId, pigBId, friendPigId, useCatalyst, incubate }`.
   - *Giải pháp An toàn:* Bổ sung **các trường optional** (`techniqueId?: string`, `itemIds?: string[]`, `lockedAllele?: string`) — nếu client cũ gọi không truyền các trường mới, server chạy `100%` theo nhánh `Basic Breeding` y hệt trước đây.
3. **Ngân sách RAM/VRAM WebGL (`BENCH-40`):**
   - *Rủi ro:* Hiện tại `40` heo trong chuồng 3D đã tiêu tốn `434.73 MB` JS Heap và `~2.25M` triangles (`FULL_TEXT_REVIEW_REPORT.md`). Nếu mở rộng `200–1.000` loài mà nạp toàn bộ texture/GLB vào bộ nhớ hoặc nhét `150` heo vào chuồng 3D sẽ gây crash trình duyệt mobile!
   - *Giải pháp Bắt buộc:*
     - **Kho Lưu Trữ (`Sanctuary Vault` `150–200` slot) KHÔNG render 3D**, chỉ hiện thumbnail SVG nhẹ (còn chuồng 3D giữ trần `20–40` bé đang trưng bày).
     - Áp dụng **Lazy On-Demand Loading + KTX2/Draco + LRU Cache Disposal** (chỉ giữ mesh/texture của tối đa `40` loài đang xuất hiện trên màn hình trong VRAM).
     - `Shiny` dùng **Vertex/Rim Tint uniform nhẹ** thay vì nhân đôi số lượng mesh hay spawn hệ hạt nặng.
4. **Hiệu năng UI Bộ lọc HeoDex 2.0 ở `500–1.000+` loài:**
   - Khi vượt `150` loài, `HeoDexModal.tsx` phải chuyển sang **Virtualized Grid + Index Tìm kiếm Tiền tính toán**, tuyệt đối không render cùng lúc `1.000` SVG DOM nodes trên mobile Portrait `390×844`.
