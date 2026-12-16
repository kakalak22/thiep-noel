**Mình khuyên chọn S — “Bơm một bụng vui”.** Người nhận giữ một nút, ông Noel vinyl từ xẹp lép thành tròn vo rồi nhường chỗ cho lời chúc. Trò đùa nằm ngay trong hình dáng, dễ hiểu khi mở link và vẫn có tác dụng khi tắt tiếng. **V** là lựa chọn thứ hai nếu ưu tiên vẻ thanh lịch và nhịp đọc nhanh.

Điểm cần nhìn thẳng: **khác công nghệ chưa chắc đã khác trải nghiệm.** Thêm camera vào cây thông hay đổi tuyết thành một loại hạt khác vẫn có thể lặp ý cũ. Bốn hướng này đổi đồng thời **động từ của người nhận, chất liệu phản hồi và hình ảnh trung tâm**. Camera có thể tăng ma sát; trò chơi có thể che mất tình cảm; sự tối giản có thể trượt thành thiệp chung chung. Các rủi ro ấy phải được kiểm chứng trước khi chọn hướng dựng.

**Nguyên tắc chung**

- Đây là đề xuất sáng tạo và storyboard, không phải mã triển khai. Mục tiêu: bạn bè mở link mạng xã hội, nhận ra Noel ngay, hiểu một hành động và đến lời chúc nhanh.
- Toàn màn hình dọc, mobile-first; một hình ảnh trung tâm và một hành động chính trong mỗi hướng. Nhịp dưới đây tính khi người nhận thao tác ngay; không ép đợi hết hoạt cảnh. Riêng thời gian quyết định/cấp quyền camera không thể hứa trước.
- Tên lấy từ `?to=`, chỉ ghi bằng `textContent`; `{Tên}` là vị trí thay thế trong lời chúc. Tên luôn là chữ thật, không đưa vào ảnh camera, texture, dấu sáp hoặc bánh. Thiếu tên dùng “cậu”; thử tên dài, nhiều dấu, ký tự đặc biệt và cho phép xuống dòng.
- “Đọc lời chúc” luôn ở vị trí dễ chạm, kể cả lúc chờ quyền camera hoặc đang chơi. Lời chúc cuối đứng yên trên nền sạch, cỡ mục tiêu 18–20 px, giãn dòng thoáng; cho cuộn tự nhiên khi màn hình thấp hoặc người dùng tăng cỡ chữ. Cuộn không điều khiển cảnh.
- Âm thanh mặc định tắt. Nếu triển khai, nút “Bật tiếng” là lựa chọn phụ, chỉ phát sau thao tác phù hợp; hình ảnh tự giải thích toàn bộ diễn biến. Mockup bỏ nút âm thanh để tập trung vào hành động chính.
- Tôn trọng `prefers-reduced-motion`: S chuyển sang ông Noel đã phồng, T dùng bản in tĩnh sau chụp, U cho chạm nhận bánh thay việc đuổi bắt, V hiện dấu sáp hoàn chỉnh sau chạm. Không rung máy, không chớp trắng, không yêu cầu xoay người hoặc lắc điện thoại.
- Khi dựng vẫn giữ một file HTML/CSS/JS tự chứa, API trình duyệt trực tiếp, tài nguyên hình nhúng sẵn; không thêm thư viện/CDN. Google Fonts là tài nguyên ngoài duy nhất. T không dùng dịch vụ xử lý ảnh, mô hình AI hay nhận diện khuôn mặt.
- Mỗi mockup ngang **3:2**, gồm đúng ba điện thoại **mở đầu → cao trào → lời chúc**, dùng tên **Lan**. Ảnh chỉ minh họa các trạng thái; không chứng minh độ mượt, khả năng cấp quyền hay độ dễ dùng. Hai câu chúc trong ảnh khớp phần nội dung dưới đây.

**Bản đồ khác biệt với K–R**

