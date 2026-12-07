# Bảng điều khiển

Bắt đầu tại [[Tuần 01]]. Hai bảng dưới cần plugin **Dataview**; danh sách việc cần plugin **Tasks**.

## Việc chưa xong
```tasks
not done
path includes 00-Ke-hoach
group by filename
```

## Khái niệm chưa hiểu
```dataview
TABLE tuan AS "Tuần"
FROM #chua-xong
SORT tuan ASC
```

## Nguồn chưa đọc
```dataview
TABLE trangthai AS "Trạng thái"
FROM "20-Nguon"
WHERE trangthai = "chua-doc"
```
