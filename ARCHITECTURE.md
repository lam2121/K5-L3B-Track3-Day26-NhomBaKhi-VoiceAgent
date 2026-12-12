# Kiến trúc trợ lý giọng nói BHYT sinh viên

## 1. Phạm vi và luồng hội thoại

Sinh viên đặt câu hỏi bằng tiếng Việt qua micro của trình duyệt. Trợ lý tra cứu [17 mục FAQ](knowledge/faq.md) về mức đóng, hỗ trợ, quyền lợi khám chữa bệnh và thủ tục thẻ. Trợ lý chỉ giải thích quy định chung. Tra cứu hồ sơ cá nhân, tư vấn chẩn đoán, lương hưu, giá thuốc và các loại bảo hiểm khác đều ngoài phạm vi.

```mermaid
flowchart LR
    Mic[Micro] --> In[WebRTC] --> STT[Nhận dạng tiếng Việt]
    STT --> User[Gom lượt người dùng] --> LLM[GPT-4.1 mini]
    VAD[Silero VAD] --> User
    LLM <-->|search_knowledge| KB[(FAQ)]
    LLM --> TTS[Cartesia] --> Out[WebRTC] --> Loa[Loa]
    Out --> Bot[Gom lời của bot]
    Bot --> Context[Ngữ cảnh phiên] --> LLM
    User -.-> Log[(JSONL)]
    Bot -.-> Log
    Obs[Observer đo độ trễ] -.-> Log
```

Mỗi kết nối tạo một phiên riêng trong [bot.py](src/voice_agent/bot.py). Khi trình duyệt sẵn sàng, bot đọc lời chào cấu hình sẵn. Silero phát hiện tiếng nói và khoảng im lặng. Bộ gom lượt quyết định khi nào chuyển câu hỏi cho LLM. Khi người dùng nói chen, bot có thể dừng phát và nhận câu mới. Khi ngắt kết nối, pipeline của phiên dừng.

## 2. Thành phần và cấu hình

| Thành phần | Cấu hình | Cơ sở lựa chọn |
| --- | --- | --- |
| STT khi đo CP4 | Deepgram `nova-3`, tiếng Việt | Hưng dùng cùng dịch vụ trong bốn lần đo để so sánh từng tham số. Đây là mặc định trong [cấu hình mẫu](.env.example). |
| STT trên máy demo và CP5 | `openai/gpt-4o-transcribe` qua OpenRouter, `AGENT_LANGUAGE=vi` | Deepgram trả HTTP 401 trên máy này. Pipecat gửi từng đoạn tiếng nói tới endpoint hỗ trợ giao thức OpenAI. |
| LLM | `openai/gpt-4.1-mini` qua OpenRouter, `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=300` | Hỗ trợ gọi công cụ. Giới hạn 150 token không rút ngắn rõ rệt câu trả lời trong CP4. |
| TTS | Cartesia, giọng Huong `b1ef4710-125e-4304-923e-ec243fbe0f9c` | Giọng tiếng Việt dùng xuyên suốt. Để trống `TTS_MODEL` cho Pipecat chọn mặc định. Log demo ghi `sonic-3.6`. Nhánh Cartesia không truyền tốc độ hay chỉ dẫn của OpenAI TTS. |
| Phát hiện giọng nói | Silero, `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.8`, `ALLOW_INTERRUPTIONS=true` | Hạn chế bắt nhầm tiếng động trong CP4 và cho phép người dùng chen ngang. |
| Truy xuất | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | FAQ tổng hợp từ tài liệu BHXH và các văn bản ghi ở đầu file. Ngưỡng này cho kết quả đúng cả 21 câu offline. |

## 3. Cách bám tài liệu và xử lý dữ liệu

[Prompt](src/voice_agent/prompts.py) yêu cầu gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức. LLM có thể viết lại truy vấn. [Công cụ](src/voice_agent/tools.py) trả về các mục phù hợp. Nếu `found=false`, bot được hướng dẫn nói “Xin lỗi, mình chưa có thông tin này trong tài liệu.” rồi gợi ý chủ đề khác. Lời chào và cảm ơn không cần tra cứu. Bot trả lời tối đa ba câu ngắn trừ khi người dùng muốn nghe thêm.

