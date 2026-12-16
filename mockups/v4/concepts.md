**Mình khuyên chọn O — “Gỡ nơ, mở một lời thương”.** Một món quà Noel chiếm trọn màn hình, một lần kéo làm giấy mở ra, bên trong là lời chúc dành riêng cho người nhận. Hướng này có nghi thức dễ hiểu, phản hồi trực tiếp và đi tới cảm xúc nhanh.

Điểm cần nhìn thẳng: **WebGL, shader hay âm thanh chỉ có giá trị khi giúp người nhận cảm thấy hành động của mình có tác dụng.** Một hoạt cảnh đẹp phát sau cú chạm vẫn có thể chỉ giống video. Bốn hướng này đặt biến đổi ngay dưới tay: tháo nút nơ, truyền lực cho chuông, nối hàng len, khuấy mặt cacao.

**Nguyên tắc chung**

- Người xem là bạn bè mở link trong trình duyệt mạng xã hội; mục tiêu là nhận ra Noel ngay, hiểu một hành động và đọc được lời chúc trong một trải nghiệm ngắn. Không cần đăng nhập hay chuẩn bị trước.
- Toàn màn hình dọc, mobile-first; chỉ một vật thể chính và một hướng dẫn tại mỗi nhịp. Mốc thời gian dưới đây giả định người xem tương tác ngay; không tự hoàn thành khi họ còn đang nhìn hoặc giữ tay.
- Tên lấy từ `?to=`; `{Tên}` là vị trí thay thế. Chỉ ghi tên bằng `textContent`, luôn là chữ thật, không tạo tên bằng hạt hay chất lỏng. Thiếu tên dùng “cậu”; thử tên dài, nhiều dấu và ký tự đặc biệt, cho phép xuống dòng.
- Luôn có “Đọc lời chúc” ở vùng dễ chạm để bỏ qua thao tác; lời chúc cuối đứng yên, tương phản rõ, cỡ mục tiêu 18–20 px. Nội dung được cuộn tự nhiên nếu màn hình thấp hoặc người xem tăng cỡ chữ; cuộn không điều khiển hoạt cảnh.
- Âm thanh mặc định tắt, nút “Bật tiếng” riêng. Chỉ khởi tạo/phát tiếng sau thao tác chủ động phù hợp; không coi tự phát âm thanh là điều kiện trải nghiệm. Đây là giới hạn thiết kế có cơ sở từ [hướng dẫn Web Audio của MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices).
- Chạm/kéo luôn đủ. Nghiêng máy chỉ là phần cộng thêm nếu khả dụng và người xem chủ động bật; việc xin quyền và hỗ trợ phải được kiểm tra trên trình duyệt đích, theo [tài liệu DeviceOrientation](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static). Không dùng micro, không yêu cầu thổi vào máy.
- Tôn trọng `prefers-reduced-motion`: chuyển trực tiếp tới trạng thái hoàn chỉnh và lời chúc, giữ nút chạm đơn giản nếu cần mở. Khi trang khuất hoặc đã đọc lời chúc, ngừng vòng vẽ không cần thiết.
- Đây là đề xuất sáng tạo, không phải mã hay thay đổi hai thiệp đã duyệt. Khi triển khai vẫn là một file tự chứa; dùng API trình duyệt trực tiếp, không thêm thư viện/CDN. Google Fonts là tài nguyên ngoài duy nhất được phép.
- Các ảnh là storyboard UI tĩnh, không chứng minh được cảm giác kéo, âm thanh hay tốc độ tải. Mỗi ảnh ngang 3:2 gồm ba điện thoại theo thứ tự **mở đầu → cao trào → lời chúc**, dùng tên **Lan**; bản lời chúc trong ảnh khớp hai câu dưới đây.

---

**O — Gỡ nơ, mở một lời thương**  
*Món quà này không cần đoán — bên trong là một lời dành cho cậu.*

**Moodboard**

