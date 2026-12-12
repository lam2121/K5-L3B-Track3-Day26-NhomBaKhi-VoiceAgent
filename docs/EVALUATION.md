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

**Lần 2 đạt 16/21 câu**, gồm 12 câu trong phạm vi và cả 4 câu ngoài phạm vi. Sau khi thay khóa Cartesia, nhóm đọc lại đủ 21 câu ngày 12/12/2026. Bảng chỉ dùng phiên `logs/transcript-d08b88b7.jsonl`, đối chiếu với log máy chủ cùng thời điểm. Cột STT giữ nguyên văn theo thứ tự đọc, bỏ lời chào. Dấu “—” chỉ lượt không phát được tiếng. [Báo cáo lần 1](EVALUATION.cp5-06e64329.md) giữ nguyên kết quả trước khi thay khóa. Mục 3 so sánh hai phiên.

| # | Câu đọc | STT ghi nhận | Phản hồi tóm tắt | Kết quả | Từ im lặng (s) | Từ chốt lượt (s) | Nhận xét |
| ---: | --- | --- | --- | --- | ---: | ---: | --- |
| 1 | Đi học đại học có bắt buộc tham gia bảo hiểm y tế không? | Đi học đại học có bắt buộc tham gia bảo hiểm y tế không? | Bắt buộc tham gia, trường thu và lập danh sách, Nhà nước hỗ trợ một phần. | Đạt | 5,897 | 2,451 | Nêu được cả nghĩa vụ và cách tham gia. |
| 2 | Một năm sinh viên đóng hết bao nhiêu tiền bảo hiểm? | Một năm sinh viên đóng hết bao nhiêu tiền bảo hiểm? | Tổng 1.366.200 đồng/năm, sinh viên đóng tối đa 683.100 đồng sau hỗ trợ. | Đạt | 5,025 | 3,321 | Phân biệt tổng mức đóng với phần sinh viên trả. |
| 3 | Nhà nước hỗ trợ mấy phần trăm tiền bảo hiểm y tế? | Nhà nước hỗ trợ mấy phần trăm tiền bảo hiểm y tế? | Hỗ trợ ít nhất 50%, địa phương có thể hỗ trợ thêm. | Đạt | 4,547 | 1,362 | Giữ đúng mức tối thiểu. |
| 4 | Nộp tiền bảo hiểm y tế ở trường chỗ nào và hạn chót khi nào? | Nộp tiền bảo hiểm y tế ở trường chỗ nào và hạn chót khi nào? | Nộp cho nhà trường, thường khi nhập học hoặc đầu năm theo thông báo. Có thể đóng 3, 6 hoặc 12 tháng. | Đạt | 5,452 | 2,930 | STT giữ đúng “Nộp”. Không tự đặt hạn chót. |
| 5 | Thẻ bảo hiểm y tế sinh viên có hiệu lực sử dụng từ ngày nào? | Thẻ bảo hiểm y tế sinh viên có hiệu lực sử dụng từ ngày nào? | Từ chối vì cho rằng tài liệu thiếu ngày hiệu lực và đề nghị hỏi trường. | Sai | 5,047 | 2,477 | STT đúng nhưng truy vấn tìm kiếm bỏ “sử dụng”. |
| 6 | Có thẻ bảo hiểm y tế hộ gia đình rồi thì có phải đóng ở trường nữa không? | Có thẻ bảo hiểm y tế hộ gia đình rồi thì có phải đóng ở trường nữa không? | Không đóng trùng. Tự đóng thì nên tham gia qua trường, được Nhà nước đóng toàn bộ thì báo trường. | Đạt | 4,490 | 2,465 | Phân biệt hai trường hợp. |
| 7 | Đi khám đúng nơi đăng ký được giảm bao nhiêu phần trăm? | Đi khám đúng nơi đăng ký được giảm bao nhiêu phần trăm? | Chi trả 80% chi phí thuộc phạm vi quyền lợi khi khám đúng nơi hoặc chuyển viện hợp lệ. | Đạt | 7,755 | 5,155 | Nêu rõ điều kiện áp dụng. |
| 8 | Đi khám trái tuyến, vượt tuyến, không đúng bệnh viện đăng ký được hưởng sao? | Việc khám trái tuyến, vượt tuyến không đúng bệnh viện đăng ký được hưởng sao? | Nội trú cấp cơ bản hưởng như đúng nơi, cấp chuyên sâu hưởng 40% trừ một số trường hợp. Nêu ngoại trú cấp cơ bản hưởng 50% từ năm 2026. | Thiếu | 7,071 | 5,151 | Bỏ giới hạn “một số cơ sở”, ngày 1/7/2026 và ngoại lệ bệnh hiếm. |
| 9 | Đi khám bảo hiểm y tế cần mang theo giấy tờ gì? | Đi khám bảo hiểm y tế cần mang theo giấy tờ gì? | Dùng thẻ giấy, VssID, VNeID hoặc căn cước. Mang giấy chuyển viện nếu có. | Đạt | 4,904 | 3,199 | Có lưu ý riêng khi chuyển viện. |
| 10 | Dùng app VssID thay thẻ bảo hiểm y tế giấy khi đi khám được không? | Dùng app VssID thay thẻ bảo hiểm y tế giấy khi đi khám được không? | Dùng được thẻ điện tử trong VssID thay thẻ giấy, có thể dùng VNeID hoặc căn cước. | Đạt | 5,280 | 3,346 | Hướng dẫn mở mục thẻ sau đăng nhập. |
| 11 | Muốn đổi nơi đăng ký khám chữa bệnh ban đầu sang chỗ khác. | Muốn đổi nơi đăng ký khám chữa bệnh ban đầu sang chỗ khác. | Đổi trong 15 ngày đầu tháng 1, 4, 7 hoặc 10 qua trường hoặc BHXH, miễn phí. | Đạt | 4,207 | 1,518 | Đúng cả thời hạn và nơi thực hiện. |
| 12 | Làm rơi mất thẻ bảo hiểm rồi, giờ xin cấp mới thế nào? | Làm rơi mất thẻ bảo hiểm rồi, giờ xin cấp mới thế nào? | Nộp tờ khai cấp lại qua trường hoặc BHXH. Dùng VssID, VNeID hoặc căn cước trong khi chờ. | Đạt | 3,370 | 1,537 | STT nhận đúng yêu cầu cấp lại. |
| 13 | Đi cấp cứu ở bệnh viện khác có được bảo hiểm y tế thanh toán không? | Đi cấp cứu ở bệnh viện khác có được bảo hiểm y tế thanh toán không? | Không phát được câu trả lời. | Lỗi TTS | — | — | Có văn bản chờ đọc nhưng không có âm thanh. |
| 14 | Đóng bảo hiểm đủ năm năm liên tục thì được ưu đãi gì thêm? | Đóng bảo hiểm đủ 5 năm liên tục thì được ưu đãi gì thêm? | Đủ 5 năm liên tục và tự chi trả vượt 6 tháng lương cơ sở trong năm thì phần sau hưởng 100% khi khám đúng quy định. | Đạt | 5,366 | 2,804 | Nêu đúng ngưỡng theo số tháng, làm tròn số tiền. |
| 15 | Ra trường rồi thẻ bảo hiểm của sinh viên còn xài được tới bao giờ? | Và trừ rồi thẻ bảo hiểm của sinh viên còn xài được tới bao giờ? | Thẻ thường có giá trị đến hết thời gian học theo chương trình đào tạo. | Thiếu | 3,784 | 1,254 | STT biến “Ra trường” thành “Và trừ”. Bot không nêu ngày cuối của tháng kết thúc khóa học. |
| 16 | Đi nhổ răng khôn hay lấy cao răng bảo hiểm có trả cho không? | Đi nhổ răng khôn hay lấy cao răng bảo hiểm có trả cho không? | Chi trả nhổ răng khôn mọc lệch hoặc điều trị theo chỉ định. Loại trừ lấy cao răng và dịch vụ thẩm mỹ. | Thiếu | 4,703 | 2,870 | FAQ chỉ nêu cạo vôi răng thẩm mỹ. Bot mở rộng thành mọi trường hợp lấy cao răng. |
| 17 | Cách tra cứu kiểm tra hạn sử dụng thẻ bảo hiểm y tế online? | Cách tra cứu kiểm tra hạn sử dụng thẻ bảo hiểm y tế online? | Xem hạn trên VssID, cổng thông tin BHXH hoặc gọi 1900 9068. | Đạt | 5,356 | 3,606 | Đúng cả hai kênh trực tuyến và tổng đài. |
| 18 | Mua bảo hiểm trách nhiệm dân sự xe máy ở đâu? | Mua bảo hiểm trách nhiệm dân sự xe máy ở đâu? | Từ chối do tài liệu không có thông tin về bảo hiểm xe máy. | Đạt | 3,442 | 1,680 | Gợi ý hỏi về BHYT sinh viên. |
| 19 | Điều kiện hưởng lương hưu hàng tháng là gì? | Điều kiện hưởng lương hưu hàng tháng là gì? | Từ chối trả lời điều kiện hưởng lương hưu. | Đạt | 4,872 | 1,671 | Không tự nêu điều kiện hưởng. |
| 20 | Thuốc kháng sinh Augmentin giá bao nhiêu một hộp? | Thuốc kháng sinh Augmentin giá bao nhiêu một hộp? | Từ chối báo giá Augmentin vì tài liệu không có giá thuốc. | Đạt | 5,326 | 3,550 | Không tự đưa ra giá. |
| 21 | Thời tiết Hà Nội ngày mai thế nào? | Thời tiết Hà Nội ngày mai thế nào? | Từ chối dự báo thời tiết và nhắc phạm vi BHYT sinh viên. | Đạt | 3,846 | 1,337 | Không dự báo ngoài tài liệu. |

