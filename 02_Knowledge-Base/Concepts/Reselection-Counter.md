---
type: concept
scope: thesis
tags: [khai-niem, chua-xong]
tuan: 8
aliases: ["Bộ đếm tái lựa chọn"]
---
# Bộ đếm tái lựa chọn (SL_RESOURCE_RESELECTION_COUNTER)

Đặt bằng số nguyên ngẫu nhiên khi chọn tài nguyên (5–15 chu kỳ với RRI 100 ms), giảm sau mỗi chu kỳ phát; về 0 thì ra quyết định giữ/tái lựa chọn.

- **Nguồn:** [[03_3GPP_2021_TS38321-v16.6.0|[3]]]
- **Liên quan:** [[Resource-Keep-Probability-p]]

## Tài liệu nguồn
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái", findings AS "Kết quả chính"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ref AND contains(this.file.outlinks, file.link)
SORT ref ASC
```

## Được dùng bởi (luận điểm, nội dung, giả thuyết)
```dataview
LIST
FROM [[]] AND !"02_Knowledge-Base/Paper-Notes"
SORT file.name ASC
```

## Ghi chú của tôi

## Tự giải thích (lời của mình)
**Gặp lần đầu ở:** [[Week 08]]

**Định nghĩa (lời của mình):**


**Vì sao quan trọng với đề tài:**


**Liên quan (khái niệm nền):** [[SPS]] · [[Resource-Keep-Probability-p|Xác suất giữ tài nguyên p]] · [[RRI]]

**Nguồn đọc nền:** [[Dahlman Ch.23]] · [[03_3GPP_2021_TS38321-v16.6.0|TS 38.321]] · [[RS_WP_5G-NR-V2X_Stuhlfauth|WP R&S tr. 60]]

**Còn chưa rõ:**
-

> Viết xong định nghĩa thì đổi tag `chua-xong` thành `da-hieu`.