| Concept mới | Hành động làm đổi cảnh | Chất liệu trung tâm | Hình ảnh trung tâm | Điểm tách khỏi tám hướng cũ |
|---|---|---|---|---|
| **S · hài hước** | Giữ van bơm để tăng thể tích | Vinyl hàn bóng, ruột khí | Ông Noel bơm hơi tròn vo | Biến dạng nhân vật bằng khí; không xoay cầu, thắp cây, rung chuông hay tháo gói |
| **T · camera** | Bấm chụp để biến khoảnh khắc hiện tại thành bản in | Mực tram hai màu trên giấy in | Chân dung người nhận | Lấy nội dung từ camera; không dùng hạt dựng tên, phong cảnh cuộn hay bóc giấy |
| **U · trò chơi dưới 20 giây** | Rê khay để hứng ba vật rơi | Bánh gừng nướng xốp và đường icing | Ba người bánh gừng | Điều khiển vị trí và bắt vật; khác khuấy chất lỏng của R dù cùng gợi chuyện ăn uống |
| **V · tối giản thanh lịch** | Đóng dấu để ép nổi họa tiết | Sáp đỏ đặc, mặt dấu sứ | Một dấu sáp nhựa ruồi | Tạo một vết in mới; không mở phong bì hay gỡ lớp bọc như O |

Khác biệt ở đây là **cơ chế và hình tượng**, không đòi mỗi concept phát minh một cử chỉ cảm ứng chưa từng có. Chạm và kéo vẫn là ngôn ngữ dùng chung; thứ phải khác là điều người nhận cảm thấy mình vừa làm.

---

**S — Bơm một bụng vui**  
*Cậu bơm một chút, ông Noel vui căng cả bụng.*

**Moodboard**

- **Bảng màu:** kem bơ `#FFF2CD`, đỏ cà chua `#D83E35`, xanh thông `#164B3B`, mực tối `#24312B`, vàng mật `#F5BD45`.
- **Chữ:** Be Vietnam Pro 700 cho câu mở, 600 cho tên, 400/500 cho hướng dẫn và lời chúc. Nét đầy, đọc rõ, không dùng font hoạt hình làm mất dấu.
- **Chất liệu, ánh sáng:** đồ chơi ông Noel bằng vinyl hàn bóng, có vài nếp gập lớn ở bụng và vành hàn mảnh. Râu trắng cũng là cao su đúc; không thêm bề mặt len, nhung hay satin. Ánh sáng studio mềm, bóng tiếp xúc gọn.
- **Bố cục:** một ông Noel giữa nền kem, một ống ngắn nối tới nút bơm xanh trong tầm ngón cái. Khung đầu đã có mũ đỏ, râu trắng, ủng đen: nhận diện Noel không cần phong cảnh.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** ông Noel đồ chơi hơi xẹp, bụng gập, chóp mũ rũ một cách ngộ nghĩnh. “Ông Noel hơi xìu”; nhãn “Gửi Lan”; nút “Giữ để bơm vui”.
2. **Tương tác · khoảng 2–4 giây:** giữ nút tổng cộng khoảng hai giây làm bụng căng liên tục, nếp gập mở ngay theo thời gian giữ, hai tay dần dang ra. Thả giữa chừng thì giữ nguyên độ phồng; có thể giữ tiếp, không phải làm lại. Chạm “Bơm giúp mình” là đường thay thế cho người khó giữ lâu.
3. **Cao trào · khoảng 4–6 giây:** bụng thành một khối tròn hơi quá khổ so với đôi ủng bé xíu; mũ nghiêng và mắt mở tròn. “Vui căng rồi!” hiện trên khoảng kem. Chỉ nảy nhẹ một nhịp; không nổ, không phụt mảnh đồ chơi.
4. **Lời chúc · từ khoảng giây 6:** ông Noel nhỏ lại ở phần trên, ống bơm biến mất. “Lan ơi,” và hai câu chúc hiện phía dưới; nhân vật đứng yên, vẫn giữ vẻ đắc ý.

**Tương tác và sức mạnh web**

Thời gian giữ điều khiển trực tiếp thể tích giả lập, vị trí tay và độ mở nếp vinyl; người nhận thấy từng chút khí làm nhân vật đổi hình. Không dựa vào lực nhấn vì màn hình không cần đo áp lực. Canvas 2D với các hình trạng thái nội suy và vài mảng phản sáng là đủ; không bắt buộc dựng 3D. Âm thanh tùy chọn là tiếng bơm ngắn và một tiếng cao su “ụt” nhẹ khi đủ căng, được tạo tại máy.

Giá trị của web nằm ở việc **có thể dừng giữa chừng và nhìn thấy ông Noel đang phồng dở**, thay vì chạm để phát một clip hoàn chỉnh.

**Lời chúc**