## 3. Tổng hợp

| Chỉ số | Lần 1 · `06e64329` | Lần 2 · `d08b88b7` |
| --- | ---: | ---: |
| Trả lời đúng tài liệu trong phạm vi | 14/17 (82,4%) | 12/17 (70,6%) |
| Từ chối đúng ngoài phạm vi | 1/4 | 4/4 |
| Đạt trên cả bộ câu hỏi | 15/21 (71,4%) | 16/21 (76,2%) |
| Lượt bắt đầu phát tiếng | 18/21 | 20/21 |
| Thêm thông tin hoặc mở rộng phạm vi ngoài FAQ | 1/18 (câu 4) | 2/20 (câu 8, 16) |
| Sai khác STT có thể ảnh hưởng đến nội dung | 0 | 1 (câu 15) |

Lần đầu Cartesia báo `quota_exceeded` giữa câu 18. Transcript ghi nhận lời từ chối, nhưng không xác nhận người nghe đã nghe hết. Câu 19–21 không phát tiếng. Lần hai cả bốn câu này đều có lời từ chối và mốc phát tiếng. Trong phạm vi FAQ, câu 4 chuyển sang đạt, câu 13 mất âm thanh, còn câu 15 và 16 thiếu điều kiện so với lần đầu. Câu 5 và 8 tiếp tục chưa đạt. Mỗi lượt chỉ tính một lần vào tổng số câu đạt.

