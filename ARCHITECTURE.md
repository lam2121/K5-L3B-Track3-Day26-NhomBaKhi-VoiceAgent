# Voice Agent Architecture Record

Team cập nhật tài liệu này cùng source. Ghi quyết định kiểm chứng được (số liệu, file, lệnh),
không ghi API key. `voice-agent submission-check` fail nếu còn chữ `TODO`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`ARCHITECTURE.example.md`](docs/examples/ARCHITECTURE.example.md)

## 1. System overview

**Domain:** Bảo hiểm y tế (BHYT) cho sinh viên — mức đóng, hỗ trợ của Nhà nước, quyền lợi khám chữa bệnh đúng/trái tuyến, cấp cứu, thủ tục thẻ BHYT giấy và VssID (`knowledge/faq.md`, 17 mục).
**Người dùng mục tiêu:** Sinh viên đại học tại Việt Nam cần tra cứu nhanh bằng giọng nói trên trình duyệt.
**Phạm vi:**
- **Trong phạm vi:** Quy định BHYT sinh viên theo Luật BHYT (bản hợp nhất hiện hành, gồm sửa đổi 2024) và hỏi đáp BHXH Việt Nam.
- **Ngoài phạm vi:** Bảo hiểm xã hội/lương hưu, bảo hiểm xe máy, bảo hiểm nhân thọ thương mại, giá thuốc cụ thể, tin tức/thời tiết hoặc chẩn đoán bệnh lý → từ chối lịch sự và gợi ý hỏi lại chủ đề BHYT sinh viên.

Luồng xử lý thời gian thực qua WebRTC (`http://localhost:7860/client`):
1. `Mic` → `transport.input` (WebRTC) → **Silero VAD** phát hiện kết thúc lượt nói (`VAD_STOP_SECS`, `VAD_CONFIDENCE`).
2. **STT** chuyển đoạn âm thanh sang văn bản tiếng Việt (`AGENT_LANGUAGE=vi`).
3. **LLM** nhận văn bản qua user aggregator, gọi tool `search_knowledge(query)` đối với câu hỏi kiến thức để truy xuất `knowledge/faq.md`, sau đó sinh câu trả lời ngắn gọn (≤ 3 câu, không markdown/emoji).
4. **TTS** tổng hợp giọng nói phát qua `transport.output` (WebRTC) ra `Loa`.
5. `TranscriptLogger` (`src/voice_agent/transcript.py`) ghi lịch sử hội thoại dạng JSONL vào `logs/transcript-<session>.jsonl`.

```text
Mic ─► WebRTC ─► Silero VAD ─► STT ─► LLM ◄──► search_knowledge (knowledge/faq.md)
                                       │
Loa ◄── WebRTC ◄─────────────── TTS ◄──┴──► logs/transcript-<session>.jsonl
```

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | TODO | TODO | TODO |
| LLM | TODO | TODO | TODO |
| TTS | TODO | TODO | TODO |
| VAD / turn-taking | TODO | TODO | TODO |
| Knowledge base | TODO (số mục, nguồn) | `KB_TOP_K`, `KB_MIN_SCORE` | TODO |

## 3. Grounding và an toàn

- **Quy tắc system prompt (`src/voice_agent/prompts.py`)**:
  - Luôn trả lời bằng ngôn ngữ cấu hình (`AGENT_LANGUAGE=vi` → tiếng Việt).
  - Định dạng phù hợp giọng nói: cấm markdown, emoji, ký hiệu đặc biệt, bảng hoặc gạch đầu dòng; tối đa 3 câu ngắn (trừ khi người dùng yêu cầu giải thích thêm).
  - Câu chào hỏi, cảm ơn, tạm biệt được trả lời tự nhiên mà không cần gọi tool.
- **Cơ chế gọi tool & chống bịa (`src/voice_agent/tools.py`, `src/voice_agent/knowledge.py`)**:
  - Mọi câu hỏi kiến thức **bắt buộc** gọi `search_knowledge(query)` trước khi trả lời và chỉ sử dụng thông tin trong `results`.
  - `KnowledgeBase.search` chuẩn hoá tiếng Việt (chữ thường, bỏ dấu, lọc stopwords), chấm điểm unigram + bigram theo trọng số heading (`1.0`) và nội dung (`0.6`), chỉ trả về mục có `score >= KB_MIN_SCORE`.
  - Khi không có kết quả đạt ngưỡng, `search_knowledge` trả về `{"found": false, "results": []}` (không có dữ liệu ngữ cảnh để LLM suy diễn), buộc LLM nói câu từ chối chuẩn (`"Xin lỗi, mình chưa có thông tin này trong tài liệu."`) và gợi ý chủ đề khác.
- **Bảo mật log (`src/voice_agent/transcript.py`)**:
  - `TranscriptLogger` chỉ ghi JSONL gồm `ts`, `session`, `role`, `text` (và metadata lượt); **không ghi audio** và **không ghi API key**. Thông tin cá nhân (nếu xuất hiện khi test giọng nói) được loại bỏ trước khi đưa vào báo cáo.

## 4. Thí nghiệm tuning

Đo latency = từ lúc ngừng nói đến lúc nghe tiếng đầu tiên của bot (bấm giờ hoặc đọc TTFB
trong log). Mỗi cấu hình hỏi cùng ≥ 5 câu.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | TODO | TODO | TODO | TODO |
| 1 | TODO | TODO | TODO | TODO | TODO |
| 2 | TODO | TODO | TODO | TODO | TODO |
| 3 | TODO | TODO | TODO | TODO | TODO |

Kết luận cấu hình chốt và trade-off: TODO

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | `search_knowledge` trả `found=false`; bot từ chối lịch sự và gợi ý hỏi chủ đề BHYT sinh viên | Offline eval: 4/4 câu ngoài phạm vi đạt `expect=null` (E2E giọng nói kiểm tra ở CP5) |
| STT nghe sai / câu mơ hồ | Bot hỏi lại một câu ngắn để làm rõ (quy tắc #6 trong `prompts.py`) | Kiểm tra ở CP5 |
| Người dùng ngắt lời | Khi `ALLOW_INTERRUPTIONS=true`, pipeline dừng phát TTS ngay và nhận câu mới của người dùng | Kiểm tra ở CP4/CP5 |
| Provider lỗi 401/429/timeout | `voice-agent check --online` kiểm tra `.env` và xác thực API key trước khi chạy `voice-agent run` | Chưa kiểm tra trực tiếp (dùng `check --online` khi có key) |
| Người dùng im lặng lâu | Bot giữ kết nối chờ lượt nói tiếp theo, không tự ý phát ngôn | Kiểm tra ở CP5 |

## 6. Reproducibility

- **Môi trường yêu cầu (`pyproject.toml`)**: Python `>=3.11,<3.15` (đang phát triển trên Python 3.12.10, Windows), `pipecat-ai[openai,anthropic,deepgram,cartesia,runner,silero,webrtc]>=1.18,<2`, `python-dotenv>=1.1,<2`.
- **Lệnh kiểm tra offline**:
  - `ruff check .`
  - `pytest -q`
  - `voice-agent eval` (hoặc `$env:PYTHONPATH = "src"; python -m voice_agent.cli eval`)
- **Lệnh chạy voice agent**:
  - `voice-agent check --online`
  - `voice-agent run` → mở `http://localhost:7860/client`
- **Ghi chú cấu hình**: thông số model/TTS/VAD chốt và phần cứng/mạng đo latency sẽ cập nhật cùng Mục 2 & Mục 4 sau khi Track `003` hoàn thành CP4.
