---
id: messenger-retest-1211-1500
title: Messenger retest sau khoảng lặng
enabled: true
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-11T15:00:00
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Retry kiểm tra bot Messenger sau khoảng lặng (lần Meta chặn gửi 1893063 gần nhất lúc 12:55 ngày 11/12). Làm trên Chrome của Ken (device browser — đã đăng nhập sẵn Messenger + panel Lemem, KHÔNG đăng nhập lại, KHÔNG dùng Login with Google, KHÔNG nhập mật khẩu). Gửi đúng 1 tin probe "Chào shop" vào https://www.messenger.com/t/sieuthiaishop, đợi tối đa 60 giây. Nếu KHÔNG trả lời: dừng ngay, kiểm tra console Lemem (https://panel.lemem.dev/server/d7072906-eb02-4fcc-a6e0-f88fee1df850, chỉ đọc) xem có dòng "[messenger warn] send failed" mới không, đóng tab, báo kết quả về chat Bot tele là vẫn bị chặn — KHÔNG gửi thêm tin nào, KHÔNG hẹn lại lần nữa. Nếu bot TRẢ LỜI: tiếp tục CHẬM, từng bước một, các bước chưa test xong theo thứ tự: "🎁 Prompt AI", "📖 Chú thích & Bảo hành", "🔍 Kiểm tra thanh toán", duyệt thuê sim OTP (chỉ xem dịch vụ/nhà mạng, KHÔNG thuê sim, không tạo đơn OTP); nếu bot vẫn còn trả lời sau các bước đó thì làm bước cuối cùng: mở "🛍️ Tài khoản AI", chọn danh mục ChatGPT (sản phẩm có ảnh logo), thử bấm nút "Next items" (mũi tên lật trang) của carousel sản phẩm và ghi lại nó có lật được không; dừng ngay nếu bot im lặng >60 giây ở bất kỳ bước nào; tuyệt đối không bấm "Tôi đã chuyển khoản", không bấm nút admin Paid, không chuyển tiền, không hủy đơn nào; cuối cùng kiểm tra console Lemem xem có dòng send failed mới không (ghi code/subcode nếu có); đóng hết tab; báo kết quả đầy đủ về chat Bot tele. Ghi chú: đơn test KEN-20261211-8264 đã bị Ken hủy tay từ trước, không đụng tới nó.
