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

- Phần việc đã làm: (Track `003-tuning-and-bonus` — sẽ bổ sung sau CP4/CP5)
- Commit / file chính: `specs/003-tuning-and-bonus/`, `report/README.md`, `src/voice_agent/`, `tests/`
- Điều học được: (cập nhật sau khi hoàn thành)

## NguyenDuyHung-2A202604110

- Phần việc đã làm (Track `001-knowledge-domain`, CP2):
  - Đề xuất 3 domain, cả nhóm chốt domain **Bảo hiểm y tế cho sinh viên**; viết và khoá contract 17 heading trong `specs/001-knowledge-domain/contracts/headings.md` để Track 002 viết eval song song.
  - Viết `knowledge/faq.md` 17 mục từ nguồn chính thức (Luật BHYT sửa đổi 2024, Nghị định 188/2025/NĐ-CP, công văn BHXH Việt Nam về BHYT HSSV năm học 2026–2027, lương cơ sở 2.530.000 đồng từ 1/7/2026); câu trả lời viết theo văn nói, không markdown. Kiểm tra retrieval: 17/17 câu diễn đạt lại ra đúng mục top-1, 7/8 câu ngoài phạm vi bị chặn.
  - Đặt `AGENT_NAME`, `AGENT_GREETING`, `AGENT_PERSONA` cho domain trong `.env.example`.
  - Chạy thử end-to-end bằng giọng với OpenRouter (LLM) + Deepgram `nova-3` (STT) + Cartesia (TTS); phát hiện bot tự nhận đọc được ảnh và chấp nhận tra thông tin BHYT của người khác, soạn patch thêm 3 quy tắc cho `prompts.py` (đã test trước/sau) và chuyển cho Track 003.
- Commit / file chính: `10e6b02` (contract + khung FAQ), `90e61dc` (`.env.example`), `ed75549` (17 câu trả lời) — `specs/001-knowledge-domain/contracts/headings.md`, `knowledge/faq.md`, `.env.example`
- Điều học được:
  - Với retrieval từ khoá, heading quyết định độ chính xác: lần đầu chỉ 11/17 câu đúng; phải đưa từ đồng nghĩa người dùng hay nói vào heading và tránh hai heading dùng chung từ khoá chính mới đạt 17/17.
  - Một từ vô hại trong heading (như "kết quả", "bệnh viện") có thể làm câu ngoài phạm vi lọt qua ngưỡng `KB_MIN_SCORE`.
  - Knowledge base đúng chưa đủ để chống bịa: system prompt phải nói rõ giới hạn của agent, nếu không LLM tự nhận khả năng không có.
  - `voice-agent check --online` chỉ thử key của LLM; key dùng cho cổng trung gian vẫn báo "hợp lệ" dù STT/TTS sẽ lỗi 401.

## NguyenTrongKhiem-2A202604109

- Phần việc đã làm: (Track `002-eval-and-docs` — sẽ bổ sung sau CP3/CP5)
- Commit / file chính: `specs/002-eval-and-docs/`, `eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`
- Điều học được: (cập nhật sau khi hoàn thành)
