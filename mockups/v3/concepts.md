**Mình khuyên chọn L — “Cậu bật Noel lên”.** Concept này biến người nhận thành người tạo ra khoảnh khắc Giáng sinh: một cử chỉ nhỏ làm cả cây thông bừng sáng. Nó có chất web rõ ràng, nhận diện Noel tức thì và vẫn dành sân khấu cuối cùng cho lời chúc.

Điểm cần chỉnh trong đề bài: **đơn điệu không nhất thiết do thiếu hiệu ứng; thường do thiếu diễn biến và phản hồi.** Cả bốn hướng dưới đây đều có một hành động làm thay đổi thế giới trên màn hình, thay vì chỉ đặt chữ lên nền chuyển động.

**Nguyên tắc chung**

- Thiết kế dọc, tràn màn hình; mỗi nhịp chỉ có một điểm nhìn chính. Đỏ Noel, xanh thông hoặc ánh đèn vàng phải xuất hiện ngay khung đầu.
- Tên lấy từ `?to=`; `{Tên}` dưới đây là vị trí thay thế. Thiếu tên thì dùng “cậu”; tên dài được xuống dòng, giữ đầy đủ dấu tiếng Việt.
- Thời lượng là nhịp tham khảo khi trải nghiệm liên tục, không phải thời gian bắt buộc chờ. Luôn có “Đọc lời chúc” để đi thẳng đến đoạn cuối.
- Âm thanh mặc định tắt, có nút “Bật tiếng”. Nghiêng điện thoại là tương tác bổ sung; chạm hoặc kéo luôn đủ để hoàn thành.
- Lời chúc là chữ sắc nét, đứng yên trên vùng nền ổn định; cỡ khoảng 18–20 px trên mobile. Chế độ giảm chuyển động đi thẳng tới bố cục tĩnh hoàn chỉnh.

---

**K — Cất một mùa Noel trong lòng bàn tay**  
*Một quả cầu nhỏ; bên trong là cả một điều ấm áp dành riêng cho cậu.*

**Moodboard**

- **Bảng màu:** đỏ nhung `#7D1728`, xanh thông `#123C32`, vàng đồng `#D4A75B`, trắng tuyết `#FFF6E8`, đen rượu vang `#210D15`.
- **Chữ:** Noto Serif 600 cho tên và câu mở; Be Vietnam Pro 400/500 cho lời chúc.
- **Chất liệu, ánh sáng:** thủy tinh dày, đế đồng xước, nền nhung đỏ. Một nguồn sáng vàng từ ngôi nhà bên trong; phản quang mềm chạy trên mặt cầu.
- **Bố cục:** quả cầu chiếm khoảng nửa màn hình, đặt giữa khoảng trống rộng. Bên trong chỉ có một căn nhà, một cây thông và tuyết.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** quả cầu hiện từ bóng tối đỏ, ngôi nhà đã có một ô cửa sáng. Dòng nhỏ: “Có một mùa Noel dành cho cậu.”
2. **Tương tác · khoảng 2–6 giây:** gợi ý “Kéo nhẹ quả cầu”. Quả cầu xoay theo tay; tuyết bên trong bị khuấy lên và tiếp tục trôi khi thả.
3. **Cao trào · 6–9 giây:** tuyết mở thành một khoảng trong veo; cây thông sáng đèn, ngôi sao trên đỉnh lóe nhẹ đúng một lần.
4. **Lời chúc · từ giây 9:** quả cầu thu nhỏ, nhường phần dưới cho tên và lời chúc. Tuyết lắng dần.

**Tương tác và sức mạnh web**

WebGL/Three.js tạo vật thể có thể xoay, nhìn xuyên và cảm nhận chiều sâu; shader đảm nhiệm phản sáng trên kính. Kéo quyết định chuyển động, thay vì kích hoạt một đoạn phim cố định. Chạm vào ngôi nhà làm cửa sổ sáng hơn; nghiêng nhẹ tạo cảm giác nhìn quanh vật thể. Khi bật tiếng, nghe tiếng tuyết xào xạc và một nốt chuông lúc ngôi sao sáng.

**Lời chúc**

> {Tên} ơi, gửi cậu một góc Noel nhỏ, có đèn vàng và một chỗ thật ấm để nghỉ chân. Mong những ngày cuối năm nhẹ nhàng với cậu hơn một chút. Hôm nào gặp nhau, mình đổi quả cầu này lấy một ly cacao nhé!

**Điều giữ cho nó không rối**