> {Tên} ơi, chúc cậu Noel này cười nhiều và ngủ thật ngon. Hẹn một bữa, mình kể tiếp mấy chuyện nhảm nhé!

**Điều giữ cho nó không rối**

Một nhân vật, một van bơm, một trò đùa hình thể. Không thanh phần trăm, thang áp suất, nhiều nút hay dàn nhân vật phụ. Trò đùa nhắm vào đồ chơi bơm hơi; tránh lời bình về cơ thể người thật. Khi đọc lời chúc, mọi chuyển động dừng.

**Rủi ro và cách giảm**

Vinyl kéo giãn đồng đều dễ giống phóng to ảnh; mô phỏng vải/khí thật lại quá nặng. Chỉ nội suy vài mốc hình dáng có chủ ý: bụng lớn, tay mở, ủng gần như giữ kích thước, nếp gập giảm. Phản sáng vẽ sẵn theo từng mốc; không phản chiếu thời gian thực. Bản nhẹ đổi qua ba hình chính theo tiến độ, vẫn phản hồi trong lúc giữ. Không dùng video nền hoặc vật lý thân mềm.

**Giả định cần kiểm chứng:** người xem có bật cười vì dáng đồ chơi, hay thấy ông Noel đang gặp nạn? Cho năm người xem mở đầu trong một giây, rồi thử im lặng toàn bộ. Hỏi cảm xúc đầu tiên và họ nghĩ nút làm gì. Nếu phải nghe tiếng mới hiểu, hoặc nhiều người thấy lo lắng, sửa tư thế/mắt và nếp xẹp trước khi thêm hiệu ứng.

**Mockup:** [img/s.png](img/s.png).

---

**T — Noel có mặt cậu**  
*Cậu bấm chụp, một khoảnh khắc thường ngày thành tấm in Noel.*

**Moodboard**

- **Bảng màu:** xanh thông sâu `#143F35`, giấy kem `#F5EBD8`, mực đỏ son `#CE493B`, mực xanh `#19382F`, vàng trầm `#C5A76B`.
- **Chữ:** Be Vietnam Pro 700 cho câu mở, 600 cho tên, 400/500 cho thân bài. Chất in nằm trong ảnh, chữ giao diện luôn sắc nét.
- **Chất liệu, ánh sáng:** bản in risograph giả lập, chấm tram đủ lớn và hai lớp mực đỏ–xanh lệch rất nhẹ ở mép hình. Giấy in có mép xơ ngắn; không có gói quà, nơ, vỏ phong bì hoặc lớp giấy cần mở.
- **Bố cục:** một khung chân dung dọc trên nền xanh; mũ Noel đỏ cố định ở mép trên, hai lá nhựa ruồi nhỏ ở góc. Khung không bám mặt, không cần nhận diện. Lời chúc nằm ngoài bản in.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** “Noel có mặt cậu”; khung trống ghi “Gửi Lan”, mũ đỏ đã có sẵn. Hai lựa chọn rõ: “Bật camera” và “Dùng hình có sẵn”. Dòng ngắn “Ảnh chỉ ở trên máy cậu” giải thích trước khi xin quyền.
2. **Chuẩn bị · thời lượng do người nhận quyết định:** chỉ xin dùng camera phía trước sau khi họ bấm “Bật camera”; không xin micro. Khi có hình, xem trực tiếp trong khung và nút chính đổi thành “Chụp tấm Noel”. Người nhận có thể chọn hình có sẵn ngay cả khi đang chờ; không buộc hoàn tất hộp thoại quyền mới có lối tiếp.
3. **Tương tác và cao trào · khoảng 0–3 giây sau bấm chụp:** lấy một khung hình hiện tại, đóng băng ảnh; một đường in chạy xuống biến ảnh thành mảng mực tram đỏ–xanh. Không chớp trắng. Khi in xong hiện “Có cậu, đủ Noel!”; camera dừng sau khi lấy khung hình. **Nếu không cấp quyền, không có camera hoặc không muốn chụp:** dùng ngay minh họa tuần lộc có sẵn được nhúng trong thiệp; nút đổi thành “In tấm Noel”, cùng biến đổi mực và cùng lời chúc.
4. **Lời chúc · khoảng 3–5 giây sau bấm chụp/in:** bản in nhỏ lại ở phần trên; “Lan ơi,” và hai câu chúc xuất hiện trên nền xanh sạch. Không tự lưu ảnh, không yêu cầu chia sẻ để kết thúc.

