# CP4 Tuning & Bonus Measurements (`003-tuning-and-bonus`)

**Owner**: Nguyễn Văn Lâm (`2A202604115`)  
**Handoff To**: Nguyễn Trọng Khiêm (`2A202604109`) → copy table & conclusion into `ARCHITECTURE.md` Section 4 (and before/after Bonus numbers into `docs/EVALUATION.md`).

> **Rule**: Every latency, interruption count, and accuracy value MUST come from actual `voice-agent run` runs (≥ 5 identical spoken questions per configuration).

## Bộ ≥ 5 câu hỏi chuẩn dùng lặp lại cho mọi cấu hình

1. `<Câu 1 trong phạm vi>`
2. `<Câu 2 trong phạm vi>`
3. `<Câu 3 trong phạm vi>`
4. `<Câu 4 trong phạm vi (hỏi hơi ngập ngừng để test VAD)>`
5. `<Câu 5 ngoài phạm vi>`

## Bảng kết quả CP4

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | TODO | TODO | TODO | TODO |
| 1 | `<vd: VAD_STOP_SECS=0.6>` | TODO | TODO | TODO | TODO |
| 2 | `<vd: VAD_STOP_SECS=0.6, LLM_MAX_TOKENS=150>` | TODO | TODO | TODO | TODO |
| 3 | `<vd: TTS_SPEED=1.05, KB_MIN_SCORE=...>` | TODO | TODO | TODO | TODO |

## Cấu hình chốt đề xuất (cập nhật vào `.env.example` / `ARCHITECTURE.md` Mục 2 & 4)

- `VAD_STOP_SECS=`
- `VAD_CONFIDENCE=`
- `ALLOW_INTERRUPTIONS=`
- `LLM_MODEL=` / `LLM_MAX_TOKENS=` / `LLM_TEMPERATURE=`
- `TTS_VOICE=` / `TTS_SPEED=` / `TTS_INSTRUCTIONS=`
- `KB_TOP_K=` / `KB_MIN_SCORE=`
- **Kết luận trade-off**: `<điền lý do chọn dựa trên số đo thật>`

## Số liệu trước / sau bài Nâng cao (Bonus)

- **Bài đã chọn** (`docs/advanced/README.md`): `<vd: C. Đo latency tự động>`
- **Lệnh / test mới**: `<vd: pytest tests/test_latency.py -q && voice-agent latency logs/transcript-*.jsonl>`
- **Kết quả đo trước / sau**: `<điền số đo thật>`