- **Bảng màu:** giấy ngà `#F6EDDC`, đỏ ruy băng `#A92338`, xanh thông `#183F34`, vàng ép kim `#C6A267`, mực nâu `#352723`.
- **Chữ:** Noto Serif 600 cho câu mở và tên; Be Vietnam Pro 400/500 cho lời chúc, hướng dẫn.
- **Chất liệu, ánh sáng:** giấy mỹ thuật ngà hơi sần, ruy băng satin đỏ bản rộng, dấu sao ép kim nhỏ; bóng tiếp xúc mềm, không bóng nhựa.
- **Bố cục:** chính màn hình là bề mặt món quà nhìn thẳng từ trên xuống. Hai dải ruy băng cắt nhau tại một nút nơ lớn; một nhãn nhỏ “Gửi Lan” và “Noel này, có quà cho cậu”. Không đặt thêm hộp quà trong một căn phòng.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** giấy ngà và nơ đỏ đã hiện rõ, một nhánh lá thông in chìm đủ gợi Noel. Hướng dẫn “Kéo đuôi nơ xuống”; đầu dây nhấc lên một lần để chỉ chỗ cầm.
2. **Tương tác · khoảng 2–5 giây:** dây satin dài theo tay, vòng nơ co lại tức thì. Thả sớm thì dây trở lại mềm; không phạt hoặc bắt kéo chính xác một đường hẹp. Chạm nút “Mở quà” thực hiện cùng biến đổi.
3. **Cao trào · khoảng 5–7 giây:** qua ngưỡng kéo ngắn, nút nơ tuột; hai mép giấy mở sang hai bên, lộ tấm thiệp xanh thông với dòng “Lan ơi,”. Giấy dừng ở viền, không bay thành confetti.
4. **Lời chúc · từ khoảng giây 7:** thiệp chiếm vùng đọc chính. “Noel vui nhé” phía trên, hai câu chúc bên dưới; đuôi dây đỏ nằm yên ở mép dưới.

**Tương tác và sức mạnh web**

Độ dài dây và độ khép vòng nơ bám theo quãng kéo thật, tạo cảm giác đang tháo chứ không chỉ bấm phát phim. Canvas/WebGL với một lưới giấy ít điểm và shader satin đơn giản tạo nếp gấp, độ cong và ánh phản quang thay đổi theo tay. Không cần mô phỏng vải đầy đủ. Khi bật tiếng, Web Audio tạo tiếng sột soạt rất ngắn theo tốc độ kéo và một nốt chuông khi mở.

**Lời chúc**

> {Tên} ơi, chúc cậu một mùa Noel thật vui và ấm. Hẹn cậu một bữa ngon, mình ngồi kể nhau nghe chuyện cuối năm nhé!

**Điều giữ cho nó không rối**

Một nút nơ, một nhãn tên, một tấm thiệp. Không thêm món quà vật chất bên trong làm người xem chờ phần thưởng khác; lời chúc chính là món quà. Chữ không nằm trên chỗ giấy đang gấp.

**Rủi ro và cách giảm**

Mô phỏng satin quá thật dễ tốn công mà vẫn trông như cao su; lưới giấy và bóng động có thể giật khi kéo. Chỉ biến dạng vùng nơ/viền, bỏ bóng thời gian thực, giới hạn độ phân giải. Bản nhẹ dùng các mảng giấy phẳng xoay theo tiến độ kéo, vẫn giữ việc nút nơ co lại dưới tay.

**Giả định cần kiểm chứng:** người nhận hiểu “kéo đuôi nơ” trong ba giây và không tưởng đây là quảng cáo nhận quà. Thử không giải thích với năm người; ghi lại thao tác đầu tiên và hỏi họ đang mong thấy gì bên trong. Nếu đa số chờ mã giảm giá hoặc sản phẩm, cần làm câu “một lời dành cho cậu” rõ hơn.

**Mockup:** [img/o.png](img/o.png).

---

**P — Rung một tiếng, Noel tới**  
*Một tiếng chuông nhỏ, gọi một mùa vui về gần.*

**Moodboard**