**Tương tác và sức mạnh web**

Camera đưa **hiện tại của người nhận** vào thiệp, thay vì chỉ thay một tên. `getUserMedia` cần ngữ cảnh an toàn như HTTPS và quyền người dùng; yêu cầu có thể bị từ chối hoặc không được trả lời, nên đường “Dùng hình có sẵn” phải luôn hoạt động. Không hứa mọi trình duyệt mạng xã hội đều dùng được camera. Đây là giới hạn được mô tả trong [tài liệu getUserMedia của MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia).

Canvas 2D có thể lấy khung từ video qua [drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage); chỉ xử lý ảnh sau bấm chụp. Xử lý tại máy, không tải lên máy chủ, không lưu bền, không phân tích mặt. Mũ nằm cố định trong khung để người xem tự căn; không hứa đội đúng đầu bằng AR. Dừng luồng khi chụp xong, bỏ qua hoặc rời trang; nếu quyền đến muộn sau khi đã chọn hình sẵn, không mở lại camera.

Tên và lời chúc vẫn là lớp chữ giao diện riêng, chỉ nhận dữ liệu bằng `textContent`; không vẽ tên lên Canvas. Quy tắc “ảnh chỉ ở trên máy” là cam kết phải được kiểm tra khi triển khai, không phải điều storyboard đã chứng minh.

**Lời chúc**

> {Tên} ơi, mong Noel này cậu có nhiều khoảnh khắc muốn giữ lại. Bữa nào gặp, mình chụp chung một tấm nhé!

**Điều giữ cho nó không rối**

Một khung, một lần chụp, một bản in. Không bộ lọc để chọn, không sticker bay, không album, không đếm ngược tạo áp lực. Nhánh hình sẵn có cùng giá trị cảm xúc; tránh cách gọi “bản kém hơn”. Ảnh chân dung trong mockup là nhân vật hư cấu minh họa nhánh camera, không phải ảnh thật của Lan.

**Rủi ro và cách giảm**

Camera và bộ lọc chạy liên tục vừa nóng máy vừa gây chờ. Giữ xem trước ở độ phân giải vừa đủ, không xử lý tram theo từng khung video; chỉ chuyển một ảnh chụp, giảm kích thước vùng xử lý. Chấm tram lớn để tránh nhiễu; máy yếu dùng hai mức màu phẳng. Khi đã có bản in, giải phóng camera và dừng vòng vẽ. Không đưa thư viện nhận diện hoặc dịch vụ ảnh ngoài vào file.

**Giả định cần kiểm chứng:** bạn bè có muốn bật camera khi đang mở link trong chỗ đông người, buổi tối hoặc chưa sẵn sàng lên hình? Thử lời mời với năm người trong bối cảnh mở link thật, ghi nhận chọn camera/hình sẵn/bỏ qua và thời gian đến lời chúc. Thử cả nhánh từ chối và bỏ mặc hộp quyền trên iOS/Android. Nếu đa số tránh camera, T vẫn chạy được nhưng lý do chọn nó làm hướng chủ lực yếu đi.

**Mockup:** [img/t.png](img/t.png).

---

**U — Hứng chút ngọt cuối năm**  
*Rê một chiếc khay, hứng ba bạn bánh và một lời chúc ngọt.*

**Moodboard**

