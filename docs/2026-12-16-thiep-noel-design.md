# Thiệp Noel — design (ngắn)

**Mục đích:** thiệp Noel gửi bạn bè, dạng link web, đăng được lên mạng xã hội.

**Goals:** đẹp trên điện thoại; mở thiệp bằng 1 chạm; tuyết rơi; lời chúc tiếng Việt thân mật; tên người nhận qua `?to=Tên`; có thẻ Open Graph để link hiện ảnh xem trước khi đăng.
**Non-goals:** backend, tài khoản, nhạc nền tự phát, thư viện ngoài.
**Anti-goals:** nặng/chậm trên mobile; chữ khó đọc.

**Approaches:**
1. *Chọn:* Codex vẽ 3 mẫu HTML tĩnh → người dùng duyệt → crew crewAI (writer, developer, reviewer) dựng bản cuối, LLM của agent là Codex CLI (không có API key trên máy).
2. Bỏ: crewAI với API key — máy không có key.
3. Bỏ: ảnh tĩnh — không có hiệu ứng/cá nhân hoá tên.

**Đầu ra:** 1 file `card.html` tự chứa (CSS/JS inline, ảnh OG dạng SVG/inline nếu được), publish thành artifact để có link.
**Để builder quyết:** chi tiết animation, font (system/Google Fonts).