- **Bảng màu:** xanh nửa đêm `#101F35`, đồng vàng `#D3AB63`, đỏ nơ `#B92E43`, trắng kem `#FFF1D7`, xanh lam dịu `#345471`.
- **Chữ:** Noto Serif 600 cho tiêu đề và tên; Be Vietnam Pro 400/500 cho nội dung.
- **Chất liệu, ánh sáng:** cặp chuông đồng cổ, satin đỏ và ba lá nhựa ruồi nhỏ. Ánh vàng hẹp bắt vào vành chuông; nền xanh lì, không dựng bầu trời đầy sao.
- **Bố cục:** cặp chuông treo ở nửa trên, dây kéo ngắn nằm trong tầm ngón cái. Dưới chuông là khoảng tối dành cho các cung dao động và sau đó là lời chúc.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** cặp chuông và nơ đỏ nhận diện Noel tức thì. Dòng mở “Gọi Noel về nào”; hướng dẫn “Kéo chuông sang bên rồi thả”.
2. **Tương tác · khoảng 2–5 giây:** chuông nghiêng theo ngón tay; thả ra thì đung đưa theo lực vừa truyền. Cú kéo ngắn đã đủ thành công; chạm “Rung chuông” là phương án thay thế.
3. **Cao trào · khoảng 5–7 giây:** khi quả lắc chạm thành chuông, hai hoặc ba cung vàng lan rộng rồi mờ đi. Dòng “Noel tới rồi!” hiện trong khoảng giữa; độ rộng cung thay đổi theo biên độ, không cần âm thanh mới thấy tác dụng.
4. **Lời chúc · từ khoảng giây 7:** cặp chuông thu gọn lên trên và lắng dần. “Lan ơi,” cùng hai câu chúc hiện trên nền xanh sạch; không bắt rung tiếp để đọc đủ.

**Tương tác và sức mạnh web**

Một con lắc đơn giản nối vị trí kéo, góc chuông, va chạm và biên độ cung thành cùng một sự kiện. Canvas/WebGL dựng phản quang kim loại giả lập và đường cung, không dùng hạt phát sáng. Nếu đã bật tiếng, Web Audio tổng hợp các thành phần âm tắt dần để tạo tiếng chuông; lực kéo điều chỉnh vừa phải độ vang và âm lượng. Không đánh giá hay yêu cầu người nhận chơi đúng nhịp. Nghiêng máy chỉ có thể thêm chút lệch chuông khi được chủ động bật.

**Lời chúc**

> {Tên} ơi, chúc cậu Noel này có thật nhiều chuyện vui để kể. Hôm nào gặp, mình cùng ăn ngon và cười một trận đã đời nhé!

**Điều giữ cho nó không rối**

Chỉ một cặp chuông, một lần rung và tối đa ba cung. Không có bàn phím nhạc, điểm số, danh sách bài hát hoặc vòng sáng chạy sau chữ. Tiếng chuông ngắn, không thêm nhạc nền lặp.

**Rủi ro và cách giảm**

Kim loại cần ánh sáng có chủ ý mới tránh giống nhựa; tiếng tổng hợp có thể chói trên loa điện thoại. Dùng phản quang vẽ sẵn, giới hạn số tiếng đồng thời và âm lượng. Bản nhẹ dùng chuông minh họa với chuyển góc, vẫn nối cung dao động với lần thả tay. Trường hợp âm thanh không phát được vẫn hoàn thành toàn bộ câu chuyện bằng hình.

**Giả định cần kiểm chứng:** chuông có còn tạo cao trào khi người nhận tắt tiếng? Cho năm người xem ở chế độ im lặng, hỏi lúc nào họ cảm thấy mình “rung được” chuông. Thử âm lượng nhỏ bằng loa máy thật; nếu phải bật tiếng mới hiểu thì ý tưởng thị giác chưa đạt.

**Mockup:** [img/p.png](img/p.png).

---

**Q — Đan thêm một chút thương**  
*Cậu nối một hàng len, mình gửi cả một khoảng ấm.*

**Moodboard**

