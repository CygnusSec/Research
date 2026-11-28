# Literature Matrix — NR Sidelink Mode 2

> Bảng này tự cập nhật từ thuộc tính (properties) của các ghi chú trong `02_Knowledge-Base/Paper-Notes`.
> Muốn sửa dữ liệu: mở ghi chú tài liệu và điền vào phần Properties ở đầu ghi chú.

## 1. Tiến độ đọc
```dataview
TABLE WITHOUT ID status AS "Trạng thái", length(rows) AS "Số tài liệu"
FROM "02_Knowledge-Base/Paper-Notes"
GROUP BY status
```

## 2. Ưu tiên cao chưa đọc
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", category AS "Nhóm"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE priority = "high" AND status = "to-read"
SORT ref ASC
```

## 3. Ma trận phân tích chính
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", status AS "TT", problem AS "Vấn đề", method AS "Phương pháp", params AS "Tham số", mobility AS "Mobility", baseline AS "Baseline", metrics AS "Metrics", findings AS "Kết quả", limitations AS "Hạn chế", ns3 AS "ns-3", supports AS "Hỗ trợ"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE type = "paper" OR type = "survey"
SORT ref ASC
```

## 4. Độ phủ chủ đề (tìm research gap)
Chủ đề có ít tài liệu là ứng viên cho khoảng trống nghiên cứu.
```dataviewjs
const pages = dv.pages('"02_Knowledge-Base/Paper-Notes"');
const map = {};
for (const p of pages) for (const t of (p.topics ?? [])) {
  const k = (t && t.path) ? t.path.split("/").pop().replace(".md", "") : String(t).replace(/\[|\]/g, "");
  (map[k] ??= []).push(p);
}
dv.table(["Chủ đề", "Số tài liệu", "Tài liệu"],
  Object.entries(map).sort((a, b) => b[1].length - a[1].length).map(([k, ps]) =>
    [dv.fileLink(k), ps.length, ps.sort((a, b) => a.ref - b.ref).map(p => dv.fileLink(p.file.path, false, String(p.ref).padStart(2, "0"))).join(" · ")]));
```

## 5. Ứng viên baseline cho mô phỏng
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", baseline AS "Baseline của họ", ns3 AS "Tái lập ns-3"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ns3 = "có" OR contains(file.tags, "baseline")
SORT ref ASC
```

## 6. Đã đọc nhưng chưa phân tích xong
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE (status = "reviewed" OR status = "reading") AND (!findings OR findings = "")
SORT ref ASC
```

## 7. Theo nhóm
```dataview
TABLE WITHOUT ID key AS "Nhóm", length(rows) AS "Số", rows.file.link AS "Tài liệu"
FROM "Research/02_Knowledge-Base/Paper-Notes"
GROUP BY category
SORT key ASC
```
