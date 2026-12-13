---
type: concept
scope: thesis
tags: [khai-niem, chua-xong]
tuan: 8
aliases: ["Xác suất giữ tài nguyên p"]
---
# Xác suất giữ tài nguyên p (sl-ProbResourceKeep)

Khi bộ đếm tái lựa chọn về 0, UE giữ tài nguyên cũ với xác suất p hoặc chọn mới. Hiện p là tham số cấu hình cố định. **Là tham số trung tâm của cơ chế nền được khảo sát.** Điều chỉnh p là một hướng thích nghi tiềm năng, không phải phương án bắt buộc (đề cương mục 8). Mọi điều chỉnh chỉ dùng tập giá trị TS 38.331 cho phép.

- **Nguồn:** [[01_Ali_2021_NR-V2X-Mode2-Overview|[1]]], [[03_3GPP_2021_TS38321-v16.6.0|[3]]], [[05_3GPP_2021_TS38331-v16.6.0|[5]]]
- **Liên quan:** [[Reselection-Counter]] · [[Resource-Reselection]] · [[SB-SPS]]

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


**Liên quan (khái niệm nền):** [[Reselection-Counter|Bộ đếm tái lựa chọn]] · [[SPS]] · [[Collision-Interference|Xung đột tài nguyên]]

**Nguồn đọc nền:** [[03_3GPP_2021_TS38321-v16.6.0|TS 38.321]] · [[RS_WP_5G-NR-V2X_Stuhlfauth|WP R&S tr. 60, 89]]

**Còn chưa rõ:**
-

> Viết xong định nghĩa thì đổi tag `chua-xong` thành `da-hieu`.