- **Bảng màu:** xanh len `#244A40`, kem sợi `#F3E7D3`, đỏ gạch `#BF493E`, hồng đất `#DDAE98`, mực xanh `#1B302B`.
- **Chữ:** Be Vietnam Pro 600 cho tên và tiêu đề; Noto Serif 400/500 cho hai câu chúc, giữ chất thủ công mà vẫn rõ dấu.
- **Chất liệu, ánh sáng:** len dệt to, sợi hơi xù và bóng vi mô vừa đủ. Họa tiết Bắc Âu chỉ một hàng ngôi sao tám cánh màu kem trên dải đỏ; không dựng bông tuyết chuyển động.
- **Bố cục:** khăn xanh chữ U bao quanh một khoảng kem, nhìn thẳng như sắp đặt dệt may. Đoạn ngang cuối khăn còn một hàng mũi len hở; một đầu sợi đỏ lộ ra ở bên trái. Không có người, bàn tay hoặc cả giỏ dụng cụ.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** khăn có họa tiết Noel đã rõ, giữa là câu “Còn một hàng ấm nữa thôi”. Hướng dẫn đặt ngay trên đầu sợi: “Kéo sợi len sang phải”.
2. **Tương tác · khoảng 2–6 giây:** kéo ngang một quãng ngắn làm các vòng len khép dần từ trái sang phải. Sợi đỏ căng theo tay, phần vừa nối đổi từ khe hở sang bề mặt dệt. Không phải thực hiện động tác đan thật; chạm “Nối hàng len” cũng được.
3. **Cao trào · khoảng 6–8 giây:** mũi cuối được nối, hai đầu sợi rút gọn và khăn ôm sát hơn một chút quanh khoảng kem. Dòng “Ấm rồi, Lan ơi” xuất hiện bằng chữ thường sắc rõ, không dệt thành chữ.
4. **Lời chúc · từ khoảng giây 8:** câu cao trào nhường chỗ cho “Lan ơi,” và lời chúc trong lòng khăn. Khăn đứng yên như một khung mềm; không tự cuộn thành hành trình mới.

**Tương tác và sức mạnh web**

Canvas hoặc shader dệt lặp tạo cảm giác sợi từ khoảng cách gần; tiến độ kéo điều khiển trực tiếp mặt nạ khép hàng len. Một dải biến dạng nhỏ chạy sát ngón tay giúp cảm nhận lực căng, không cần tính vật lý từng sợi. Nếu bật tiếng, chỉ có tiếng sợi cọ khẽ khi kéo, kết thúc bằng một âm mềm. Giá trị của web là người nhận hoàn thiện bề mặt, thay vì xem ảnh chiếc khăn có sẵn.

**Lời chúc**

> {Tên} ơi, mong Noel này cậu được ôm thật nhiều và ngủ thật ngon. Hôm nào thấy mệt, cứ nhắn mình, mình đi ăn gì nóng nóng nhé!

**Điều giữ cho nó không rối**

Một khăn, một dải họa tiết, một hàng len cần nối. Chi tiết sợi dừng trước vùng chữ; nền kem phẳng giữ khả năng đọc. Không thêm quả cầu len quay, kim đan tự múa hay nhiều mẫu cho người xem chọn.

**Rủi ro và cách giảm**

Mắt len nhỏ dễ nhấp nháy và gây nhiễu khi co giãn; giả lập từng sợi sẽ tốn đồ họa quá mức. Dùng mắt len đủ lớn, họa tiết lặp có mức chi tiết phù hợp và chỉ cập nhật dải đang kéo. Bản nhẹ dùng minh họa dệt đơn giản với một hàng được tô kín theo tay. Tránh phóng lớn/thu nhỏ texture liên tục.

**Giả định cần kiểm chứng:** người xem có hiểu đây là cử chỉ nối ấm mang tính ẩn dụ, thay vì một hướng dẫn đan sai hoặc thao tác khó? Thử ba giây đầu không lời giải thích và hỏi họ sẽ làm gì. Nếu họ chỉ vuốt trang hoặc nhìn thấy một khung trang trí, phải làm khe hở và đầu sợi rõ hơn trước khi tăng hiệu ứng.

