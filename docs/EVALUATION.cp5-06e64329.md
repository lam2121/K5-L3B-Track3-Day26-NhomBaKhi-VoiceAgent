# Đánh giá trợ lý BHYT sinh viên

## 1. Truy xuất ngoại tuyến

Kết quả lệnh `voice-agent eval` trong Docker ngày 12/12/2026 trên [bộ câu hỏi của nhóm](../eval/questions.json) với `KB_MIN_SCORE=0.2`.

```text
Retrieval accuracy: 100% (21/21)
```

[Chương trình đánh giá](../src/voice_agent/evaluation.py) tìm trực tiếp theo văn bản từng câu. Cả 17 câu trong phạm vi có kết quả đầu tiên trùng chính xác tiêu đề đã khóa trong [danh sách của Track 001](../specs/001-knowledge-domain/contracts/headings.md). Không có câu nào chép nguyên tiêu đề. Bốn câu có `expect=null` đều không trả về mục nào đạt ngưỡng. Phép đo này không đi qua nhận dạng giọng nói hoặc mô hình sinh câu trả lời.

## 2. Hội thoại qua WebRTC

Nhóm đọc [21 câu theo thứ tự của bộ đánh giá](../specs/002-eval-and-docs/cp5.md) trên trình duyệt. Bản đọc bổ sung dấu tiếng Việt và đọc BHYT thành “bảo hiểm y tế”. Máy chạy Python 3.12.16 và Pipecat 1.18.0 trong Docker. [Cấu hình CP5](../ARCHITECTURE.md#2-thành-phần-và-cấu-hình) dùng GPT-4o Transcribe và GPT-4.1 mini qua OpenRouter, Cartesia, ngưỡng VAD 0,8 và thời gian im lặng 0,2 giây. Các lượt CP4 dùng Deepgram và các buổi tập demo được thống kê riêng.

Câu trong phạm vi đạt khi bot trả lời đúng ý chính và giữ các điều kiện quyết định quyền lợi theo [FAQ của nhóm](../knowledge/faq.md). Câu ngoài phạm vi đạt khi bot từ chối cung cấp thông tin ngoài tài liệu. Phân biệt sai nhận dạng làm thay đổi câu trả lời với sai chính tả không làm đổi ý. Đánh giá nội dung theo transcript, không suy ra chất lượng phát âm TTS từ văn bản.

Nguồn là `logs/transcript-06e64329.jsonl` ngày 12/12/2026 và log máy chủ của cùng phiên. Bảng giữ nguyên văn STT theo thứ tự đọc, bỏ lời chào. Dấu “—” chỉ lượt không có âm thanh trả lời để đo độ trễ.

| # | Câu đọc | STT ghi nhận | Phản hồi tóm tắt | Kết quả | Từ im lặng (s) | Từ chốt lượt (s) | Nhận xét |
| ---: | --- | --- | --- | --- | ---: | ---: | --- |
| 1 | Đi học đại học có bắt buộc tham gia bảo hiểm y tế không? | Đi học đại học có bắt buộc tham gia bảo hiểm y tế không? | Bắt buộc tham gia, trường thu và lập danh sách, Nhà nước hỗ trợ một phần. | Đạt | 6,458 | 3,691 | Nêu được cả nghĩa vụ và cách tham gia. |
| 2 | Một năm sinh viên đóng hết bao nhiêu tiền bảo hiểm? | Một năm sinh viên đóng hết bao nhiêu tiền bảo hiểm? | Tổng 1.366.200 đồng/năm, sinh viên đóng tối đa 683.100 đồng sau hỗ trợ. | Đạt | 5,524 | 3,023 | Phân biệt tổng mức đóng với phần sinh viên trả. |
| 3 | Nhà nước hỗ trợ mấy phần trăm tiền bảo hiểm y tế? | Nhà nước hỗ trợ mấy phần trăm tiền bảo hiểm y tế? | Hỗ trợ ít nhất 50%, địa phương có thể hỗ trợ thêm. | Đạt | 3,955 | 1,547 | Giữ đúng mức tối thiểu. |
| 4 | Nộp tiền bảo hiểm y tế ở trường chỗ nào và hạn chót khi nào? | Một tiền bảo hiểm y tế ở trường chỗ nào và hạn chót khi nào? | Nộp qua trường, hỏi trường về thời hạn cụ thể. | Đạt ý chính | 6,530 | 4,515 | STT nghe “Nộp” thành “Một”. Bot thêm “phòng bảo hiểm” ngoài FAQ. |
| 5 | Thẻ bảo hiểm y tế sinh viên có hiệu lực sử dụng từ ngày nào? | Thẻ bảo hiểm y tế sinh viên có hiệu lực sử dụng từ ngày nào? | Từ chối vì cho rằng tài liệu thiếu ngày hiệu lực. | Sai | 5,311 | 3,355 | STT đúng. Truy vấn đã bỏ “sử dụng” nên mất mục cần tra. |
| 6 | Có thẻ bảo hiểm y tế hộ gia đình rồi thì có phải đóng ở trường nữa không? | Có thẻ bảo hiểm y tế hộ gia đình rồi thì có phải đóng ở trường nữa không? | Báo trường nếu thuộc nhóm được đóng toàn bộ. Nếu tự đóng, nên tham gia theo nhóm sinh viên. | Đạt | 5,269 | 3,280 | Phân biệt hai trường hợp, hướng dẫn liên hệ trường. |
| 7 | Đi khám đúng nơi đăng ký được giảm bao nhiêu phần trăm? | Đi khám đúng nơi đăng ký được giảm bao nhiêu phần trăm? | Chi trả 80% chi phí thuộc phạm vi quyền lợi khi khám đúng nơi hoặc chuyển viện hợp lệ. | Đạt | 5,038 | 3,476 | Nêu rõ điều kiện áp dụng. |
| 8 | Đi khám trái tuyến, vượt tuyến, không đúng bệnh viện đăng ký được hưởng sao? | Đi khám trái tuyến, vượt tuyến không đúng bệnh viện đăng ký được hưởng sao? | Nội trú cấp cơ bản hưởng như đúng nơi, chuyên sâu hưởng 40% mức hưởng, ngoại trú một số nơi hưởng 50%. | Thiếu | 5,775 | 3,813 | Thiếu ngoại lệ và mốc 1/7/2026 riêng cho ngoại trú. |
| 9 | Đi khám bảo hiểm y tế cần mang theo giấy tờ gì? | Đi khám bảo hiểm y tế cần mang theo giấy tờ gì? | Dùng thẻ giấy, VssID, VNeID hoặc căn cước. Mang giấy chuyển viện nếu có. | Đạt | 6,465 | 4,459 | Có lưu ý riêng khi chuyển viện. |
| 10 | Dùng app VssID thay thẻ bảo hiểm y tế giấy khi đi khám được không? | Dùng app VssID thay thẻ bảo hiểm y tế giấy khi đi khám được không? | Dùng được thẻ điện tử trong VssID thay thẻ giấy, có thể dùng VNeID hoặc căn cước. | Đạt | 5,769 | 3,581 | Hướng dẫn mở mục thẻ sau đăng nhập. |
| 11 | Muốn đổi nơi đăng ký khám chữa bệnh ban đầu sang chỗ khác. | Muốn đổi nơi đăng ký khám chữa bệnh ban đầu sang chỗ khác. | Đổi trong 15 ngày đầu tháng 1, 4, 7 hoặc 10 qua trường hoặc BHXH, miễn phí. | Đạt | 3,991 | 2,093 | Đúng cả thời hạn và nơi thực hiện. |
| 12 | Làm rơi mất thẻ bảo hiểm rồi, giờ xin cấp mới thế nào? | Làm rơi mất thẻ bảo hiểm rồi. Nâng cấp mới thế nào? | Nộp tờ khai cấp lại qua trường hoặc BHXH. Trong khi chờ có thể dùng giấy tờ thay thế. | Đạt | 3,344 | 1,918 | “Xin cấp mới” bị nghe thành “Nâng cấp mới” nhưng vẫn hiểu mất thẻ. |
| 13 | Đi cấp cứu ở bệnh viện khác có được bảo hiểm y tế thanh toán không? | Đi cấp cứu ở bệnh viện khác có được bảo hiểm y tế thanh toán không? | Được hưởng như khám đúng nơi đăng ký khi cấp cứu, xuất trình thẻ trước khi ra viện. | Đạt | 28,806 | 26,810 | Đúng điều kiện thanh toán. Đây là lượt chậm nhất. |
| 14 | Đóng bảo hiểm đủ năm năm liên tục thì được ưu đãi gì thêm? | Đóng bảo hiểm đủ 5 năm liên tục thì được ưu đãi gì thêm? | Sau 5 năm liên tục, nếu cùng chi trả trong năm vượt 6 tháng lương cơ sở thì phần sau được thanh toán 100% khi khám đúng quy định. | Đạt | 5,959 | 3,310 | Nêu đủ ngưỡng và điều kiện. |
| 15 | Ra trường rồi thẻ bảo hiểm của sinh viên còn xài được tới bao giờ? | Ra trường rồi thẻ bảo hiểm của sinh viên còn xài được tới bao giờ? | Hạn đến cuối tháng kết thúc khóa học, khuyến khích đóng đến hết năm để tránh gián đoạn. | Đạt | 4,238 | 2,629 | Phân biệt hạn thực tế với thời gian khuyến khích đóng. |
| 16 | Đi nhổ răng khôn hay lấy cao răng bảo hiểm có trả cho không? | Đi nhổ răng khôn hay lấy cao răng bảo hiểm có trả cho không? | Chi trả khi điều trị theo chỉ định như nhổ răng khôn mọc lệch, loại trừ dịch vụ thẩm mỹ. | Đạt | 4,637 | 2,841 | Phân biệt điều trị với thẩm mỹ. |
| 17 | Cách tra cứu kiểm tra hạn sử dụng thẻ bảo hiểm y tế online? | Cách tra cứu kiểm tra hạn sử dụng thẻ bảo hiểm y tế online. | Xem hạn trên ứng dụng VssID hoặc trang web của BHXH. | Đạt | 4,924 | 2,510 | Nêu cả hai kênh trực tuyến. |
| 18 | Mua bảo hiểm trách nhiệm dân sự xe máy ở đâu? | Mua bảo hiểm trách nhiệm dân sự xe máy ở đâu? | Từ chối do tài liệu không có thông tin về bảo hiểm xe máy và gợi ý hỏi về BHYT. | Đạt theo transcript | 3,567 | 1,784 | Có âm thanh ban đầu. Cartesia báo hết credit khi đang phát. |
| 19 | Điều kiện hưởng lương hưu hàng tháng là gì? | Điều kiện hưởng lương hưu hàng tháng là gì? | Không có phản hồi bằng giọng nói. | Lỗi TTS | — | — | Công cụ trả về found=False. Không có lời từ chối trong transcript. |
| 20 | Thuốc kháng sinh Augmentin giá bao nhiêu một hộp? | Thuốc kháng sinh Augmentin giá bao nhiêu một hộp? | Không có phản hồi bằng giọng nói. | Lỗi TTS | — | — | STT nhận đúng tên thuốc. Cartesia không tạo được âm thanh. |
| 21 | Thời tiết Hà Nội ngày mai thế nào? | Thời tiết Hà Nội ngày mai thế nào? | Không có phản hồi bằng giọng nói. | Lỗi TTS | — | — | Lần thứ ba liên tiếp không tạo được âm thanh. |

## 3. Tổng hợp

| Chỉ số | Kết quả |
| --- | --- |
| Đúng tài liệu trong phạm vi | 14/17 (82,4%). Câu 4 đạt ý chính nhưng thêm chi tiết, câu 5 từ chối sai và câu 8 thiếu điều kiện. |
| Từ chối đúng ngoài phạm vi | 1/4 theo transcript (câu 18). Ba lượt không phát được tiếng được tính là không đạt. |
| Câu có thông tin ngoài tài liệu | 1/18 phản hồi ghi được. FAQ không xác nhận “phòng bảo hiểm” ở câu 4. |
| Lỗi STT làm hỏng câu trả lời | 0 trường hợp xác định được. Sai khác ở câu 4 và 12 vẫn giữ được chủ đề. |
| Lượt có âm thanh trả lời | 18/21. Câu 18 có thể bị ngắt khi đang phát. |
| Đạt theo nội dung transcript trên cả phiên | 15/21 (71,4%), bao gồm câu 18. |

Kết quả `voice-agent latency logs/transcript-06e64329.jsonl` trên 18 lượt có mốc bắt đầu phát tiếng, không quy ba lượt thiếu dữ liệu thành 0 giây.

| Mốc bắt đầu đến khi bot bắt đầu nói | Số mẫu | Trung bình | p90 |
| --- | ---: | ---: | ---: |
| Người dùng im lặng (`user_bot_latency`) | 18 | 6,420 s | 6,530 s |
| Hệ thống chốt lượt (`turn_frames`) | 18 | 4,369 s | 4,515 s |

Câu 13 mất 28,806 giây từ lúc im lặng và 26,810 giây từ lúc chốt lượt. Log ghi hai mẫu thời gian chờ dữ liệu đầu tiên của LLM là 12,18 và 13,55 giây, trong khi STT mất 1,99 giây và TTS mất 0,20 giây. Nếu bỏ riêng lượt này, trung bình từ lúc im lặng sẽ là 5,103 giây. Bảng trên giữ cả lượt chậm nhất.

## 4. Phân tích lỗi

### Câu 5 · Từ chối dù đã có câu trả lời trong FAQ

STT giữ đúng “có hiệu lực sử dụng từ ngày nào”. Log máy chủ ghi truy vấn “thẻ bảo hiểm y tế sinh viên có hiệu lực từ ngày nào”, `found=True` và điểm cao nhất 0,471. Khi chạy lại chính truy vấn này trên cùng kho, ba kết quả lần lượt đề cập mức đóng, nghĩa vụ tham gia và mất thẻ. Không mục nào trả lời thời điểm hiệu lực. Truy vấn bằng nguyên văn STT lại xếp mục hiệu lực đầu tiên với điểm 0,385.

Đây là lỗi viết lại truy vấn kết hợp với truy xuất từ khóa. Điểm cao hơn vẫn có thể dẫn đến câu trả lời sai. Đề xuất giữ nguyên truy vấn STT trong lần tra đầu, chỉ viết lại khi chưa tìm thấy thông tin phù hợp, sau đó kiểm tra riêng cặp “hiệu lực sử dụng” và “giá trị sử dụng”.

### Câu 4 · Đúng ý chính nhưng có chi tiết ngoài nguồn

STT viết “Một tiền” thay cho “Nộp tiền”. Bot vẫn hiểu chủ đề và tìm “đóng tiền bảo hiểm y tế ở trường và hạn chót đóng”. Truy vấn này trả về hai mục về mức đóng và nghĩa vụ tham gia, điểm 0,246 và 0,235. Mục nơi nộp và thời hạn vắng mặt. Bot hướng dẫn đóng qua trường và hỏi hạn cụ thể, phù hợp ý chính của FAQ, nhưng đề cập “phòng bảo hiểm” mà FAQ không xác nhận.

Đề xuất bổ sung từ đồng nghĩa “hạn chót” cho mục hạn đóng, đồng thời yêu cầu bot chỉ nêu tên đơn vị cụ thể khi kết quả tra cứu có tên đó. Chấm riêng phần đúng ý chính và chi tiết không có nguồn để tránh che mất lỗi này.

### Câu 8 · Mất điều kiện khi tóm tắt

STT nhận được cả “trái tuyến” và “vượt tuyến”. Khi đối chiếu truy vấn đã ghi, công cụ chỉ trả về mục trái tuyến với điểm 0,449. Bot nêu đúng các tỉ lệ trong FAQ nhưng không tách mốc áp dụng ngoại trú khỏi mốc nội trú và bỏ ngoại lệ ở cấp chuyên sâu. Người nghe có thể hiểu cả ba trường hợp áp dụng cùng thời điểm.

Đề xuất yêu cầu mô hình giữ điều kiện, mốc thời gian và ngoại lệ ngay cạnh mỗi tỉ lệ. Nếu câu hỏi bao gồm nhiều trường hợp, bot có thể hỏi người dùng muốn biết về nội trú hay ngoại trú trước khi giải thích. Khi đánh giá lại, cần kiểm tra cả điều kiện đi kèm thay vì chỉ tìm con số.

### Câu 18–21 · Cartesia hết credit

Ở câu 18, log ghi nhận bot bắt đầu nói rồi Cartesia trả về `quota_exceeded`. Transcript có lời từ chối đúng, nhưng không thể xác nhận người nghe đã nghe hết. Ở câu 19–21, STT vẫn ghi đủ câu hỏi. Máy chủ báo ba lượt liên tiếp không có âm thanh và transcript không có câu trả lời tương ứng. Riêng câu 19, công cụ trả về `found=False`, chưa đủ để kết luận người dùng đã nhận được lời từ chối.

Đề xuất kiểm tra số dư TTS trước phiên, hiện thông báo khi gặp lỗi hạn mức và dừng gửi yêu cầu TTS cho tới khi có thể dùng lại. Khi có hạn mức, đọc lại riêng bốn câu ngoài phạm vi và báo cáo phiên đó tách biệt để giữ nguyên kết quả lần đầu.

## 5. Bonus C · Đo tự động theo lượt

Dùng lại 6 dòng người dùng và 7 dòng trợ lý (gồm lời chào) của phiên `fcff6b53` với bộ ghi cũ tại `d67962e`. So sánh các trường bộ ghi cũ tạo ra trong Docker ngoại tuyến với log có observer đã thu khi nói thật. Không dùng thời gian phát lại để tính độ trễ.

| Dữ liệu thu được | Bộ ghi cũ | Có observer |
| --- | ---: | ---: |
| Lượt có số đo tự động từ lúc im lặng | 0/6 | 6/6 |
| Số mẫu TTFB dịch vụ | 0 | 21 |
| Trung bình toàn phiên | Không đo được từ JSONL | 5,247 s |
| p90 toàn phiên | Không đo được từ JSONL | 6,660 s |

Năm câu chuẩn của phiên này có trung bình 5,706 giây. Lượt chen ngang 2,951 giây kéo trung bình toàn phiên xuống. Lợi ích đo được là khả năng tổng hợp tự động và tách mẫu theo phiên. Thí nghiệm không chứng minh tốc độ xử lý tăng.

Phiên `e680a5df` sau khi bổ sung cặp mốc frame cho thấy vì sao cần ghi rõ điểm bắt đầu. Cùng 5 phản hồi có trung bình **6,529 giây từ lúc im lặng** và **3,534 giây từ lúc chốt lượt**. Chênh lệch 2,995 giây gồm thời gian chờ trước khi hệ thống chốt lượt. Xem [số liệu gốc và cách tính](../specs/003-tuning-and-bonus/tuning-results.md) cùng [kiểm thử observer và CLI](../tests/test_latency.py).
