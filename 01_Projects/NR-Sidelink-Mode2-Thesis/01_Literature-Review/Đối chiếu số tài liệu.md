---
type: reference-map
project: ["[[NR-Sidelink-Mode2-Thesis]]"]
---
# Đối chiếu số tài liệu: đề cương (20/11/2026) ↔ thư viện 41 tài liệu

Vault đánh số theo **thư viện 41 tài liệu** (thuộc tính `ref`, tên file `NN_...`). Đề cương bản cập nhật 20/11/2026 có **27** tài liệu, đánh số khác (thuộc tính `ref_dc`).
- **Khi viết đề cương, luận văn hay slide báo cáo:** dùng số `ref_dc`.
- **Khi tìm file trong vault:** dùng số `ref`.

Từ [1] đến [14], hai cách đánh số trùng nhau. Từ [15] trở đi thì khác.

| Đề cương | Thư viện | Ghi chú tài liệu |
|---|---|---|
| [1] | [1] | [[01_Ali_2021_NR-V2X-Mode2-Overview]] |
| [2] | [2] | [[02_Garcia_2021_Tutorial-5G-NR-V2X]] |
| [3] | [3] | [[03_3GPP_2021_TS38321-v16.6.0]] |
| [4] | [4] | [[04_3GPP_2021_TS38214-v16.6.0]] |
| [5] | [5] | [[05_3GPP_2021_TS38331-v16.6.0]] |
| [6] | [6] | [[06_3GPP_2019_TR37885-v15.3.0]] |
| [7] | [7] | [[07_CTTC_2024_5G-LENA]] |
| [8] | [8] | [[08_Todisco_2021_Mode2-OpenSource-Simulator]] |
| [9] | [9] | [[09_Gonzalez_2023_Mode2-Optimal-Management]] |
| [10] | [10] | [[10_Lusvarghi_2024_Link-Level-Sidelink]] |
| [11] | [11] | [[11_Lusvarghi_2023_SPS-vs-Dynamic]] |
| [12] | [12] | [[12_Rolich_2025_Rethinking-Persistent-Scheduling]] |
| [13] | [13] | [[13_Rolich_2024_AoI-Persistence-Propagation]] |
| [14] | [14] | [[14_Bezmenov_2026_AoI-SPS]] |
| [15] | [32] | [[32_Bazzi_2021_Sidelink-Design-Review]] |
| [16] | [18] | [[18_Rolich_2024_AoI-Congestion-Control]] |
| [17] | [17] | [[17_Dayal_2023_Adaptive-RRI]] |
| [18] | [20] | [[20_Xu_2026_Velocity-Adaptive-AoI]] |
| [19] | [33] | [[33_LeManhTuan_2025_Smart-RSU]] |
| [20] | [35] | [[35_ETSI_2019_EN302637-2-CAM-v1.4.1]] |
| [21] | [25] | [[25_Bazzi_2026_Repetitions-SIC]] |
| [22] | [31] | [[31_Annu_2024_Survey-6G-Sidelink]] |
| [23] | [34] | [[34_TTg_2024_QD36-QuyHoach-HaTangTTTT]] |
| [24] | [36] | [[36_Kaul_2012_Real-Time-Status]] |
| [25] | [37] | [[37_AbdelAziz_2018_URLLC-AoI-Tail]] |
| [26] | [38] | [[38_Su_2001_Mobility-Prediction]] |
| [27] | [41] | [[41_Law_2015_Simulation-Modeling-Analysis]] |

## Tự cập nhật
```dataview
TABLE WITHOUT ID ref_dc AS "Đề cương", ref AS "Thư viện", file.link AS "Tài liệu", status AS "Đọc"
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ref_dc
SORT ref_dc ASC
```

## Tài liệu trong thư viện nhưng không có trong đề cương
```dataview
LIST
FROM "02_Knowledge-Base/Paper-Notes"
WHERE ref AND !ref_dc
SORT ref ASC
```
