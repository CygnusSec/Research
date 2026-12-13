# Bảng điều khiển

**Bắt đầu tại:** [[Lộ trình]] · [[Ban-do-de-tai|Bản đồ đề tài]] · [[NR-Sidelink-Mode2-Thesis|Trang đề tài]]
**Tuần này:** [[Tuần 02]] · **Buổi gặp sắp tới:** [[2026-12-15 Bao cao tien do]]

Cần plugin **Dataview** cho các bảng và **Tasks** cho danh sách việc.

## Việc chưa xong theo tuần
```tasks
not done
path includes Ke-hoach-tuan
group by filename
```

## Việc chưa xong từ các buổi gặp thầy
```tasks
not done
path includes meeting-notes
group by filename
```

## Khái niệm chưa hiểu
```dataview
TABLE tuan AS "Tuần", type AS "Loại"
FROM #chua-xong
SORT tuan ASC
```

## Bài kiểm tra
```dataview
TABLE sections AS "Mục", tuan AS "Tuần", lan_lam AS "Số lần làm", diem_gan_nhat AS "Điểm gần nhất"
FROM "02_Knowledge-Base/Self-Tests"
SORT tuan ASC
```

## Nguồn nền chưa đọc (sách, white paper)
```dataview
TABLE book AS "Sách", status AS "Trạng thái"
FROM "02_Knowledge-Base/Book-Notes"
WHERE status != "reviewed"
SORT file.name ASC
```

## Tài liệu ưu tiên cao chưa đọc
```dataview
TABLE WITHOUT ID ref_dc AS "Đề cương", ref AS "Thư viện", file.link AS "Tài liệu", status AS "Trạng thái"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE priority = "high" AND status != "reviewed"
SORT ref ASC
```
