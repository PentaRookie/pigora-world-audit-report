# 06. HỆ THỐNG TƯƠNG TÁC XÃ HỘI (SOCIAL GAMEPLAY)

> Phân tách nghiêm ngặt giữa tính năng **Đã triển khai** và **Chưa triển khai (`NOT IMPLEMENTED`)** dựa trên `server/src/routes/social.ts`, `guilds.ts`, `fashion.ts`, `gemPerks.ts`, `guestbook.ts`, `community.ts` và `client/src/components/SocialModal.tsx`, `GuildModal.tsx`, `FashionShowModal.tsx`, `NeighborVisitHud.tsx`.

---

## 1. Các Tính năng Xã hội ĐÃ TRIỂN KHAI (`Đã hoàn thành và đang hoạt động`)

| Tính năng | Cơ chế thực tế & Giới hạn | Bằng chứng File / API |
| :--- | :--- | :--- |
| **Danh sách & Khám phá Hàng xóm** | Xem danh sách người chơi công khai (`GET /api/social/players`), nổi bật showroom mẫu `GM • Gamemaster` (giới hạn Top 20 heo xịn nhất ở Wave 219; ở `c23285d` là tài khoản `admin` có thể tới 60+ heo), xem nhật ký khách ghé thăm nhà mình (`GET /api/social/visitors`). | `GET /api/social/players`, `GET /api/social/visitors` |
| **Thăm Nông trại 3D (Read-only Visit)** | Nhấp vào hàng xóm để tải toàn bộ cảnh quan 3D chuồng của họ (`BarnCanvas readOnly=true` + `NeighborVisitHud`), xem tên chuồng, heo, trang trí. | `GET /api/social/farm/:userId`, `NeighborVisitHud.tsx` |
| **Tương tác Hỗ trợ & Tình Bạn 3 cấp** | Tại chuồng hàng xóm có thể: **Tặng Tim** (`10/ngày`, +20G, +5 XP, +3 điểm tình bạn), **Cho Ăn hộ** (`5/ngày`, +30G, +8 XP, +4 điểm), **Tắm hộ** (`5/ngày`, +30G, +8 XP, +4 điểm); giới hạn tối đa `2` lần giúp/hàng xóm/ngày (`shared/retention.ts`).<br>3 cấp Tình Bạn (`FRIENDSHIP_TIERS`):<br>• `0–14đ`: Hàng Xóm Mới (`+0%`)<br>• `15–49đ`: Bạn Thân (`+5%` đột biến khi Lai Ké, `-10%` cooldown)<br>• `>=50đ`: Tri Kỷ Nông Trại (`+10%` đột biến, `-20%` cooldown). | `POST /api/social/farm/:userId/interact`, bảng `neighbor_interactions` |
| **Lai Ké (Mượn Giống Hàng Xóm)** | Chọn 1 bé heo Trưởng Thành của hàng xóm (kể cả tại chuồng của `GM • Gamemaster`) để lai với heo của mình qua `friendPigId`. Giới hạn **`3` lượt/ngày**, trả phí mượn `100–550G` tùy độ hiếm (`NEIGHBOR_BORROW_FEE_GOLD`), chủ heo nhận **30% phí chia sẻ qua Hòm Thư** (`NEIGHBOR_BORROW_OWNER_SHARE = 0.3`). | `POST /api/pigs/breed` (`friendPigId`), `server/src/mail.ts` |
| **Sổ Lưu Bút (`Guestbook`)** | Để lại lời nhắn trên nông trại của người khác và đọc lại lưu bút tại nhà mình. | `GET/POST /api/social/guestbook/:userId`, bảng `farm_guestbook` |
| **Quà Tri Kỷ (`Best Friend Gift`)** | Khi đạt ngưỡng tình bạn cao (`>=50đ`), gửi quà tri kỷ qua lại để tích lũy `Huy Hiệu Tình Bạn` (liên kết Thành tựu & Danh hiệu). | `POST /api/social/farm/:userId/send-gift`, bảng `best_friend_gifts` |
| **Thi Thời Trang Tuần (`Fashion Show`)** | Chủ đề xoay vòng theo tuần (`4` chủ đề mẫu trong `shared/fashion.ts`). Người chơi gửi 1 bé heo + phụ kiện/aura + caption; mọi người bình chọn tối đa `5 lượt/ngày` nhận `40G/lượt`. Tổng kết tuần gửi thư thưởng qua `fashion_week_settlements`. | `GET /api/fashion/current`, `POST /api/fashion/enter`, `POST /api/fashion/vote` |
| **Bình chọn Skin Showcase** | Cho phép xem và bình chọn cho các loài trong Showcase cộng đồng. | `GET /api/social/showcase`, `POST /api/social/showcase/:speciesId/vote`, bảng `skin_votes` |
| **Bang Hội (`Guilds`)** | Tạo Guild (`500G`), tối đa `20 thành viên`, 5 cấp Guild (`0 / 500 / 1.500 / 3.500 / 7.000 XP`), Bảng xếp hạng Guild Leaderboard, Đóng góp Vàng (`50–2.000G/lần`, tỷ lệ `10G = 1 Guild XP`), và Quà Tuần Guild khi tổng `weeklyXp >= 200` (thưởng `100–300G`, `5–22 Gems`, `20–75 XP`). | `server/src/routes/guilds.ts`, `shared/guilds.ts`, `GuildModal.tsx` |
| **Sự kiện Cộng đồng Toàn server (`Global Co-op`)** | Đóng góp tiến độ chung toàn server trong Sự kiện để mở khóa 3 rương mốc `25 / 100 / 300` (`+150G`, `+300G`, `+10 Gems`). | `GET /api/events/current`, `POST /api/events/global-claim` |
| **Bảng tin Trực tiếp (Live Stream Ticker)** | SSE stream phát thông báo thời gian thực khi có người chơi khác lai ra loài hiếm/mới. | `GET /api/social/live-stream`, `LiveStreamTicker.tsx` |
| **Giới thiệu bạn bè & Chia sẻ MXH** | Mã mời (`referralCode`, tối đa `20` lượt: người mời `+25 Gems + 300G`, người nhập `+15 Gems + 200G`) và nút Chia sẻ hằng ngày (`+10 Gems + 50G/ngày` cho 5 nền tảng gồm copy link — cơ chế tự xác nhận trên API). | `server/src/routes/gemPerks.ts`, `GemPerksModal.tsx` |