[Bộ tìm kiếm](src/voice_agent/knowledge.py) chuẩn hóa chữ thường, bỏ dấu và từ dừng, sau đó so khớp từ đơn và cặp từ liên tiếp. Mỗi cụm được nhân trọng số IDF. Khớp tiêu đề có hệ số 1,0, khớp riêng nội dung có hệ số 0,6. Điểm được chia cho tổng trọng số truy vấn. Nếu bằng điểm, mục có tỉ lệ bao phủ tiêu đề cao hơn được ưu tiên.

Việc gọi công cụ phụ thuộc vào quyết định của LLM. Trong CP4, bot từng bỏ qua công cụ khi gặp câu ngoài phạm vi. Có thể đối chiếu dòng `tool=search_knowledge` trong log máy chủ khi phân tích lỗi. Transcript một mình không chứng minh bot đã gọi công cụ.

Bot được hướng dẫn từ chối xem ảnh, tra hồ sơ cá nhân hoặc xin mã số thẻ. [TranscriptLogger](src/voice_agent/transcript.py) ghi văn bản, trạng thái bị ngắt và các số đo theo phiên ở `logs/transcript-<session>.jsonl`. Log có thể chứa thông tin người dùng tự đọc vào micro. Nhóm giữ log thô ở máy đo, chỉ trích nội dung đã rà soát vào báo cáo.

## 4. Thí nghiệm tuning và Bonus C

Nguyễn Duy Hưng đo ngày 12/12/2026 trên Windows 11, Chrome và tai nghe với bản `fc4c4c0`. Mỗi cấu hình chạy ở một phiên mới, lần lượt hỏi cùng năm câu về mức đóng, mất thẻ, trái tuyến, hạn thẻ khi ra trường và bảo hiểm xe máy. Câu thứ tư có khoảng dừng khoảng một giây. Mỗi lần chỉ thay một biến so với baseline.

Độ trễ CP4 được ước tính từ log Pipecat bằng thời điểm bot bắt đầu nói trừ thời điểm VAD báo dừng, cộng lại khoảng chờ im lặng. TTFB đo thời gian đến dữ liệu đầu tiên của từng dịch vụ. Một lượt hỏi có thể gồm hai lần gọi LLM.

| Lần | Thay đổi | TB (s) | p90 (s) | TB câu 1–3 (s) | Cắt lời | Đúng | Quan sát |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 0 | Baseline 0,2 s / 0,7 / 300 token | 3,92 | 7,36 | 3,14 | 2 | 4/5 | VAD bắt nhầm tiếng động ở câu 5. Bot hỏi lại thay vì từ chối. |
| 1 | `VAD_STOP_SECS=0.6` | 3,30 | 4,03 | 3,61 | 1 | 4/5 | Vẫn tách câu 4. STT nghe “ra trường” thành “là trường”. |
| 2 | `VAD_CONFIDENCE=0.8` | 2,80 | 3,71 | 3,33 | 2 | 4/5 | Không ghi nhận bắt nhầm tiếng động. Câu 4 vẫn bị tách và STT nghe “ba trường”. |
| 3 | `LLM_MAX_TOKENS=150` | 2,62* | 3,67 | 3,28 | 2 | 5/5 | Câu trả lời vẫn dài tương tự. Người dùng phải hỏi lại câu 5. |

\* Lần 3 có sáu lượt vì câu 4 bị tách. Trung bình bỏ sót khoảng 15 giây chờ trước khi hỏi lại câu 5. [Bảng gốc](specs/003-tuning-and-bonus/tuning-results.md) ghi các giá trị từng câu, số lần cắt lời và TTFB.

