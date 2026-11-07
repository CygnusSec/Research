---
type: moc
---
# **Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2**

**Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2**

Định nghĩa trung tâm: [[Duy-tri-lien-lac]] · Biến điều khiển: [[Xac-suat-giu-p]] · Đầu vào: [[Thoi-gian-tiep-xuc-du-bao]] · Chỉ tiêu: [[Ty-le-thong-tin-du-moi]]

```mermaid
flowchart TD
  ND1["ND1: Tổng quan & lý thuyết"] --> GAP["LD09: Khoảng trống<br/>vận tốc tương đối biến thiên"]
  LIT["Luận điểm LD01–LD08"] --> GAP
  GAP --> Q1["Q1: Di động thay đổi ảnh hưởng<br/>độ mới thông tin dưới p cố định?"]
  GAP --> Q2["Q2: p thích nghi theo thời gian tiếp xúc<br/>có tốt hơn p cố định?"]
  Q2 --> H1["H1: Tăng tỷ lệ thông tin đủ mới<br/>khi di động thay đổi"]
  Q2 --> H2["H2: Không thua kém quá biên<br/>khi không di động tương đối"]
  ND2["ND2: Mô hình, kiểm chứng, chỉ tiêu"] --> ND3
  Q1 --> ND3["ND3: Khảo sát & đề xuất cơ chế"]
  ND3 --> ND4["ND4: Đánh giá so với đối chứng"]
  H1 --> ND4
  H2 --> ND4
  ND2 --> M["Chỉ tiêu: tỷ lệ thời gian<br/>thông tin đủ mới"]
  M -.-> H1
  M -.-> H2
```

## Mục tiêu
- **MT1** Cơ sở lý thuyết & mô hình mô phỏng đã kiểm chứng → [[ND1]], [[ND2]]
- **MT2** Ảnh hưởng của di động thay đổi đến hiệu quả giữ tài nguyên → [[Q1]], [[ND3]]
- **MT3** Đề xuất cơ chế điều chỉnh p theo thời gian tiếp xúc dự báo → [[ND3]]
- **MT4** Đánh giá so với đối chứng, xác định điều kiện áp dụng → [[Q2]], [[H1]], [[H2]], [[ND4]]

## Câu hỏi & giả thuyết
[[Q1]] · [[Q2]] · [[H1]] · [[H2]]

## Nội dung
[[ND1]] · [[ND2]] · [[ND3]] · [[ND4]]

## Luận điểm theo vai trò
```dataview
TABLE WITHOUT ID file.link AS "Luận điểm", section AS "Mục", choice(verified, "✅", "⬜") AS "Đã kiểm"
FROM "Research/02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim"
GROUP BY role
```

## Tài liệu → được dùng cho gì
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Đọc",
  filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis")) AS "Luận điểm",
  filter(file.inlinks, (l) => contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/")) AS "Khái niệm / PP"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE ref
SORT ref ASC
```

## ⚠️ Tài liệu chưa được luận điểm hay khái niệm nào dùng
```dataview
LIST
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE ref AND length(filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis") OR contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/"))) = 0
SORT ref ASC
```

## ⚠️ Luận điểm chưa đối chiếu với bài gốc
```dataview
LIST
FROM "Research/02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim" AND verified != true
SORT file.name ASC
```