Tuyết chỉ tồn tại trong quả cầu. Không thêm rừng nền, xe tuần lộc hay tuyết phủ lên chữ. Khi lời chúc xuất hiện, vật thể giảm chuyển động và giảm độ sáng.

**Rủi ro và cách giảm**

Kính trong suốt, khúc xạ và nhiều lớp tuyết dễ gây tải đồ họa cao. Ưu tiên phản chiếu dựng sẵn, mô hình đơn giản, giới hạn hạt và độ phân giải; máy yếu dùng kính mô phỏng, bỏ khúc xạ. Phương án dự phòng là quả cầu minh họa với tuyết Canvas nhẹ.

**Giả định cần kiểm chứng:** người nhận có nhận ra “kéo được” ngay không? Nếu không, quả cầu dễ bị hiểu là ảnh trang trí; cần một chuyển động hướng dẫn ngắn, không lặp liên tục.

---

**L — Cậu bật Noel lên**  
*Một đường chạm của cậu, cả cây thông bừng sáng.*

**Moodboard**

- **Bảng màu:** xanh thông sâu `#062E25`, xanh lá `#16734B`, vàng đèn `#FFD477`, đỏ quả châu `#E5483B`, trắng ấm `#FFF8E7`.
- **Chữ:** Be Vietnam Pro 600 cho câu chốt; Nunito Sans 400/600 cho lời chúc và hướng dẫn.
- **Chất liệu, ánh sáng:** cây thông như một tác phẩm điêu khắc bằng sợi sáng trong không gian xanh sâu; hạt sáng có lõi rõ, quầng sáng mỏng.
- **Bố cục:** một cây thông lớn, một ngôi sao và một câu hướng dẫn. Không dựng thêm phong cảnh.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** bóng cây thông đã nhìn rõ; vài quả châu đỏ và ngôi sao chưa sáng. “Noel còn thiếu một chút ánh sáng.”
2. **Tương tác · khoảng 2–7 giây:** “Kéo ánh sáng lên ngôi sao”. Một hạt vàng đi theo ngón tay; các tầng đèn gần đường kéo lần lượt thức dậy.
3. **Cao trào · 7–10 giây:** tới gần đỉnh, ánh sáng tự tìm vào ngôi sao. Một làn sóng vàng chạy từ ngọn xuống gốc, làm toàn cây sáng đầy.
4. **Lời chúc · từ giây 10:** cây dịch nhẹ lên trên, khoảng tối phía dưới mở ra câu “Có cậu là sáng hơn rồi” cùng lời chúc riêng.

**Tương tác và sức mạnh web**

Các hạt WebGL tạo cây có thể tích, với ánh sáng lan theo vị trí tay và độ sâu. Đường kéo được hút nhẹ vào cây nên không cần vẽ đúng hình; một nút “Thắp sáng” là lựa chọn thay thế. Sau cao trào, kéo ngang nhẹ cho thấy các vòng đèn nằm quanh thân cây. Web Audio bổ sung từng nốt chuông theo tầng, kết thành hợp âm khi ngôi sao sáng.

**Lời chúc**

> {Tên} ơi, cảm ơn cậu vì những lần làm một ngày bình thường của mình vui hơn. Noel này, mong cậu cũng được bao quanh bởi những người khiến lòng mình sáng lên. Còn một chỗ cạnh cây thông này luôn dành cho cậu.

**Điều giữ cho nó không rối**

Hạt sáng bám vào cấu trúc cây, không bay khắp màn hình. Chỉ ngôi sao và đường tay đang kéo có độ sáng cao nhất. Hạn chế quầng sáng, không nhấp nháy nhiều màu, không thêm pháo hoa ở cuối.

**Rủi ro và cách giảm**

Nhiều hạt trong suốt chồng lên nhau và hiệu ứng phát sáng dễ làm máy nóng. Dùng hạt nhỏ, giảm lớp chồng, mô phỏng quầng sáng bằng hình hạt thay cho xử lý toàn màn hình. Khi lời chúc đã hiện, giảm số khung hình hoặc giữ cây gần như tĩnh; bản nhẹ dùng Canvas 2D vẫn giữ nguyên hành động thắp sáng.

**Giả định cần kiểm chứng:** người nhận có thấy mình vừa tạo ra ánh sáng không? Phản hồi phải xuất hiện ngay dưới tay; nếu đợi kéo xong mới phát hoạt cảnh, cảm giác tham gia sẽ yếu đi.

---

**M — Đi qua đêm, tới chỗ ấm**  
*Cuộn thêm một chút — có người đang để đèn chờ cậu.*

