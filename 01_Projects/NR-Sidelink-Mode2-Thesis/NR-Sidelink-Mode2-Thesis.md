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

## Papers of this project
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Paper", year AS "Year", status AS "Status", priority AS "Priority"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]])
SORT ref ASC
```

## Reading progress
```dataview
TABLE WITHOUT ID status AS "Status", length(rows) AS "Count"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]])
GROUP BY status
```

## Claims, questions, hypotheses, work packages
```dataview
TABLE WITHOUT ID file.link AS "Note", type AS "Type"
FROM "Research"
WHERE contains(project, [[NR-Sidelink-Mode2-Thesis]]) AND !contains(list("paper", "survey", "standard", "book", "code", "policy", "project"), type)
SORT type ASC, file.name ASC
```