- **Bảng màu:** đỏ anh đào sâu `#702D38`, bánh gừng `#BD7B45`, đường kem `#FFF1D8`, men xanh thông `#235244`, mực nâu `#34251F`.
- **Chữ:** Be Vietnam Pro 700 cho câu mở và phản hồi, 600 cho tên, 400/500 cho lời chúc. Tiến độ nhỏ dùng cùng họ chữ, không dựng bảng điểm arcade.
- **Chất liệu, ánh sáng:** bánh gừng nướng có lỗ xốp lớn vừa đủ, đường icing nổi màu trắng, hai cúc áo đỏ; khay men xanh mỏng. Ba bánh đều là người bánh gừng, không dựng thêm cả tiệm bánh.
- **Bố cục:** vùng chơi trống trên nền đỏ, một bánh rơi mỗi lúc, khay ở nửa dưới. Nhân vật bánh gừng cùng đỏ–xanh và câu mở nhận diện Noel ngay; không cần cây thông, tuyết hoặc đồ uống.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** “Hứng ba bạn bánh nhé”; nhãn “Gửi Lan”; một bạn bánh chờ ở phía trên, khay trống phía dưới, tiến độ “0/3”. Hướng dẫn “Rê khay để hứng bánh”. Chưa đếm thời gian khi người nhận còn đọc.
2. **Tương tác · khoảng giây 2–10:** lần rê đầu bắt đầu lượt chơi. Rê ngang ở dải điều khiển dưới khay để khay bám vị trí ngón tay; lần lượt hứng ba bánh lớn rơi chậm từ các vị trí khác nhau. Chạm một vị trí trên dải cũng đưa khay tới đó. Chỉ một bánh đang rơi; bánh đã hứng nằm yên trên khay.
3. **Cao trào · khoảng giây 10–12:** khi đủ ba bánh, khay nảy xuống rất nhẹ theo lần đáp cuối, “3/3” đổi thành “Đủ ngọt rồi!”. **Lượt chơi tối đa 10 giây hoạt động kể từ lần rê đầu**; nếu chưa đủ, những bạn bánh còn lại tự bước vào khay để đi tới cùng đoạn kết. Hụt bánh không mất mạng, không có màn thua hoặc bắt chơi lại. Đồng hồ dừng khi trang bị ẩn.
4. **Lời chúc · khoảng giây 12–15 nếu chơi ngay:** khay ba bánh thu gọn ở phần trên, hết vật rơi và hết tiến độ. “Lan ơi,” cùng lời chúc xuất hiện. “Đọc lời chúc” luôn cho đến thẳng phần này.

**Tương tác và sức mạnh web**

Một trò chơi nhỏ có mục tiêu rõ: **đổi vị trí khay để làm vật rơi chạm khay**. Canvas 2D xử lý đường rơi và vùng chạm rộng, trong khi hướng dẫn, tiến độ và lời chúc là chữ thật. Không cần vật lý nảy phức tạp; cho phép khoảng sai số dễ chịu quanh mép khay để chơi một tay.

Phản hồi là bánh thật sự ở lại đúng chỗ đã bắt và khay thay tải theo số bánh. Có thể có tiếng “cộp” mềm nếu bật tiếng. Nút “Nhận bánh luôn” là đường thay thế cho người khó rê tay; chế độ giảm chuyển động dùng ba lần chạm nhận bánh tĩnh. Mốc dưới 20 giây áp dụng cho **một lượt đang chơi**, không tính thời gian người nhận chủ động dừng.

**Lời chúc**

> {Tên} ơi, chúc cậu Noel này có đủ ngọt ngào và thật ít lo toan. Hẹn cậu một buổi ăn bánh, nói chuyện linh tinh nhé!

**Điều giữ cho nó không rối**

Đúng ba bánh, một khay, một chỉ báo “0/3”. Không điểm thưởng, đồng hồ đỏ, bảng xếp hạng, nhiệm vụ hằng ngày hay phần thưởng bí mật. Không đánh giá kỹ năng; người hứng hụt cũng nhận nguyên lời chúc. Chỉ một đối tượng chuyển động mỗi thời điểm, không rải vụn bánh khắp màn hình.

**Rủi ro và cách giảm**

Vật rơi liên tục và vùng vẽ quá lớn có thể giật; điều khiển sát đáy dễ bị thanh cử chỉ hệ điều hành hoặc ngón tay che. Dùng vùng điều khiển cao hơn mép an toàn, dải chạm tách dưới khay, giữ bánh rơi trong vùng nhìn; giới hạn số đối tượng và dừng vòng vẽ khi kết thúc. Bản nhẹ dùng hình bánh nhúng nhỏ và chuyển vị trí đơn giản; không texture 4K, không bóng động. Cần kiểm tra rê ngang không làm trang bị cuộn hoặc giật.

**Giả định cần kiểm chứng:** ba lần hứng có vui vừa đủ, hay làm người nhận thấy mình đang làm bài tập để đọc thiệp? Thử lượt 6/8/10 giây với năm người; quan sát tay che gì, số lần hứng hụt và có bấm bỏ qua không. Nếu người xem quan tâm điểm số hơn lời chúc, giảm nhịp chơi và bỏ mọi tín hiệu thi đua; nếu phải giải thích mới biết rê khay, sửa hướng dẫn trước.