**Quyết định.** Nhóm chọn lần 2 để tránh hiện tượng bắt nhầm tiếng động quan sát được ở baseline và lần 3. Ba câu đầu đều gọi công cụ trong cả bốn phiên. Trên nhóm này, tăng thời gian im lặng lên 0,6 giây làm độ trễ tăng 0,47 giây so với baseline nhưng vẫn chưa xử lý được khoảng ngập ngừng dài. Giữ 300 token vì giảm xuống 150 chưa rút ngắn câu trả lời. Mỗi cấu hình chỉ có năm câu, nên một lần nghe sai hoặc một khoảng chờ dài có thể thay đổi thứ hạng.

**Bonus C.** [Observer](src/voice_agent/latency.py) ghi hai khoảng kết thúc tại `BotStartedSpeakingFrame`. Sự kiện `user_bot_latency` tính từ lúc người dùng im lặng, có bù khoảng chờ VAD. Sự kiện `turn_frames` tính từ `UserStoppedSpeakingFrame` khi pipeline chốt lượt, lưu hai mốc thời gian và hiệu của chúng. CLI tổng hợp riêng từng loại, bỏ lời chào. Với cùng nội dung hội thoại, bộ ghi cũ ghi lại 0/6 lượt có số đo tự động, bản có observer ghi 6/6. [Báo cáo đánh giá](docs/EVALUATION.md) trình bày phương pháp và giới hạn của phép so sánh này.

## 5. Xử lý lỗi

| Tình huống | Cách xử lý và bằng chứng |
| --- | --- |
| Câu ngoài FAQ | Nếu không tìm thấy kết quả, từ chối và gợi ý câu hỏi BHYT. Offline đạt 4/4. Phiên demo `e680a5df` từ chối câu mua bảo hiểm xe máy. |
| Nghe sai hoặc câu mơ hồ | Prompt yêu cầu hỏi lại. Trong demo, bot hiểu sai câu mất thẻ thành làm thẻ. Người dùng nhắc lại thì bot mới hướng dẫn cấp lại. |
| Chen ngang | Khi cho phép ngắt lời, người dùng có thể dừng lời đang phát. Phiên demo ghi `interrupted=true` khi đang giải thích cách đóng. |
| Lỗi dịch vụ | `check --online` báo lỗi xác thực, giới hạn yêu cầu hoặc kết nối theo provider. Kiểm tra danh sách model không xác nhận được endpoint nhận audio. Đã gặp 401 từ Deepgram trên máy demo. Chưa đo lỗi 429 hoặc timeout. |
| Im lặng lâu | Không cấu hình lời nhắc khi không có tiếng nói. Chưa đo riêng thời gian duy trì kết nối lúc im lặng. |

## 6. Tái lập

Môi trường Docker của nhóm dùng Python 3.12.16, Pipecat 1.18.0. [pyproject.toml](pyproject.toml) quy định Python từ 3.11 đến trước 3.15 và Pipecat từ 1.18 đến trước 2.0. Trong môi trường ảo mới, cài bằng `python -m pip install -e ".[dev]"`. Sao chép `.env.example` thành `.env` trên máy mới rồi điền khóa của các dịch vụ.

Để dùng cấu hình demo và CP5, giữ nguyên LLM, Cartesia và VAD của mẫu. Dùng khóa OpenRouter trong `OPENAI_API_KEY` và đặt ba biến bên dưới trong `.env`. Chỉ nhánh có thay đổi từ [PR #3](https://github.com/lam2121/K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent/pull/3) hỗ trợ `STT_BASE_URL`.

```dotenv
STT_PROVIDER=openai
STT_MODEL=openai/gpt-4o-transcribe
STT_BASE_URL=https://openrouter.ai/api/v1
```

1. Chạy `ruff check .`, `pytest -q` và `voice-agent eval` để kiểm tra mã và truy xuất.
2. Chạy `voice-agent check --online`, sau đó `voice-agent run`. Mở [client](http://localhost:7860/client/), cho phép micro và đọc [bộ câu CP5](specs/002-eval-and-docs/cp5.md).
3. Sau khi ngắt kết nối, chạy `voice-agent latency logs/transcript-<session>.jsonl` với mã phiên thực tế. Dùng từng file riêng khi cấu hình khác nhau. Chạy `voice-agent submission-check` trong thư mục có Git trước khi nộp.
