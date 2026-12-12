# Thông tin nhóm

Chỉ điền file này nếu **làm nhóm (2–3 người)**. Làm cá nhân thì không cần điền.

Tên nhóm: NhomBaKhi
Lớp (L3A / L3B): L3B

## Thành viên

| STT | Họ tên | MSSV | Vai trò | Phần việc chính |
| --- | --- | --- | --- | --- |
| 1 | Nguyễn Văn Lâm | 2A202604115 | Trưởng nhóm | Track `003-tuning-and-bonus`: Khởi tạo repo/Spec Kit, tuning `.env` (CP4), bài nâng cao (`src/voice_agent/`, `tests/`), quay video demo, `report/README.md`, chốt CI & `submission-check` |
| 2 | Nguyễn Duy Hưng | 2A202604110 | Thành viên | Track `001-knowledge-domain`: Chọn & viết knowledge base `knowledge/faq.md` (≥ 15 mục, CP2), chốt contract headings, cấu hình persona mặc định trong `.env.example` |
| 3 | Nguyễn Trọng Khiêm | 2A202604109 | Thành viên | Track `002-eval-and-docs`: Bộ câu hỏi `eval/questions.json` (≥ 15 câu, ≥ 3 ngoài phạm vi, CP3), hoàn thiện `ARCHITECTURE.md`, test giọng E2E & hoàn thiện `docs/EVALUATION.md` (CP5) |

## Phần cá nhân

Mỗi thành viên tự cập nhật mục `HoVaTen-MSSV` của mình sau khi hoàn thành phần việc (pull `main` mới nhất trước khi sửa để tránh conflict).

## NguyenVanLam-2A202604115

- Phần việc đã làm (Track `003-tuning-and-bonus`)
  - Thiết lập Spec Kit, phân công ba track và tổng hợp kết quả CP4 do Nguyễn Duy Hưng đo trên bốn cấu hình.
  - Triển khai observer Pipecat ghi độ trễ và TTFB vào JSONL, lệnh `voice-agent latency` tính trung bình và p90, cùng các kiểm thử cho phần đo tự động.
  - Cấu hình STT qua OpenRouter, chạy phiên thoại trên Docker và đối chiếu cách ghi cũ với log mới. Cả 6 lượt có số đo tính từ lúc người dùng im lặng, gồm 5 câu chuẩn và 1 lượt chen ngang.
- File chính gồm [kết quả CP4 và Bonus](specs/003-tuning-and-bonus/tuning-results.md), `src/voice_agent/latency.py`, `src/voice_agent/transcript.py`, `src/voice_agent/cli.py` và `tests/test_latency.py`.
- Điều học được là phải phân biệt lúc người dùng ngừng nói với lúc hệ thống chốt lượt. Tính cả lượt chen ngang ngắn làm trung bình giảm từ 5,706 xuống 5,247 giây dù cấu hình không đổi.

## NguyenDuyHung-2A202604110

- Phần việc đã làm (Track `001-knowledge-domain`, CP2):
  - Đề xuất 3 domain, cả nhóm chốt domain **Bảo hiểm y tế cho sinh viên**; viết và khoá contract 17 heading trong `specs/001-knowledge-domain/contracts/headings.md` để Track 002 viết eval song song.
  - Viết `knowledge/faq.md` 17 mục từ nguồn chính thức (Luật BHYT sửa đổi 2024, Nghị định 188/2025/NĐ-CP, công văn BHXH Việt Nam về BHYT HSSV năm học 2026–2027, lương cơ sở 2.530.000 đồng từ 1/7/2026); câu trả lời viết theo văn nói, không markdown. Kiểm tra retrieval: 17/17 câu diễn đạt lại ra đúng mục top-1, 7/8 câu ngoài phạm vi bị chặn.
  - Đặt `AGENT_NAME`, `AGENT_GREETING`, `AGENT_PERSONA` cho domain trong `.env.example`.
  - Chạy thử end-to-end bằng giọng với OpenRouter (LLM) + Deepgram `nova-3` (STT) + Cartesia (TTS); phát hiện bot tự nhận đọc được ảnh và chấp nhận tra thông tin BHYT của người khác, soạn patch thêm 3 quy tắc cho `prompts.py` (đã test trước/sau) và áp dụng vào `main`.