**Mockup:** [img/u.png](img/u.png).

---

**V — Đóng dấu một mùa an lành**  
*Một lần đóng dấu, để lại một lời dành riêng cho cậu.*

**Moodboard**

- **Bảng màu:** trắng ngà `#F7F3EA`, sáp đỏ rượu `#8B2838`, mực xanh thông `#243E34`, viền sáp `#B45962`, xám đá `#C6BBAA`.
- **Chữ:** Noto Serif 500/600 cho câu mở và tên; Be Vietnam Pro 400/500 cho hướng dẫn và lời chúc. Không chữ viết tay, không nghiêng mảnh, không chữ hoa giãn quá xa.
- **Chất liệu, ánh sáng:** một vũng sáp đỏ đặc có viền bất quy tắc nhẹ, ánh satin mỏng; dụng cụ đóng dấu bằng sứ trắng trơn. Ánh xiên thấp để nhìn thấy dấu nổi, không ánh vàng hào quang.
- **Bố cục:** khoảng trống ngà chiếm khoảng 70% màn hình. Vật thể nhỏ trên một trục chữ duy nhất, không phong bì, không thiệp lồng thiệp. Ngay khung đầu có câu “Một dấu Noel, gửi Lan” và một nhánh nhựa ruồi nhỏ để sự tối giản không xóa mất Noel.

**Kịch bản trải nghiệm**

1. **Mở đầu · 0–2 giây:** nền ngà, câu mở và nhánh nhựa ruồi tĩnh. Một vũng sáp đỏ còn nhẵn, dụng cụ sứ lơ lửng rất gần phía trên. “Chạm để in dấu” nằm sát vật thể.
2. **Tương tác · khoảng giây 2–3:** chạm xuống làm mặt dấu hạ xuống đúng điểm sáp, viền sáp tràn rộng một chút ngay khi tiếp xúc. Khi nhấc tay, dụng cụ nâng lên. Chạm ngắn đã đủ; không cần giữ lực, không phải xoay đúng hướng.
3. **Cao trào · khoảng giây 3–4:** lộ dấu nổi một nhánh nhựa ruồi và “24.12” nhỏ. “Dành riêng cho cậu” hiện trên nền sạch. Vết in đổi cách bắt sáng một lần, rồi đứng yên; không có giấy mở hoặc đồ vật bay ra.
4. **Lời chúc · từ khoảng giây 4:** dụng cụ sứ rời cảnh, dấu sáp nhỏ ở phần trên. “Lan ơi,” và hai câu chúc chiếm vùng đọc chính. Tên luôn là chữ thật bên ngoài sáp.

**Tương tác và sức mạnh web**

Người nhận **tạo vết in mới trên một bề mặt**, thấy trạng thái từ nhẵn → bị ép → lưu dấu. Chạm xuống và nhấc tay gắn với hai trạng thái ép/nâng, thay vì phát chuyển cảnh xa rời thao tác. Canvas 2D hoặc hình lớp nhúng kết hợp CSS có thể thay mặt sáp, dịch viền và bóng rất nhỏ; không cần mô phỏng chất lỏng hoặc WebGL.

Chất web ở đây là phản hồi vật liệu tại điểm chạm, không phải độ phức tạp kỹ thuật. Đây là hướng cố ý ít tương tác nhất; nếu cần một trải nghiệm phô diễn công nghệ thì V không phải lựa chọn mạnh. Tiếng đóng dấu ngắn là phụ, không có nhạc nền lặp.

**Lời chúc**

> {Tên} ơi, mong Noel này lòng cậu nhẹ và những ngày tới thật êm. Khi nào rảnh, mình gặp nhau nhé.

**Điều giữ cho nó không rối**

Một vết sáp, một họa tiết nhựa ruồi, một trục chữ. Không thêm dấu thứ hai, phong bì, tem thư, dây buộc, khung viền hay câu trích dẫn dài. Chữ lời chúc là thứ lớn và rõ nhất sau khi hoàn thành. Màu nhấn chỉ nằm ở sáp và ba quả nhựa ruồi nhỏ.

**Rủi ro và cách giảm**