**Mockup:** [img/q.png](img/q.png).

---

**R — Khuấy một vòng ấm áp**  
*Cậu khuấy một vòng, Noel thơm lên một chút.*

**Moodboard**

- **Bảng màu:** mận tối `#35232D`, đỏ cốc `#B93845`, cacao `#5D3429`, kem sữa `#F8E8D1`, đồng ấm `#CFA46E`.
- **Chữ:** Noto Serif 600 cho tên và câu mở; Be Vietnam Pro 400/500 cho hướng dẫn, lời chúc.
- **Chất liệu, ánh sáng:** cốc gốm đỏ men mờ, cacao bóng nhẹ, kem sữa và thìa cán sọc kẹo gậy. Một chiếc bánh ngôi sao cạnh cốc, khăn kê xanh thông nhỏ; góc nhìn từ trên xuống, ánh vàng gần.
- **Bố cục:** cốc lớn ở giữa, quai hướng sang phải; mặt cacao là vùng tương tác tròn rõ ràng. Chữ nằm ngoài miệng cốc. Nhận diện Noel nhờ đỏ–xanh, cán kẹo gậy và câu mở, không dựa vào tuyết hoặc cây thông.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** cốc đỏ và thìa sọc hiện ngay, kem sữa là một vệt chưa hòa. “Có cacao nóng cho cậu”; hướng dẫn “Khuấy nhẹ một vòng”.
2. **Tương tác · khoảng 2–5 giây:** ngón tay đi trên mặt cốc kéo dòng kem thành vệt cong ngay tại chỗ; cán thìa đi theo góc tay. Không kiểm tra vòng tròn hoàn hảo, không cần đi đủ 360 độ; chạm “Khuấy giúp mình” là lựa chọn thay thế.
3. **Cao trào · khoảng 5–7 giây:** sau một quãng kéo ngắn, kem cuộn thành một xoáy lớn mượt với hai hoặc ba vòng rõ. Xoáy tiếp tục chậm một nhịp khi thả tay; không biến thành tên, trái tim hay tranh bí mật. Dòng “Một vòng ấm áp” hiện phía trên cốc.
4. **Lời chúc · từ khoảng giây 7:** mặt cacao lắng, cốc nhỏ lại ở nửa trên để dành phần dưới cho “Lan ơi,” và lời chúc. Một làn hơi mảnh tan hết, không lặp xuyên qua chữ.

**Tương tác và sức mạnh web**

Shader WebGL tạo trường xoáy cục bộ trong giới hạn mặt cốc; hướng và tốc độ kéo làm vệt kem đổi ngay, tạo dấu vết riêng cho từng người nhận. Ưu tiên hiệu ứng trộn có kiểm soát thay vì mô phỏng chất lỏng hoàn chỉnh. Canvas 2D có thể vẽ các dải kem cong cho bản nhẹ. Nếu bật tiếng, Web Audio tạo tiếng khuấy nhỏ và một tiếng thìa chạm cốc ở cuối; nghiêng máy không được làm đồ uống tràn hoặc khiến người xem phải giữ máy cân bằng.

**Lời chúc**

> {Tên} ơi, chúc cậu Noel này ấm bụng, nhẹ lòng và có nhiều niềm vui nhỏ. Hẹn cậu một ly cacao thật, mình ngồi tám chuyện tới tối nhé!

**Điều giữ cho nó không rối**

Một cốc, một thìa, một chiếc bánh nhỏ. Không thêm menu, nhiều topping, quán cà phê nền hoặc hơi nước phủ màn hình. Cao trào là chuyển động kem dưới tay; không cần màn pháo hoa để báo hoàn thành.

**Rủi ro và cách giảm**

Mô phỏng chất lỏng nhiều lượt vẽ dễ nóng máy; kem trộn quá lâu sẽ thành màu đục mất đẹp. Chỉ vẽ trong mặt cốc ở độ phân giải thấp, giới hạn hai lớp màu và thời gian chuyển động, không tính bắn giọt. Máy yếu dùng dải kem vẽ theo góc kéo; mất tính ngẫu nhiên nhưng còn cảm giác đang khuấy. Việc hạn chế độ phân giải và bộ nhớ phù hợp với [khuyến nghị WebGL của MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices).

