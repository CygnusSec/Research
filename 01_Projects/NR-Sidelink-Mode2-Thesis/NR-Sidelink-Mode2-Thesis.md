---
type: "project"
project_type: "Thesis"
title_en: "A Study of a Mobility-Adaptive Mechanism for Maintaining Communication between UEs in 5G NR Sidelink Mode 2 Networks"
title_vi: "Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2"
supervisor: "Assoc. Prof. Pham Thanh Giang"
status: "active"
start: "2026-11-05"
---
# A Study of a Mobility-Adaptive Mechanism for Maintaining Communication between UEs in 5G NR Sidelink Mode 2 Networks

*Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2*

## Quản lý
- [[Roadmap]]: mốc chính, kế hoạch nền tảng theo tuần, rủi ro
- [[Project-Map|Bản đồ đề tài]]: mục tiêu, câu hỏi, giả thuyết, nội dung (theo đề cương 20/11/2026)
- [[Reference-Number-Crosswalk]]: số trong đề cương ↔ số trong thư viện
- Kế hoạch tuần: `00_Management/Weekly-Plans/` · Buổi gặp thầy: `00_Management/meeting-notes/`

## Buổi gặp thầy
```dataview
TABLE WITHOUT ID file.link AS "Buổi gặp", date AS "Ngày"
FROM "01_Projects/NR-Sidelink-Mode2-Thesis/00_Management/meeting-notes"
SORT date DESC
```

## Papers of this project
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Paper", year AS "Year", status AS "Status", priority AS "Priority"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]])
SORT ref ASC
```

## Reading progress
```dataview
TABLE WITHOUT ID status AS "Status", length(rows) AS "Count"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]])
GROUP BY status
```

## Claims, questions, hypotheses, work packages
```dataview
TABLE WITHOUT ID file.link AS "Note", type AS "Type"
FROM "01_Projects" OR "02_Knowledge-Base"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]]) AND !contains(list("paper", "survey", "standard", "book", "code", "policy", "project"), type)
SORT type ASC, file.name ASC
```