- Hỗ trợ Track `003-tuning-and-bonus` (CP4):
  - Đo tuning bằng giọng trên máy mình: 4 cấu hình (baseline, `VAD_STOP_SECS=0.6`, `VAD_CONFIDENCE=0.8`, `LLM_MAX_TOKENS=150`) × 5 câu hỏi cố định; tính latency từ log Pipecat, đếm cắt lời / VAD bắt nhầm, đối chiếu đúng/sai với `faq.md`; ghi kết quả và cấu hình chốt vào `specs/003-tuning-and-bonus/tuning-results.md`.
  - Cập nhật `.env.example` theo cấu hình chốt (OpenRouter + Deepgram + Cartesia, `VAD_CONFIDENCE=0.8`), mỗi tham số có chú thích lý do từ số liệu CP4.
- Commit / file chính: `10e6b02` (contract + khung FAQ), `90e61dc` (`.env.example`), `ed75549` (17 câu trả lời), `7db0070` (kết quả CP4), `825d0d0` (`.env.example` cấu hình chốt), `5a58a8c` (sửa system prompt) — `specs/001-knowledge-domain/contracts/headings.md`, `knowledge/faq.md`, `.env.example`, `specs/003-tuning-and-bonus/tuning-results.md`, `src/voice_agent/prompts.py`
- Điều học được:
  - Với retrieval từ khoá, heading quyết định độ chính xác: lần đầu chỉ 11/17 câu đúng; phải đưa từ đồng nghĩa người dùng hay nói vào heading và tránh hai heading dùng chung từ khoá chính mới đạt 17/17.
  - Một từ vô hại trong heading (như "kết quả", "bệnh viện") có thể làm câu ngoài phạm vi lọt qua ngưỡng `KB_MIN_SCORE`.
  - Knowledge base đúng chưa đủ để chống bịa: system prompt phải nói rõ giới hạn của agent, nếu không LLM tự nhận khả năng không có.
  - `voice-agent check --online` chỉ thử key của LLM; key dùng cho cổng trung gian vẫn báo "hợp lệ" dù STT/TTS sẽ lỗi 401.
  - Độ trễ ~3 s chủ yếu đến từ 2 lần gọi LLM mỗi lượt (quyết định gọi tool rồi trả lời) cộng mạng; chỉnh VAD gần như không rút ngắn phần này, nhưng `VAD_CONFIDENCE` cao hơn giúp tránh VAD bắt nhầm tiếng động — lỗi làm người dùng chờ lâu nhất.
  - Với 5 câu mỗi cấu hình, một lần bắt nhầm hay STT nghe sai đủ làm số liệu lệch mạnh; phải đọc log từng lượt chứ không chỉ nhìn số trung bình.

## NguyenTrongKhiem-2A202604109

- Phần việc đã làm (Track `002-eval-and-docs`)
  - Soạn [21 câu đánh giá](eval/questions.json) gồm 17 câu diễn đạt lại và 4 câu ngoài phạm vi. Đối chiếu từng tiêu đề với FAQ đã khóa. Kết quả truy xuất ngoại tuyến đạt 21/21.
  - Hoàn thiện [kiến trúc](ARCHITECTURE.md), tổng hợp bốn cấu hình CP4 do Hưng đo và mô tả hai cách tính độ trễ trong Bonus C của Lâm.
  - Cùng nhóm đọc [bộ câu CP5](specs/002-eval-and-docs/cp5.md) qua WebRTC, so sánh transcript với FAQ và phân tích log gọi công cụ trong [báo cáo đánh giá](docs/EVALUATION.md).
- Commit chính gồm `64df40f` (bộ đánh giá và bản thảo kiến trúc), `10ba496` (cấu hình, kết quả tuning và kịch bản đọc) và `7c30517` (kết quả CP5).
- Điều học được là cần đối chiếu câu gốc, STT và cả truy vấn gửi vào công cụ. Ở câu 5, STT nghe đúng nhưng mô hình bỏ cụm “sử dụng” khi tìm kiếm. Mục cần tìm biến mất khỏi ba kết quả đầu dù điểm cao nhất tăng từ 0,385 lên 0,471.
