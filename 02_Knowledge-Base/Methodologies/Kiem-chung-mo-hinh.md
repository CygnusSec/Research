---
type: method
---
# Kiểm chứng mô hình mô phỏng

Tái hiện một kết quả đã công bố của [1] trên ns-3/5G-LENA trước khi dùng cho nghiên cứu mới; nếu sai khác thì xác định nguồn và ảnh hưởng đến câu hỏi nghiên cứu. Bộ đo chỉ tiêu tự viết được kiểm bằng trường hợp có đáp án biết trước. **Mốc: cuối 02/2027.**

- **Nguồn:** [[01_Ali_2021_NR-V2X-Mode2-Overview|[1]]], [[31_CTTC_2024_5G-LENA|[31]]], [[03_Todisco_2021_Mode2-OpenSource-Simulator|[3]]], [[04_Gonzalez_2023_Mode2-Optimal-Management|[4]]], [[05_Lusvarghi_2024_Link-Level-Sidelink|[5]]]

## Tài liệu nguồn
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái", findings AS "Kết quả chính"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE ref AND contains(this.file.outlinks, file.link)
SORT ref ASC
```

## Được dùng bởi
```dataview
LIST
FROM [[]] AND !"Research/02_Knowledge-Base/Paper-Notes"
SORT file.name ASC
```
