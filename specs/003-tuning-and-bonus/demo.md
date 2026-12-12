# Demo trợ lý BHYT sinh viên

Quay 1–2 phút, có màn hình, tiếng mic và tiếng bot. Dùng tai nghe để tránh tiếng vọng. Mở [voice client](http://localhost:7860/client/) và chọn cửa sổ trình duyệt để quay. Bật cả âm thanh ứng dụng và micro trong phần mềm quay. Bắt đầu quay trước khi kết nối.

| Thời gian gợi ý | Lời nói và thao tác | Nội dung cần nghe trong video |
| --- | --- | --- |
| 0–15 giây | Giới thiệu “Nhóm NhomBaKhi, lớp L3B. Đây là trợ lý hỏi đáp BHYT sinh viên.” Bấm Connect và chờ lời chào. | Lời giới thiệu và giọng bot |
| 15–45 giây | “Đi khám đúng tuyến thì sinh viên được bảo hiểm chi trả bao nhiêu phần trăm?” Chờ bot nói hết. | Câu trả lời khớp mục khám đúng tuyến trong [FAQ](../../knowledge/faq.md) |
| 45–65 giây | “Mua bảo hiểm trách nhiệm dân sự xe máy ở đâu?” Chờ nghe trọn câu từ chối. | Bot nêu giới hạn tài liệu, không bịa nơi bán |
| 65–105 giây | “Bạn giải thích các cách đóng bảo hiểm y tế cho sinh viên được không?” Khi bot đang nói, chen vào “Khoan, nếu mất thẻ thì làm sao?” | Bot dừng câu cũ và chuyển sang hướng dẫn khi mất thẻ |

Ngắt kết nối khi đã nghe câu trả lời mới. Mở lại video để nghe đủ hai giọng và kiểm tra thời lượng. Tải file lên Drive, đặt quyền **Bất kỳ ai có đường liên kết đều có thể xem**, rồi thử mở bằng cửa sổ ẩn danh. Dùng link của file video trong [báo cáo](../../report/README.md). Giữ file quay ngoài Git.

Phiên Docker trên máy Lâm dùng `STT_PROVIDER=openai`, `STT_MODEL=openai/gpt-4o-transcribe`, `STT_BASE_URL=https://openrouter.ai/api/v1` và cùng khóa OpenRouter với LLM. Các tham số chốt là `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.8`, `LLM_MAX_TOKENS=300` và `ALLOW_INTERRUPTIONS=true`. Bảng CP4 do Hưng đo với Deepgram Nova-3.