**Giả định cần kiểm chứng:** cacao có đủ là Noel, hay chỉ giống quảng cáo đồ uống? Cho năm người xem khung đầu một giây, hỏi dịp họ liên tưởng đến trước khi cho xem lời chúc. Nếu không nhận ra Noel, chỉnh nhận diện cốc/khăn/cán kẹo gậy; không chữa bằng cách rải thêm đồ trang trí khắp cảnh.

**Mockup:** [img/r.png](img/r.png).

---

**Cơ sở chữ và phạm vi kiểm chứng**

Hai họ font dùng xuyên suốt có khai báo bộ ký tự tiếng Việt trong metadata chính thức của Google Fonts: [Be Vietnam Pro](https://github.com/google/fonts/blob/main/ofl/bevietnampro/METADATA.pb) và [Noto Serif](https://github.com/google/fonts/blob/main/ofl/notoserif/METADATA.pb). Mockup minh họa hướng chữ; độ khớp font và khoảng cách dấu cần kiểm tra lại khi dựng web. Bộ prompt ảnh được lưu riêng tại [img/prompts.md](img/prompts.md), tạo bằng công cụ image_gen built-in.

Các phương án nhẹ ở trên là định hướng, chưa có phép đo. Trước khi chọn kỹ thuật, cần thử trong trình duyệt mạng xã hội trên điện thoại thật, với chế độ im lặng, giảm chuyển động, font lớn và kết nối chậm. Mốc kỳ vọng để thử: nhận ra Noel trong một giây, hiểu hành động trong ba giây, phản hồi dưới tay ở khung hình kế tiếp; ghi lại kết quả thay vì coi đây là thành tích đã đạt.

**Xếp hạng đề xuất**

Đây là đánh giá sáng tạo theo mục tiêu **gửi bạn bè qua link, nhận ra Noel nhanh, một hành động có tác dụng rõ và lời chúc dễ đọc**; chưa phải thứ hạng từ thử nghiệm. O khác K ở nghi thức tháo gói và bề mặt giấy; P là lực và cộng hưởng; Q là hoàn thiện bề mặt dệt; R là trộn chất lỏng. Cả bốn không dùng quả cầu, cây thông hạt sáng, tuyết thành tên hoặc hành trình cuộn parallax.

| Hạng | Concept | Điểm thuyết phục nhất | Đánh đổi chính |
|---|---|---|---|
| **1** | **O — Gỡ nơ, mở một lời thương** | Dễ hiểu nhất khi mở link, thao tác có kết quả rõ, lời chúc là phần thưởng tự nhiên | Phải tránh cảm giác quảng cáo mở hộp và satin trông như cao su |
| **2** | **P — Rung một tiếng, Noel tới** | Noel rõ ngay, lực kéo có tính cách riêng, âm thanh hợp lý nếu người xem bật | Bản im lặng phải đủ thuyết phục; chất đồng và tiếng chuông dễ làm kém sang |
| **3** | **R — Khuấy một vòng ấm áp** | Dấu vết theo tay rất hợp web, thân mật và phù hợp lời hẹn bạn bè | Nhận diện Noel yếu hơn O/P; hiệu ứng chất lỏng cần kiểm soát tải |
| **4** | **Q — Đan thêm một chút thương** | Chất liệu khác biệt nhất, cảm giác chăm chút và ấm áp, bố cục cuối dễ đọc | Cử chỉ đan cần giải thích rõ; dễ thành ảnh khăn đẹp nếu phản hồi quá nhỏ |

**Chọn O để phát triển trước:** một nút nơ được tháo bằng tay, hai mép giấy mở, một lời chúc hiện ra. Nếu muốn nhấn mạnh chất tương tác và âm thanh hơn nữa, chọn P sau khi bản im lặng vượt qua kiểm chứng.
