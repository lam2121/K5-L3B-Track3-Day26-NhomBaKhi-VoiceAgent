# Heading Contract (`001-knowledge-domain` → `002-eval-and-docs`)

**Owner**: Nguyễn Duy Hưng (`2A202604110`)  
**Consumer**: Nguyễn Trọng Khiêm (`2A202604109`)  
**Rule**: Every non-null `"expect"` string in `eval/questions.json` MUST match one exact heading below (excluding the leading `## `). Do NOT alter punctuation or capitalization after marking **Status: LOCKED**.

**Domain**: Bảo hiểm y tế (BHYT) cho sinh viên — mức đóng, quyền lợi khám chữa bệnh, thủ tục thẻ BHYT  
**Người dùng mục tiêu**: Sinh viên đại học tại Việt Nam  
**Nguồn tài liệu**: Luật Bảo hiểm y tế (bản hợp nhất hiện hành, gồm sửa đổi 2024), các nghị định hướng dẫn, trang hỏi đáp của BHXH Việt Nam (baohiemxahoi.gov.vn)  
**Status**: LOCKED

1. `## Sinh viên có bắt buộc phải mua bảo hiểm y tế BHYT không?`
2. `## Mức đóng bảo hiểm y tế sinh viên là bao nhiêu tiền?`
3. `## Nhà nước hỗ trợ bao nhiêu phần trăm tiền BHYT cho sinh viên?`
4. `## Nộp tiền BHYT sinh viên ở đâu, hạn đóng lúc nào?`
5. `## Thẻ BHYT sinh viên có giá trị sử dụng từ khi nào?`
6. `## Đã có BHYT hộ gia đình thì có cần tham gia lại ở trường không?`
7. `## Khám đúng tuyến được BHYT chi trả mấy phần trăm chi phí?`
8. `## Đi khám trái tuyến hoặc vượt tuyến thì được hưởng thế nào?`
9. `## Đi khám BHYT cần mang theo giấy tờ gì?`
10. `## Dùng ứng dụng VssID thay thẻ BHYT giấy được không?`
11. `## Đổi nơi đăng ký khám chữa bệnh ban đầu như thế nào?`
12. `## Mất thẻ bảo hiểm y tế thì xin cấp lại thẻ BHYT ra sao?`
13. `## Cấp cứu ở bệnh viện bất kỳ có được BHYT thanh toán không?`
14. `## Tham gia BHYT liên tục 5 năm có quyền lợi gì?`
15. `## Tốt nghiệp ra trường thì thẻ BHYT sinh viên còn hạn đến khi nào?`
16. `## BHYT có chi trả khám răng, nhổ răng không?`
17. `## Tra cứu, kiểm tra thẻ BHYT còn hạn sử dụng bằng cách nào?`

## Ghi chú cho Track 002 (viết eval)

- Ngoài phạm vi rõ ràng: bảo hiểm xã hội/lương hưu, bảo hiểm xe máy, bảo hiểm nhân thọ thương mại, giá thuốc cụ thể, tin tức/thời tiết. Nên có ít nhất 1 câu "gần domain" (ví dụ bảo hiểm xe máy) để kiểm tra không lấy nhầm mục.
- Mục 7 và 8 giữ từ "tuyến" vì người dùng vẫn nói như vậy; câu trả lời sẽ giải thích theo quy định hiện hành (cấp chuyên môn kỹ thuật).
- Heading đã được kiểm tra với `KnowledgeBase.search`: mỗi heading đều ra top-1 với một câu diễn đạt lại (văn nói / không dấu), và không câu ngoài phạm vi nào vượt `KB_MIN_SCORE=0.2`.