**Moodboard**

- **Bảng màu:** xanh đêm `#102632`, xanh thông `#23483D`, đỏ cửa nhà `#AC3037`, vàng cửa sổ `#FFC66D`, trắng tuyết `#F5F0E5`.
- **Chữ:** Noto Serif 500/600 cho những câu kể ngắn; Be Vietnam Pro 400 cho lời chúc.
- **Chất liệu, ánh sáng:** sân khấu giấy cắt nhiều lớp, bóng đổ mềm, ánh sáng xuyên qua cửa sổ. Cảm giác thủ công nhưng chuyển cảnh có chiều sâu.
- **Bố cục:** ba cảnh toàn màn hình nối liền: con đường → cửa nhà → căn phòng có cây thông.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–3 giây:** một con đường tuyết thưa, cuối đường là cửa sổ vàng và vòng lá Noel. “Ngoài kia có thể hơi lạnh.”
2. **Tương tác · khoảng 3–12 giây:** cuộn tự nhiên đưa người xem tiến tới nhà. Cành thông tiền cảnh đi nhanh hơn mái nhà phía xa; một câu mới xuất hiện: “Đi thêm chút nữa nhé.”
3. **Cao trào · 12–16 giây:** khi tới ngưỡng cửa, cửa đỏ mở theo tiến độ cuộn. Không gian chuyển từ xanh lạnh sang vàng ấm; cây thông và một chiếc ghế trống hiện ra.
4. **Lời chúc · từ giây 16:** dừng ở căn phòng. “Chỗ này dành cho {Tên}.” Lời chúc nằm trên mảng tường tối cạnh cây.

**Tương tác và sức mạnh web**

Cuộn điều khiển trực tiếp hành trình và có thể đảo ngược, tạo cảm giác tự bước vào không gian. Parallax khoảng bốn lớp và một chuyển cảnh qua cửa là đủ; không cần mô phỏng cả ngôi nhà bằng 3D. Chạm vào cửa là đường tắt. Nếu bật tiếng, tiếng gió nhỏ dần và tiếng lửa ấm lên theo khoảng cách.

**Lời chúc**

> {Tên} ơi, nếu cuối năm hơi mệt, cứ tưởng tượng ở đây có một chiếc ghế êm và một ly nóng đang chờ cậu. Mong Noel này cậu có thời gian nghỉ, ăn ngon và ở cạnh người mình thương. Hôm nào rảnh, mình gặp nhau nhé.

**Điều giữ cho nó không rối**

Mỗi cảnh chỉ có một câu và một đích đến rõ. Tuyết chỉ lác đác ngoài nhà; vào trong thì dừng hẳn. Cuộn theo nhịp tay, không tự giật sang cảnh hoặc ép người xem xem hết.

**Rủi ro và cách giảm**

Ảnh nhiều lớp kích thước lớn và hiệu ứng làm mờ có thể tốn bộ nhớ. Dùng lớp minh họa vừa kích thước hiển thị, tải cảnh sau khi cần, tránh làm mờ động. Bản nhẹ chuyển thành ba cảnh phẳng với chuyển sắc mềm.

**Giả định cần kiểm chứng:** bạn bè có muốn dành thời gian đi qua ba cảnh không? Đây là hướng dễ thành một website kể chuyện đẹp nhưng quá dài đối với một tấm thiệp; cần thử bản rất ngắn trước.

---

**N — Tuyết biết tên cậu**  
*Giữa hàng nghìn bông tuyết, có một lời chúc tìm đúng người.*

**Moodboard**

- **Bảng màu:** đỏ Noel `#B51F35`, đỏ sâu `#710F23`, trắng ngà `#FFF7EB`, xanh thông `#174A3A`, vàng champagne `#E8C780`.
- **Chữ:** Be Vietnam Pro 700 cho tên được kết từ tuyết; Manrope 400/500 cho phần lời chúc.
- **Chất liệu, ánh sáng:** nền đỏ lì như giấy thiệp, hạt tuyết trắng có cạnh sáng nhẹ; một nhánh thông nhỏ ở mép dưới. Cảm giác đồ họa mạnh, sáng và vui.
- **Bố cục:** chữ là nhân vật chính, chiếm vùng giữa màn hình; không có thế giới phong cảnh phía sau.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** dòng “Noel vui nhé” hiện rõ trên nền đỏ. Một dải tuyết đang rơi xuống vùng trống bên dưới.
2. **Tương tác · khoảng 2–5 giây:** “Chạm để gửi tuyết xuống”. Chạm hoặc kéo làm dải tuyết trĩu xuống theo tay.
3. **Cao trào · 5–8 giây:** các hạt lệch hướng rơi, tụ thành tên người nhận; dấu tiếng Việt hoàn thành sau cùng trong một nhịp ngắn. Chữ chuyển từ hạt sang nét đặc, sắc rõ.
4. **Lời chúc · từ giây 8:** phần văn bản hiện bên dưới. Một bông tuyết nhỏ còn đậu trên tên, rồi tan.