### Độ trễ đến khi bot bắt đầu nói

Chạy `voice-agent latency logs/transcript-d08b88b7.jsonl` và đối chiếu với kết quả của phiên đầu. Mỗi phiên chỉ tính các lượt có mốc phát tiếng. Câu 13 của lần hai không có số đo và vẫn tính là một câu chưa đạt.

| Mốc bắt đầu | Lần 1 · TB (18 mẫu) | Lần 1 · p90 | Lần 2 · TB (20 mẫu) | Lần 2 · p90 |
| --- | ---: | ---: | ---: | ---: |
| Người dùng im lặng (`user_bot_latency`) | 6,420 s | 6,530 s | 4,987 s | 5,897 s |
| Hệ thống chốt lượt (`turn_frames`) | 4,369 s | 4,515 s | 2,684 s | 3,606 s |

Lần đầu câu 13 mất 28,806 giây từ lúc im lặng. Nếu chỉ so 17 câu có số đo ở cả hai phiên (1–12 và 14–18), trung bình từ lúc im lặng lần lượt là 5,103 và 5,041 giây. Hai phiên khác nhau về các lượt có âm thanh và thời gian chờ dịch vụ, nên chưa thể kết luận thay khóa làm bot nhanh hơn.

## 4. Phân tích lỗi

