---
type: concept
scope: thesis
---
# Duy trì liên lạc (định nghĩa của đề tài)

Máy thu luôn có thông tin trạng thái **đủ mới** của UE nguồn trong suốt thời gian hai UE còn ở gần nhau. Vì truyền quảng bá không thiết lập kết nối riêng, *không* mang nghĩa duy trì kết nối hay chuyển giao.

- **Nguồn:** — (định nghĩa của đề tài)
- **Liên quan:** [[Ty-le-thong-tin-du-moi]] · [[AoI]]

## Tài liệu nguồn
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái", findings AS "Kết quả chính"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE ref AND contains(this.file.outlinks, file.link)
SORT ref ASC
```

## Được dùng bởi (luận điểm, nội dung, giả thuyết)
```dataview
LIST
FROM [[]] AND !"Research/02_Knowledge-Base/Paper-Notes"
SORT file.name ASC
```

## Ghi chú của tôi
