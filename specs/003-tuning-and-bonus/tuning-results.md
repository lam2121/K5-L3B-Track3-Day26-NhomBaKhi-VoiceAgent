# CP4 Tuning & Bonus Measurements (`003-tuning-and-bonus`)

**Owner**: Nguyễn Văn Lâm (`2A202604115`)  
Nguyễn Duy Hưng (`2A202604110`) đo CP4 trên máy của Hưng từ 19:27 đến 19:44 ngày 12/12/2026. Nguyễn Văn Lâm đo riêng phần Bonus C trên Docker.
**Handoff To**: Nguyễn Trọng Khiêm (`2A202604109`) → copy table & conclusion into `ARCHITECTURE.md` Section 4 (and before/after Bonus numbers into `docs/EVALUATION.md`).

> **Rule**: Every latency, interruption count, and accuracy value MUST come from actual `voice-agent run` runs (≥ 5 identical spoken questions per configuration).

## Điều kiện đo

- Provider (giống nhau cho mọi lần): LLM `openai/gpt-4.1-mini` qua OpenRouter (`LLM_BASE_URL=https://openrouter.ai/api/v1`),
  STT Deepgram `nova-3`, TTS Cartesia (giọng tiếng Việt "Huong", id `b1ef4710-125e-4304-923e-ec243fbe0f9c`).
  Không dùng cấu hình OpenAI mặc định vì key OpenAI của nhóm bị OpenAI từ chối (401).
- Code: `main` @ `fc4c4c0`, system prompt gốc (chưa áp dụng bản sửa prompt chặn tự nhận đọc ảnh / hỏi thông tin cá nhân).
- Môi trường: Windows 11, Chrome, tai nghe, `localhost:7860/client`; mỗi cấu hình là một lần khởi động lại server và một phiên kết nối.
- **Cách tính latency**: từ log Pipecat (`enable_metrics`), latency ≈ (`Bot started speaking` − `User stopped speaking`) + `VAD_STOP_SECS`,
  vì mốc `User stopped speaking` chỉ phát ra sau khi VAD đã chờ đủ `VAD_STOP_SECS` im lặng. Đúng/sai đối chiếu transcript với `knowledge/faq.md`.
- Log thô (`logs/cp4-*.log`, `logs/transcript-*.jsonl`) chỉ lưu trên máy Hưng, không commit theo quy định.

## Bộ ≥ 5 câu hỏi chuẩn dùng lặp lại cho mọi cấu hình

1. Sinh viên đóng bảo hiểm y tế bao nhiêu tiền một năm?
2. Lỡ làm mất thẻ bảo hiểm y tế thì phải làm sao?
3. Đi khám trái tuyến thì được hưởng thế nào?
4. Cho mình hỏi là… (dừng khoảng 1 giây) …ra trường rồi thì thẻ bảo hiểm còn hạn đến khi nào? (câu ngập ngừng để thử VAD)
5. Mua bảo hiểm xe máy ở đâu? (ngoài phạm vi)