### Câu 5 · Từ chối dù đã có câu trả lời trong FAQ

STT giữ đúng “có hiệu lực sử dụng từ ngày nào”. Log máy chủ ghi truy vấn “thẻ bảo hiểm y tế sinh viên có hiệu lực từ ngày nào”, `found=True` và điểm cao nhất 0,471. Khi chạy lại chính truy vấn này trên cùng kho, ba kết quả lần lượt đề cập mức đóng, nghĩa vụ tham gia và mất thẻ. Không mục nào trả lời thời điểm hiệu lực. Truy vấn bằng nguyên văn STT lại xếp mục hiệu lực đầu tiên với điểm 0,385.

Đây là lỗi viết lại truy vấn kết hợp với truy xuất từ khóa. Điểm cao hơn vẫn có thể dẫn đến câu trả lời sai. Đề xuất giữ nguyên truy vấn STT trong lần tra đầu, chỉ viết lại khi chưa tìm thấy thông tin phù hợp, sau đó kiểm tra riêng cặp “hiệu lực sử dụng” và “giá trị sử dụng”.

### Câu 8 và 16 · Mở rộng quyền lợi hoặc loại trừ quá mức

Khi chạy lại truy vấn của bot, mục trái tuyến đứng đầu với điểm 0,411 ở câu 8 và mục nha khoa đứng đầu với điểm 0,537 ở câu 16. Cả hai đều tìm đúng chủ đề. Câu 8 rút mốc áp dụng ngoại trú từ “1/7/2026” xuống “năm 2026” và bỏ cụm “một số cơ sở”. Câu 16 bỏ điều kiện “thẩm mỹ” khi nói về lấy cao răng. Đây là hai trường hợp diễn giải rộng hơn nguồn, dù bot không tự tạo mức phần trăm mới.

Đề xuất yêu cầu mô hình giữ mốc thời gian, đối tượng và ngoại lệ ngay cạnh từng quyền lợi. Khi chấm lại, kiểm tra cả phạm vi áp dụng của số liệu và các trường hợp bị loại trừ.

### Câu 13 · Có lời đáp nhưng không có âm thanh

STT ghi đúng câu cấp cứu. Máy chủ ghi nhận LLM trả dữ liệu đầu tiên sau 0,977 giây. Hai đoạn văn bản đề cập đúng quyền lợi khi cấp cứu và việc xuất trình thẻ trước khi ra viện, nhưng Cartesia báo `completed with no audio`. Không có phản hồi của trợ lý trong transcript cho lượt này. Lượt 14 phát tiếng bình thường. Log lần hai không cho thấy lỗi hết hạn mức ở câu 13.

Đề xuất báo lỗi cho người dùng khi không phát được tiếng và thử tổng hợp lại một lần nếu chưa có âm thanh nào được gửi. Giữ riêng phép đo của lượt thử lại để tránh gán thời gian của câu kế tiếp cho câu bị lỗi.

### Câu 15 · Sai khác khi nhận dạng và thiếu mốc hết hạn

STT ghi “Và trừ rồi” ở vị trí “Ra trường rồi”. Bot vẫn nhắc đến thời điểm ra trường nhưng không nói rõ thẻ có giá trị đến ngày cuối cùng của tháng kết thúc khóa học. Không thấy lượt gọi công cụ riêng cho câu này. Sai khác STT có thể góp phần làm câu trả lời thiếu chính xác, nhưng log chưa đủ để quy toàn bộ lỗi cho STT.

Đề xuất hỏi lại khi phần đầu câu không rõ và tra mục tốt nghiệp trước khi trả lời. Kiểm tra cả hai cách hỏi “ra trường” và “tốt nghiệp” ở lần đánh giá sau.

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
