---
type: concept
scope: thesis
---
# Bộ đếm tái lựa chọn (SL_RESOURCE_RESELECTION_COUNTER)

Đặt bằng số nguyên ngẫu nhiên khi chọn tài nguyên (5–15 chu kỳ với RRI 100 ms), giảm sau mỗi chu kỳ phát; về 0 thì ra quyết định giữ/tái lựa chọn.

- **Nguồn:** [[28_3GPP_2021_TS38321-v16.6.0|[28]]]
- **Liên quan:** [[Xac-suat-giu-p]]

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