Dấu nổi quá nhỏ sẽ mất chi tiết; bóng giả quá đậm dễ thành nút ứng dụng nổi hoặc ảnh trang sức. Chọn nhánh hai lá thật đơn giản, nét rộng, tương phản sáp có kiểm soát. Chỉ chuyển vài lớp đã vẽ sẵn, không dùng blur/bóng cập nhật toàn màn hình. Bản nhẹ đổi từ mặt sáp nhẵn sang hình dập sẵn sau chạm; font sẵn có vẫn phải đọc được khi Google Fonts chưa tải.

**Giả định cần kiểm chứng:** người nhận thấy đây là thiệp Noel hay một thư mời cưới/trang thương hiệu mỹ phẩm? Cho năm người xem khung đầu một giây và gọi tên dịp họ liên tưởng. Thử thao tác không giải thích để xem họ có chạm con dấu không. Nếu nhận diện sai, ưu tiên sửa nhánh nhựa ruồi và câu mở; nếu vết in không được chú ý, tăng kích thước dấu trước khi thêm trang trí.

**Mockup:** [img/v.png](img/v.png).

---

**Cơ sở chữ và phạm vi kiểm chứng**

Hai họ chữ đề xuất có khai báo bộ ký tự tiếng Việt trong metadata chính thức của Google Fonts: [Be Vietnam Pro](https://github.com/google/fonts/blob/main/ofl/bevietnampro/METADATA.pb) và [Noto Serif](https://github.com/google/fonts/blob/main/ofl/notoserif/METADATA.pb). Mockup là chỉ dẫn thị giác; font, khoảng cách dấu và độ tương phản cần xác nhận lại bằng chữ web thật.

Bộ prompt tạo ảnh được lưu tại [img/prompts.md](img/prompts.md), dùng **image_gen built-in**. Bốn ảnh có đủ ba nhịp nhưng không diễn tả mọi nhánh thay thế: đặc biệt T minh họa nhánh camera, U minh họa lượt hứng đủ ba bánh.

Các mốc thời gian và phương án nhẹ là mục tiêu thiết kế, chưa phải kết quả đo. Trước khi dựng hoàn chỉnh, thử trên điện thoại thật trong trình duyệt mạng xã hội, chế độ im lặng, giảm chuyển động, tăng cỡ chữ và mạng chậm. Mốc mong muốn: nhận ra Noel sau một giây, hiểu hành động sau ba giây, thấy phản hồi ngay tại thao tác và đọc được lời chúc không cần phóng to. Không coi ảnh đẹp là bằng chứng các mục tiêu này đã đạt.

**Xếp hạng đề xuất**

Đánh giá sáng tạo theo mục tiêu **link thiệp gửi bạn bè: vào nhanh, một hành động đáng nhớ, Noel rõ và lời chúc dễ đọc**. Đây chưa phải kết quả thử nghiệm; không cộng điểm chỉ vì dùng API phức tạp.

| Hạng | Concept | Điểm thuyết phục nhất | Đánh đổi chính |
|---|---|---|---|
| **1** | **S — Bơm một bụng vui** | Hài hước dễ hiểu, biến dạng bám thao tác, không cần quyền và kết nhanh | Nét mặt/độ phồng phải đủ duyên; làm quá dễ thành trò đùa ồn ào |
| **2** | **V — Đóng dấu một mùa an lành** | Ngắn, thanh lịch, vùng đọc sạch và chi phí đồ họa thấp | Tính khám phá ít; cần nhựa ruồi và câu mở đủ rõ để tránh giống thư mời |
| **3** | **U — Hứng chút ngọt cuối năm** | Có mục tiêu chơi rõ trong tối đa 10 giây hoạt động, phản hồi dễ cảm nhận | Có thể làm chậm lời chúc hoặc gây cảm giác thi đua; cần thử tay thật |
| **4** | **T — Noel có mặt cậu** | Cá nhân hóa bằng khoảnh khắc hiện tại, chất in khác biệt, có nhánh không cần quyền | Camera trong trình duyệt mạng xã hội và tâm lý ngại lên hình là ma sát lớn nhất |

**Chọn S để phát triển trước:** một lần giữ, một ông Noel phồng lên ngộ nghĩnh, rồi một lời chúc ngắn. Chọn V nếu ưu tiên vẻ điềm tĩnh. T đáng thử như hướng khám phá camera, nhưng chỉ nên nâng hạng sau khi cả nhánh camera và hình sẵn đều được người nhận đón nhận.