**Tương tác và sức mạnh web**

Canvas 2D điều khiển các hạt hướng tới hình dáng tên lấy từ đường link. Chạm vào tên làm một vùng tuyết tản ra rồi tự trở về; kéo ngang tạo luồng gió cục bộ. Khác với L, đây là một màn biến đổi typography trên mặt phẳng, không phải dựng một vật thể bằng ánh sáng. Khi bật tiếng, một tiếng “ting” mảnh đánh dấu tên vừa hoàn thành.

**Lời chúc**

> {Tên} ơi, giữa bao nhiêu tin nhắn cuối năm, chiếc thiệp này được gửi riêng cho cậu. Chúc cậu một mùa Noel vui theo cách mình thích, có người nhớ tới và có những chuyện nhỏ đáng mong chờ. Nhớ để dành cho mình một buổi gặp nhé!

**Điều giữ cho nó không rối**

Tuyết chỉ hoạt động trong vùng tên; phần lời chúc luôn sạch. Sau khi tên thành hình, dừng tuyết nền và chỉ phản hồi khi người nhận chạm. Giữ nguyên màu chữ, không thêm cầu vồng hay hiệu ứng nổ.

**Rủi ro và cách giảm**

Tên dài cần nhiều hạt; việc tính chuyển động từng hạt có thể gây giật. Giới hạn tổng hạt, phân bố thưa hơn với tên dài, tính hình chữ một lần sau khi font sẵn sàng. Luôn có chữ thật trùng vị trí để bảo đảm đọc được; bản nhẹ chuyển thẳng từ tuyết sang tên bằng chuyển mờ.

**Giả định cần kiểm chứng:** tên có còn đọc đúng khi kết bằng hạt, đặc biệt với nhiều dấu không? Phải thử tên dài và dấu dày; độ rõ được ưu tiên hơn độ giống tuyết.

---

**Xếp hạng đề xuất**

Đây là đánh giá sáng tạo theo mục tiêu **gửi bạn bè qua link, nhận ra Noel nhanh, có tương tác đáng nhớ và dễ đọc trên điện thoại**; chưa phải kết quả thử nghiệm người dùng.

| Hạng | Concept | Điểm thuyết phục nhất | Đánh đổi chính |
|---|---|---|---|
| **1** | **L — Cậu bật Noel lên** | Hành động đơn giản tạo ra cao trào rõ, không khí Noel mạnh | Cần làm ánh sáng đẹp và phản hồi tức thì |
| **2** | **N — Tuyết biết tên cậu** | Cá nhân hóa là trung tâm, vào lời chúc nhanh, có phương án nhẹ tốt | Dễ thành màn trình diễn chữ nếu phần kết thiếu cảm xúc |
| **3** | **K — Quả cầu tuyết** | Cảm giác cầm một món quà có chiều sâu, hình ảnh mở đầu hấp dẫn | Kính khó làm đẹp; chi phí đồ họa cao nhất |
| **4** | **M — Đi qua đêm** | Cảm xúc có hành trình, chuyển từ lạnh sang ấm rất rõ | Đòi hỏi thời gian và sự chú ý nhiều nhất |

**Chọn L**, với phạm vi thật gọn: **một cây thông, một đường kéo, một lần bừng sáng, một lời chúc.** Điểm đáng nhớ sẽ là “mình vừa bật sáng cây thông mà bạn gửi”, đủ cụ thể để khác một tấm thiệp động thông thường.

Các font đề xuất đều có hỗ trợ tiếng Việt trong danh mục Google Fonts: [Be Vietnam Pro](https://github.com/google/fonts/blob/main/ofl/bevietnampro/METADATA.pb), [Noto Serif](https://github.com/google/fonts/blob/main/ofl/notoserif/METADATA.pb), [Nunito Sans](https://github.com/google/fonts/blob/main/ofl/nunitosans/METADATA.pb), [Manrope](https://github.com/google/fonts/blob/main/ofl/manrope/METADATA.pb).