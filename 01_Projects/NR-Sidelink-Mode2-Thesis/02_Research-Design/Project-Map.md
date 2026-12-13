---
type: moc
---
# **Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2**

> [!info] Cập nhật 13/12/2026 theo đề cương bản 20/11/2026
> Đề tài **khảo sát** ảnh hưởng của di động và **đánh giá tính khả thi** của các hướng thích nghi. Không giả định trước rằng phương án thích nghi chắc chắn cải thiện hiệu năng. H1, H2 chỉ kiểm định khi ND3 chọn được phương án. Kế hoạch theo tuần: [[Roadmap]].

Định nghĩa trung tâm: [[Contact-Maintenance]] · Cơ chế nền: [[Resource-Keep-Probability-p]] cố định · Hướng thích nghi tiềm năng (không bắt buộc): [[Predicted-Contact-Time]], điều chỉnh p · Chỉ tiêu: [[Fresh-Info-Ratio]]

```mermaid
flowchart TD
  ND1["ND1: Tổng quan & lý thuyết"] --> GAP["LD09: Khoảng trống<br/>vận tốc tương đối biến thiên"]
  LIT["Luận điểm LD01–LD08"] --> GAP
  GAP --> Q1["Q1: Di động thay đổi ảnh hưởng<br/>độ mới thông tin dưới p cố định?"]
  GAP --> Q2["Q2: Hướng thích nghi nào khả thi,<br/>có cải thiện so với p cố định?"]
  Q2 -.->|nếu chọn được phương án| H1["H1: Tăng tỷ lệ thông tin đủ mới<br/>khi di động thay đổi"]
  Q2 -.->|nếu chọn được phương án| H2["H2: Không thua kém quá biên<br/>khi không di động tương đối"]
  ND2["ND2: Mô hình, kiểm chứng, chỉ tiêu"] --> ND3
  Q1 --> ND3["ND3: Khảo sát & đánh giá khả thi"]
  Q2 --> ND3
  ND3 --> ND4["ND4: Đánh giá & định hướng cải tiến"]
  H1 --> ND4
  H2 --> ND4
  ND2 --> M["Chỉ tiêu: tỷ lệ thời gian<br/>thông tin đủ mới"]
  M -.-> H1
  M -.-> H2
```

## Mục tiêu
- **MT1** Xác lập cơ sở lý thuyết về lựa chọn và duy trì tài nguyên; xây dựng và kiểm tra mô hình mô phỏng → [[ND1]], [[ND2]]
- **MT2** Khảo sát, phân tích ảnh hưởng của điều kiện di động đến hiệu quả lựa chọn, duy trì tài nguyên và độ mới thông tin → [[Q1]], [[ND3]]
- **MT3** Đánh giá tính khả thi của các hướng thích nghi (ví dụ thời gian tiếp xúc dự báo, điều chỉnh p), làm cơ sở chọn phương án → [[Q2]], [[ND3]]
- **MT4** Đánh giá kết quả khảo sát và phương án được chọn (nếu có); xác định khả năng áp dụng, giới hạn, định hướng cải tiến → [[Q2]], [[H1]], [[H2]], [[ND4]]

## Câu hỏi & giả thuyết
[[Q1]] · [[Q2]] · [[H1]] · [[H2]]

## Nội dung
[[ND1]] · [[ND2]] · [[ND3]] · [[ND4]]

## Luận điểm theo vai trò
```dataview
TABLE WITHOUT ID file.link AS "Luận điểm", section AS "Mục", choice(verified, "✅", "⬜") AS "Đã kiểm"
FROM "02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim"
GROUP BY role
```

## Tài liệu → được dùng cho gì
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Đọc",
  filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis")) AS "Luận điểm",
  filter(file.inlinks, (l) => contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/")) AS "Khái niệm / PP"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ref
SORT ref ASC
```

## ⚠️ Tài liệu chưa được luận điểm hay khái niệm nào dùng
```dataview
LIST
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ref AND length(filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis") OR contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/"))) = 0
SORT ref ASC
```

## ⚠️ Luận điểm chưa đối chiếu với bài gốc
```dataview
LIST
FROM "02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim" AND verified != true
SORT file.name ASC
```