---

## 2. Các Tính năng Xã hội CHƯA TRIỂN KHAI (`Chưa triển khai` / `NOT IMPLEMENTED`)

| Tính năng | Tình trạng thực tế | Tác động đến Gameplay |
| :--- | :--- | :--- |
| **Kết bạn 2 chiều (Friend Requests / Online Friend List)** | `NOT IMPLEMENTED` — Hiện chỉ duyệt danh sách toàn bộ user hoặc filter đơn giản trong `SocialModal`, không có nút Gửi lời mời kết bạn, Chấp nhận/Từ chối, hay Ghim bạn thân. | Khó xây dựng nhóm bạn chơi thân cố định; điểm Tình Bạn mới chỉ tính 1 chiều theo tương tác. |
| **Chat / Nhắn tin (Global Chat, Guild Chat, DM)** | `NOT IMPLEMENTED` — Không có chat realtime hay kênh trò chuyện trong Bang hội (chỉ có Sổ Lưu Bút tĩnh). | Thành viên vào cùng một Guild xong chỉ góp Vàng im lặng rồi nhận quà, không có tương tác gắn kết. |
| **Giao dịch P2P / Chợ Đấu giá / Tặng vật phẩm** | `NOT IMPLEMENTED` — Không thể mua bán/trao đổi heo, nông sản, cá hay thuốc đột biến giữa người chơi với nhau. | Mất đi động lực kinh tế xã hội quan trọng nhất của game nuôi thú & nông trại. |
| **Co-op Thời gian thực (Real-time Multiplayer)** | `NOT IMPLEMENTED` — Khi thăm nhà hàng xóm là bản snapshot tĩnh; hai người chơi không thấy avatar của nhau di chuyển hay cùng chăm sóc một chuồng trong thời gian thực. | Cảm giác thế giới hơi "tĩnh" như game offline có leaderboard. |
| **Sự kiện Cạnh tranh Bang hội (Guild War / Guild Order / Boss)** | `NOT IMPLEMENTED` — Guild mới chỉ là nơi gom Vàng thụ động để lên cấp 5 và nhận 1 rương tuần. | Không có động lực đua top hoặc phối hợp chiến thuật giữa 20 thành viên. |
| **Báo cáo / Chặn / Kiểm duyệt nội dung (Moderation)** | `NOT IMPLEMENTED` — Guestbook, đặt tên heo, caption Fashion Show và mô tả Guild chỉ kiểm tra độ dài cơ bản, chưa có nút Report/Block hay bộ lọc từ nhạy cảm chuyên sâu. | Rủi ro vận hành cộng đồng khi mở rộng lượng người chơi thật. |