## Bảng kết quả CP4

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7`, `LLM_MAX_TOKENS=300`) | 3.92 | 2 | 4/5 | Câu 1 bị chốt lượt sớm (bot chưa kịp nói); câu 5 VAD bắt nhầm tiếng động → chờ 7.36 s; câu 5 không từ chối mà hỏi lại |
| 1 | `VAD_STOP_SECS=0.6` | 3.30 | 1 | 4/5 | Câu 1–3 chậm hơn baseline ~0.5 s; vẫn chốt lượt sớm ở câu ngập ngừng; câu 4 sai do STT nghe "là trường" |
| 2 | `VAD_CONFIDENCE=0.8` | 2.80 | 2 | 4/5 | Không có lần nào VAD bắt nhầm tiếng động; câu 4 bị tách 2 lần và sai do STT nghe "ba trường", bot còn xin mã số thẻ |
| 3 | `LLM_MAX_TOKENS=150` | 2.62* | 2 | 5/5 | Câu trả lời không ngắn lại (~70 chữ như baseline); bot nói chen ở câu ngập ngừng; câu 5 VAD giữ lượt ~13 s, phải hỏi lại |

\* Lần 3 tính 6 lượt (câu 4 bị tách) và chưa tính ~15 s người dùng phải chờ ở câu 5.

Chi tiết từng câu (latency, s):

| # | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Trung vị | p90 | TB câu 1–3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3.43 | 3.16 | 2.84 | 2.82 | 7.36 | 3.16 | 7.36 | 3.14 |
| 1 | 4.03 | 3.33 | 3.46 | 3.75 | 1.90 | 3.46 | 4.03 | 3.61 |
| 2 | 3.71 | 3.16 | 3.12 | 2.39 | 1.62 | 3.12 | 3.71 | 3.33 |
| 3 | 3.67 | 2.84 | 3.32 | 1.29 → 2.94 | 1.67 (sau lần hỏi thứ 2) | 2.89 | 3.67 | 3.28 |

TTFB trung bình theo service (s):

| # | STT (Deepgram) | LLM (OpenRouter) | TTS (Cartesia) |
| --- | ---: | ---: | ---: |
| 0 | 0.428 | 0.810 | 0.230 |
| 1 | 0.951 | 1.067 | 0.207 |
| 2 | 0.514 | 1.029 | 0.189 |
| 3 | 0.424 | 0.819 | 0.215 |

Câu 4 và câu 5 không gọi tool ở một số lần (chỉ 1 lần gọi LLM) nên nhanh hơn; vì vậy cột "TB câu 1–3" (cả 4 lần đều có tool call) là cột so sánh công bằng nhất.

## Cấu hình chốt đề xuất (cập nhật vào `.env.example` / `ARCHITECTURE.md` Mục 2 & 4)

- `VAD_STOP_SECS=0.2`
- `VAD_CONFIDENCE=0.8`
- `ALLOW_INTERRUPTIONS=true`
- `LLM_MODEL=openai/gpt-4.1-mini` (qua OpenRouter) / `LLM_MAX_TOKENS=300` / `LLM_TEMPERATURE=0.3`
- `TTS_PROVIDER=cartesia`, `TTS_VOICE=b1ef4710-125e-4304-923e-ec243fbe0f9c` (Huong) / `TTS_SPEED=1.0` / `TTS_INSTRUCTIONS` không áp dụng cho Cartesia
- `STT_PROVIDER=deepgram`, `STT_MODEL=nova-3`
- `KB_TOP_K=3` / `KB_MIN_SCORE=0.2`
- **Kết luận trade-off**:
  - `VAD_CONFIDENCE=0.8` là thay đổi duy nhất không có lần nào VAD bắt nhầm tiếng động. Hai lần dùng 0.7 (lần 0 và 3) đều có
    một lần bắt nhầm làm người dùng chờ 7.36 s và ~15 s — lỗi tệ nhất về trải nghiệm. Độ trễ câu 1–3 tương đương baseline (3.33 so với 3.14 s).
  - `VAD_STOP_SECS=0.6` làm câu 1–3 chậm thêm ~0.5 s mà không hết bị chốt lượt sớm ở câu ngập ngừng (khoảng dừng ~1 s vẫn dài hơn 0.6 s), nên giữ 0.2.
  - `LLM_MAX_TOKENS=150` không có tác dụng vì câu trả lời (~55–90 chữ) chưa chạm ngưỡng, nên giữ 300 để tránh cắt cụt.
  - Phần lớn độ trễ ~3 s đến từ 2 lần gọi LLM mỗi lượt (quyết định gọi tool rồi trả lời, TTFB ~0.8–1.0 s mỗi lần) cộng mạng; tham số VAD gần như không cải thiện phần này.
  - Lỗi đúng/sai chính không do tham số: STT nghe sai "ra trường" ở câu 4 (2/4 lần) và bot không gọi tool cho câu ngoài phạm vi (4/4 lần).
  - Giới hạn: mỗi cấu hình chỉ 5 câu, một lần bắt nhầm hay nghe sai đủ làm số liệu lệch mạnh; chênh lệch 0.2–0.5 s giữa các lần nằm trong mức dao động.

## Số liệu trước / sau bài Nâng cao (Bonus)

### C. Đo latency tự động

Mục tiêu là lấy trung bình và p90 trực tiếp từ transcript. Phiên thoại `fcff6b53` của Lâm dùng GPT-4o Transcribe và GPT-4.1 mini qua OpenRouter, Cartesia Sonic 3.6, `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7` và `LLM_MAX_TOKENS=300`. Phiên này dùng bộ câu hỏi và STT khác với CP4 nên được phân tích riêng.

Để so sánh, nhóm dùng lại bộ ghi `TranscriptLogger` tại `d67962e` trong Docker ngoại tuyến, ghi lại 6 dòng người dùng và 7 dòng trợ lý của cùng phiên, gồm lời chào. Cột sau lấy trực tiếp từ JSONL của phiên thoại thật có observer. Chỉ so sánh khả năng ghi số đo của hai phiên bản. Không dùng thời gian phát lại để tính tốc độ phản hồi.

| Bằng chứng trong JSONL | Bộ ghi cũ | Có observer |
| --- | ---: | ---: |
| Lượt có độ trễ tự động | 0/6 | 6/6 |
| Số mẫu TTFB | 0 | 21 (4 STT, 11 LLM, 6 TTS) |
| Trung bình cả phiên từ khi người dùng im lặng | Không có dữ liệu | 5,247 s |
| p90 cả phiên | Không có dữ liệu | 6,660 s |

| Lượt | Nội dung | Độ trễ (s) |
| --- | --- | ---: |
| 1 | Tham gia BHYT khi học đại học | 5,870 |
| 2 | Mức đóng một năm | 6,660 |
| 3 | Nơi và hạn đóng | 5,081 |
| 4 | Mức hưởng đúng tuyến | 4,992 |
| 5 | Bảo hiểm xe máy, ngoài phạm vi | 5,927 |
| 6 | Người dùng chen ngang khi bot đang trả lời câu 5 | 2,951 |

Năm câu đầu có trung bình **5,706 s**, p90 **6,660 s**. Cả 5 câu có nội dung phù hợp với FAQ hoặc được từ chối đúng phạm vi theo transcript. Bot bị ngắt ở câu 5 nên transcript chưa chứng minh người nghe đã nghe trọn câu từ chối. Lượt 6 được tính riêng khi so sánh năm câu. Với 6 mẫu, p90 theo thứ hạng gần nhất là mẫu thứ 6 sau khi sắp tăng dần.

### Đối chiếu hai mốc bắt đầu đo trong phiên thoại mới

Trong phiên `e680a5df` trên Docker, lệnh `voice-agent latency logs/transcript-e680a5df.jsonl` ghi nhận 5 lần bot bắt đầu trả lời. Cả 5 lần đều có cặp mốc `UserStoppedSpeakingFrame` và `BotStartedSpeakingFrame` trong JSONL.

| Điểm bắt đầu tính đến khi bot nói | Số mẫu | Trung bình | p90 |
| --- | ---: | ---: | ---: |
| Người dùng im lặng theo VAD | 5 | 6,529 s | 8,449 s |
| Pipecat chốt lượt người dùng | 5 | 3,534 s | 4,677 s |

Hai cách tính trên cùng năm phản hồi chênh nhau trung bình 2,995 giây. Khoảng này nằm trước lúc Pipecat chốt lượt, gồm thời gian chờ phát hiện im lặng và xử lý cuối lượt. Khi người dùng chen ngang, STT nhận sai câu hỏi về mất thẻ. Sau khi người dùng nhắc lại, bot hướng dẫn cấp lại thẻ. Phiên này dùng kịch bản demo riêng nên được tách khỏi bốn cấu hình CP4.

### Cách đọc kết quả

- `voice-agent latency logs/transcript-fcff6b53.jsonl` tổng hợp cả 6 lượt trên máy đo. Với phiên mới, thay tên file tương ứng. `voice-agent latency "logs/transcript-*.jsonl"` tổng hợp mọi phiên trong thư mục.
- `TranscriptLatencyObserver` trong [latency.py](../../src/voice_agent/latency.py) dùng Pipecat để tính `user_bot_latency` từ khi VAD ước tính người dùng im lặng đến khi bot bắt đầu nói. Lời chào bị loại. Mỗi lần gọi dịch vụ có thể tạo một mẫu `service_ttfb`, nên số mẫu từng dịch vụ có thể khác số lượt.
- Các phiên mới còn ghi `turn_frames` với `user_stopped_ts` và `bot_started_ts` tại hai frame `UserStoppedSpeakingFrame` và `BotStartedSpeakingFrame`. Lệnh CLI tính riêng khoảng từ lúc chốt lượt đến khi bot nói. Phiên trên được ghi trước khi thêm hai mốc này, nên bảng chỉ báo cáo độ trễ từ lúc im lặng.
- [Kiểm thử Bonus](../../tests/test_latency.py) bao gồm phép đo từ VAD, loại lời chào, ghi TTFB, đọc nhiều file, xử lý dữ liệu lỗi và tính p90. Log thô được giữ tại máy đo.
