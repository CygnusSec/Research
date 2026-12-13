#!/usr/bin/env python3
"""
Tạo Literature Matrix có liên kết cho 41 tài liệu NR-V2X Mode 2 (dùng với Obsidian + Dataview).

Cách chạy (ở thư mục gốc vault Research/; đường dẫn tự tính theo vị trí script):
    python make_matrix.py          # tạo ghi chú + khái niệm + ma trận + xuất CSV
    python make_matrix.py --csv    # chỉ xuất lại CSV từ ghi chú (sau khi bạn đã điền)

Script KHÔNG BAO GIỜ ghi đè ghi chú đã có -> chạy lại an toàn.

Tạo ra (trong vault Research/):
    02_Knowledge-Base/Paper-Notes/NN_TacGia_Nam_TuKhoa.md   (41 ghi chú, có thuộc tính)
    02_Knowledge-Base/Concepts/*.md                         (khái niệm, tự liệt kê tài liệu liên quan)
    02_Knowledge-Base/Research-Questions/H1.md, H2.md       (giả thuyết, tự liệt kê bằng chứng)
    01_Projects/NR-Sidelink-Mode2-Thesis/01_Literature-Review/Literature-Matrix.md  (bảng điều khiển)
    01_Projects/NR-Sidelink-Mode2-Thesis/01_Literature-Review/literature-matrix.csv (mở bằng Excel)
    03_Templates/Paper-Review.md                            (template cho tài liệu mới)
"""
import argparse
import csv
import json
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
NOTES = "02_Knowledge-Base/Paper-Notes"
CONCEPTS = "02_Knowledge-Base/Concepts"
RQ = "02_Knowledge-Base/Research-Questions"
LITREV = "01_Projects/NR-Sidelink-Mode2-Thesis/01_Literature-Review"
PDF_BASE = "00_Inbox/NR-V2X_41Papers"

GROUPS = {
    "01": "01_Overview_Survey",
    "02": "02_Simulation_Evaluation",
    "03": "03_Scheduling_SPS_ReEvaluation",
    "04": "04_AoI_AgeOfInformation",
    "05": "05_ResourceAllocation_Improvements",
    "06": "06_Standards_3GPP_ETSI",
    "07": "07_Methodology_Statistics",
    "08": "08_Other",
}

# Khái niệm: tên ghi chú -> mô tả ngắn
CONCEPT_DESC = {
    "SB-SPS": "Sensing-Based Semi-Persistent Scheduling: UE cảm nhận kênh, chọn tài nguyên và giữ (đặt trước) trong nhiều chu kỳ RRI.",
    "Dynamic-Scheduling": "Lập lịch động: chọn tài nguyên mới cho từng gói, không đặt trước chu kỳ tiếp theo.",
    "Sensing-Exclusion": "Cửa sổ cảm nhận, loại trừ tài nguyên theo ngưỡng RSRP và tập tài nguyên ứng viên (TS 38.214 §8.1.4).",
    "Resource-Reselection": "Tính bền vững tài nguyên: bộ đếm reselection, xác suất giữ tài nguyên (sl-ProbResourceKeep), RRI.",
    "Re-Evaluation": "Re-evaluation / pre-emption: kiểm tra lại tài nguyên đã chọn trước khi truyền để tránh va chạm (TS 38.321 §5.22.1.2).",
    "AoI": "Age of Information: độ tươi của thông tin trạng thái nhận được.",
    "PRR-Reliability": "Độ tin cậy: Packet Reception Ratio, PDR, PIR theo khoảng cách.",
    "Collision-Interference": "Va chạm tài nguyên, nhiễu đa truy nhập, half-duplex, hidden node.",
    "Congestion-Control": "Điều khiển nghẽn: CBR, CR, điều chỉnh tham số theo tải kênh.",
    "Retransmission-SIC": "Truyền lặp (blind retransmission/HARQ) và khử nhiễu SIC/NOMA.",
    "Mobility": "Mô hình di động, dự đoán chuyển động, chênh lệch vận tốc, thời gian tiếp xúc.",
    "Simulation-Tools": "Công cụ mô phỏng: ns-3/5G-LENA, WiLabV2Xsim, MoReV2X…; kịch bản TR 37.885.",
    "Analytical-Model": "Mô hình giải tích: xác suất va chạm, PRR, AoI dạng đóng.",
    "Traffic-Model": "Mô hình lưu lượng: CAM tuần hoàn/không tuần hoàn, kích thước gói thay đổi.",
    "Simulation-Methodology": "Phương pháp luận mô phỏng & thống kê: thiết kế thí nghiệm, số lần lặp, khoảng tin cậy.",
}

# (số, nhóm, tên file, tên gốc, tác giả, năm, nơi đăng, doi/link, loại, chủ đề, ưu tiên gợi ý, mục cần đọc)
R = [
    (1, "02", "Ali_2021_NR-V2X-Mode2-Overview", "3GPP NR V2X Mode 2: Overview, Models and System-Level Evaluation", "Ali, Lagén, Giupponi, Rouil", 2021, "IEEE Access", "10.1109/ACCESS.2021.3090855", "paper", ["SB-SPS", "Sensing-Exclusion", "Simulation-Tools", "PRR-Reliability"], "high", ""),
    (2, "01", "Garcia_2021_Tutorial-5G-NR-V2X", "A Tutorial on 5G NR V2X Communications", "Garcia, Molina-Galan, Boban et al.", 2021, "IEEE Communications Surveys & Tutorials", "10.1109/COMST.2021.3057017", "survey", ["SB-SPS", "Sensing-Exclusion", "Re-Evaluation"], "high", ""),
    (8, "02", "Todisco_2021_Mode2-OpenSource-Simulator", "Performance Analysis of Sidelink 5G-V2X Mode 2 Through an Open-Source Simulator", "Todisco, Bartoletti, Campolo, Molinaro, Berthet, Bazzi", 2021, "IEEE Access", "10.1109/ACCESS.2021.3121151", "paper", ["SB-SPS", "Simulation-Tools", "PRR-Reliability"], "medium", ""),
    (9, "02", "Gonzalez_2023_Mode2-Optimal-Management", "Performance Evaluation and Optimal Management of Mode 2 V2X Communications in 5G Networks", "González, Estrada, Garcia-Roger, Monserrat", 2023, "IEEE Access", "10.1109/ACCESS.2023.3333680", "paper", ["SB-SPS", "Resource-Reselection", "PRR-Reliability"], "medium", ""),
    (10, "02", "Lusvarghi_2024_Link-Level-Sidelink", "Link Level Analysis of NR V2X Sidelink Communications", "Lusvarghi, Coll-Perales, Gozalvez, Merani", 2024, "IEEE Internet of Things Journal", "10.1109/JIOT.2024.3402551", "paper", ["PRR-Reliability", "Simulation-Tools"], "medium", ""),
    (11, "03", "Lusvarghi_2023_SPS-vs-Dynamic", "A comparative analysis of the semi-persistent and dynamic scheduling schemes in NR-V2X mode 2", "Lusvarghi, Molina-Galan, Coll-Perales, Gozalvez, Merani", 2023, "Vehicular Communications", "10.1016/j.vehcom.2023.100628", "paper", ["SB-SPS", "Dynamic-Scheduling", "Traffic-Model", "PRR-Reliability"], "high", ""),
    (15, "03", "MolinaGalan_2024_ReEvaluation", "On the Impact of Re-Evaluation in 5G NR V2X Mode 2", "Molina-Galan, Lusvarghi, Coll-Perales, Gozalvez, Merani", 2024, "IEEE Transactions on Vehicular Technology", "10.1109/TVT.2023.3318235", "paper", ["Re-Evaluation", "Collision-Interference", "Traffic-Model"], "high", ""),
    (16, "03", "MolinaGalan_2026_Selective-ReEvaluation", "A Selective Re-Evaluation Mechanism for 5G NR V2X Mode 2 Communications", "Molina-Galan, Gozalvez, Coll-Perales", 2026, "IEEE Transactions on Vehicular Technology", "10.1109/TVT.2025.3597549", "paper", ["Re-Evaluation", "Retransmission-SIC", "Analytical-Model"], "high", ""),
    (12, "03", "Rolich_2025_Rethinking-Persistent-Scheduling", "Rethinking Persistent Scheduling in 5G New Radio Vehicle-to-Everything Sidelink Communications", "Rolich, Yildiz, Turcanu, Vinel, Baiocchi", 2025, "IEEE Access", "10.1109/ACCESS.2025.3611486", "paper", ["SB-SPS", "Resource-Reselection", "AoI"], "high", ""),
    (13, "04", "Rolich_2024_AoI-Persistence-Propagation", "Understanding the impact of persistence and propagation on the Age of Information of broadcast traffic in 5G NR-V2X sidelink communications", "Rolich, Turcanu, Vinel, Baiocchi", 2024, "Computer Networks", "10.1016/j.comnet.2024.110503", "paper", ["AoI", "Resource-Reselection", "SB-SPS"], "high", ""),
    (17, "04", "Dayal_2023_Adaptive-RRI", "Adaptive RRI Selection Algorithms for Improved Cooperative Awareness in Decentralized NR-V2X", "Dayal, Shah, Dhillon, Reed", 2023, "IEEE Access", "10.1109/ACCESS.2023.3336686", "paper", ["SB-SPS", "AoI", "Resource-Reselection"], "medium", ""),
    (20, "04", "Xu_2026_Velocity-Adaptive-AoI", "Enhanced Velocity-Adaptive Scheme: Joint Fair Access and Age of Information Optimization in Vehicular Networks", "Xu, Wu, Fan et al.", 2026, "IEEE Transactions on Mobile Computing", "10.1109/TMC.2025.3617145", "paper", ["AoI", "Mobility", "SB-SPS", "Re-Evaluation"], "high", ""),
    (19, "05", "Yin_2024_Reuse-Distance", "Reuse Distance-Aided Resource Selection Mechanisms for NR-V2X Sidelink Communication", "Yin, Hwang", 2024, "Sensors", "10.3390/s24010253", "paper", ["Sensing-Exclusion", "Collision-Interference"], "medium", ""),
    (21, "02", "Elsharief_2025_Mode2-Analytical", "Advancing NR-V2X: Evaluating Mode 2 Performance Through Analytical Modeling and Simulations", "Elsharief, Sabuj, Jeong, Jo", 2025, "IEEE Access", "10.1109/ACCESS.2025.3596946", "paper", ["Analytical-Model", "PRR-Reliability", "SB-SPS"], "medium", ""),
    (22, "05", "Tabassum_2025_Collision-Probabilities", "Collision Probabilities Between User Equipment Using 5G NR Sidelink Time-Domain-Based Resource Allocation in C-V2X", "Tabassum, Oliveira", 2025, "Electronics", "10.3390/electronics14040751", "paper", ["Collision-Interference", "Analytical-Model"], "medium", ""),
    (23, "02", "Rehman_2023_Multiple-Access-Interference", "On the Impact of Multiple Access Interference in LTE-V2X and NR-V2X Sidelink Communications", "Rehman, Valentini, Cinque, Di Marco, Santucci", 2023, "Sensors", "10.3390/s23104901", "paper", ["Collision-Interference", "PRR-Reliability"], "low", ""),
    (24, "05", "Todisco_2024_Full-Duplex-Collision", "Full duplex based collision detection to enhance the V2X sidelink autonomous mode", "Todisco, Campolo, Molinaro, Berthet, Stirling-Gallacher, Bazzi", 2024, "Computer Networks", "10.1016/j.comnet.2024.110763", "paper", ["Collision-Interference", "Resource-Reselection"], "medium", ""),
    (25, "05", "Bazzi_2026_Repetitions-SIC", "Exploiting Repetitions and Interference Cancellation for the 6G-V2X Sidelink Autonomous Mode", "Bazzi, Todisco, Molinaro, Berthet, Stirling-Gallacher, Campolo", 2026, "IEEE Transactions on Vehicular Technology", "10.1109/TVT.2025.3592028", "paper", ["Retransmission-SIC", "Collision-Interference"], "medium", ""),
    (26, "05", "Elsharief_2026_CRSE", "Cooperative Resource Status Exchange for Reliable Vehicular Sidelink Broadcasts", "Elsharief, Sabuj, Kwon, Jo", 2026, "IEEE Open Journal of Intelligent Transportation Systems", "10.1109/OJITS.2026.3671296", "paper", ["Sensing-Exclusion", "PRR-Reliability", "Collision-Interference"], "medium", ""),
    (27, "02", "Guerra_2025_Coexisting-Traffic", "Performance Evaluation of 5G New Radio V2X Sidelink for Coexisting Traffic", "Guerra, Luís, Rito", 2025, "IEEE Access", "10.1109/ACCESS.2025.3590868", "paper", ["SB-SPS", "Dynamic-Scheduling", "Traffic-Model"], "medium", ""),
    (28, "05", "Srivastava_2023_HighFreq-Power-Control", "Enhanced Distributed Resource Selection and Power Control for High Frequency NR V2X Sidelink", "Srivastava, Datta, Goyal et al.", 2023, "IEEE Access", "10.1109/ACCESS.2023.3295822", "paper", ["Sensing-Exclusion", "Collision-Interference"], "low", ""),
    (29, "05", "Fu_2024_Multi-Hop-Relay", "Generalized Multi-Hop NR Sidelink Relay for Future V2X Communication", "Fu, Liu", 2024, "IEEE/ACM Transactions on Networking", "10.1109/TNET.2023.3327754", "paper", ["PRR-Reliability"], "low", ""),
    (30, "01", "Wael_2025_Survey-Resource-Allocation", "Leveraging 3GPP Features and Optimization Techniques for 5G NR-V2X Resource Allocation: A Survey", "Wael, Dogheche, Armi, Subekti, Dayoub", 2025, "IEEE Open Journal of Intelligent Transportation Systems", "10.1109/OJITS.2025.3584024", "survey", ["SB-SPS", "Sensing-Exclusion", "Resource-Reselection"], "medium", ""),
    (31, "01", "Annu_2024_Survey-6G-Sidelink", "Towards 6G V2X Sidelink: Survey of Resource Allocation—Mathematical Formulations, Challenges, and Proposed Solutions", "Annu, Rajalakshmi", 2024, "IEEE Open Journal of Vehicular Technology", "10.1109/OJVT.2024.3368240", "survey", ["SB-SPS", "Analytical-Model"], "medium", ""),
    (32, "01", "Bazzi_2021_Sidelink-Design-Review", "On the Design of Sidelink for Cellular V2X: A Literature Review and Outlook for Future", "Bazzi, Berthet, Campolo, Masini, Molinaro, Zanella", 2021, "IEEE Access", "10.1109/ACCESS.2021.3094161", "survey", ["SB-SPS", "Collision-Interference"], "medium", ""),
    (33, "08", "LeManhTuan_2025_Smart-RSU", "A smart roadside unit with integrated vision and 24 GHz IOT radar for real-time behavior prediction and V2X communication", "Lê Mạnh Tuấn, Nguyễn Tiến Việt, Nguyễn Văn Long, Nguyễn Văn Nghĩa, Trần Anh Dũng", 2025, "Tạp chí NC KH&CN Quân sự (IITE)", "10.54939/1859-1043.j.mst.IITE.2025.35-44", "paper", ["Mobility"], "low", ""),
    (4, "06", "3GPP_2021_TS38214-v16.6.0", "TS 38.214 V16.6.0 — NR; Physical layer procedures for data (Rel-16)", "3GPP", 2021, "ETSI TS 138 214", "", "standard", ["Sensing-Exclusion"], "high", "8.1.4"),
    (3, "06", "3GPP_2021_TS38321-v16.6.0", "TS 38.321 V16.6.0 — NR; MAC protocol specification (Rel-16)", "3GPP", 2021, "ETSI TS 138 321", "", "standard", ["SB-SPS", "Resource-Reselection", "Re-Evaluation"], "high", "5.22.1.1, 5.22.1.2"),
    (5, "06", "3GPP_2021_TS38331-v16.6.0", "TS 38.331 V16.6.0 — NR; RRC protocol specification (Rel-16)", "3GPP", 2021, "ETSI TS 138 331", "", "standard", ["Resource-Reselection"], "medium", "SL-UE-SelectedConfig"),
    (6, "06", "3GPP_2019_TR37885-v15.3.0", "TR 37.885 V15.3.0 — Study on evaluation methodology of new V2X use cases for LTE and NR", "3GPP", 2019, "3GPP TR", "", "standard", ["Simulation-Tools", "Mobility", "Traffic-Model"], "high", ""),
    (7, "08", "CTTC_2024_5G-LENA", "5G-LENA NR V2X v1.1: mã nguồn và hướng dẫn sử dụng", "CTTC", 2024, "GitLab", "https://gitlab.com/cttc-lena/nr", "code", ["Simulation-Tools"], "high", ""),
    (40, "07", "Morris_2019_Simulation-Studies", "Using simulation studies to evaluate statistical methods", "Morris, White, Crowther", 2019, "Statistics in Medicine", "10.1002/sim.8086", "paper", ["Simulation-Methodology"], "medium", ""),
    (36, "04", "Kaul_2012_Real-Time-Status", "Real-time status: How often should one update?", "Kaul, Yates, Gruteser", 2012, "IEEE INFOCOM 2012", "10.1109/INFCOM.2012.6195689", "paper", ["AoI"], "medium", ""),
    (38, "07", "Su_2001_Mobility-Prediction", "Mobility prediction and routing in ad hoc wireless networks", "Su, Lee, Gerla", 2001, "International Journal of Network Management", "10.1002/nem.386", "paper", ["Mobility"], "medium", ""),
    (35, "06", "ETSI_2019_EN302637-2-CAM-v1.4.1", "ETSI EN 302 637-2 V1.4.1 — Cooperative Awareness Basic Service", "ETSI", 2019, "ETSI EN", "", "standard", ["Traffic-Model"], "medium", "6.1.3, 7"),
    (39, "07", "Montgomery_2017_Design-Analysis-Experiments", "Design and Analysis of Experiments, 9th ed.", "Montgomery", 2017, "Wiley", "", "book", ["Simulation-Methodology"], "low", ""),
    (41, "07", "Law_2015_Simulation-Modeling-Analysis", "Simulation Modeling and Analysis, 5th ed.", "Law", 2015, "McGraw-Hill", "", "book", ["Simulation-Methodology"], "low", ""),
    (37, "04", "AbdelAziz_2018_URLLC-AoI-Tail", "Ultra-Reliable Low-Latency Vehicular Networks: Taming the Age of Information Tail", "Abdel-Aziz, Liu, Samarakoon, Bennis, Saad", 2018, "IEEE GLOBECOM 2018", "10.1109/GLOCOM.2018.8647466", "paper", ["AoI", "PRR-Reliability"], "medium", ""),
    (14, "04", "Bezmenov_2026_AoI-SPS", "An Age of Information Characterization of SPS", "Bezmenov, Frey, Utkovski, Stanczak", 2026, "IEEE Transactions on Vehicular Technology (arXiv:2412.14616)", "10.1109/TVT.2026.3691247", "paper", ["AoI", "SB-SPS", "Analytical-Model", "Resource-Reselection"], "high", ""),
    (34, "08", "TTg_2024_QD36-QuyHoach-HaTangTTTT", "Quyết định 36/QĐ-TTg phê duyệt Quy hoạch hạ tầng TT&TT 2021–2030, tầm nhìn 2050", "Thủ tướng Chính phủ", 2024, "Văn bản QPPL", "", "policy", [], "low", ""),
    (18, "04", "Rolich_2024_AoI-Congestion-Control", "AoI-Aware and Persistence-Driven Congestion Control in 5G NR-V2X Sidelink Communications", "Rolich, Turcanu, Baiocchi", 2024, "MedComNet 2024", "10.1109/MedComNet62012.2024.10578132", "paper", ["AoI", "Congestion-Control", "Resource-Reselection"], "high", ""),
]

# Các trường phân tích bạn sẽ điền (cột của ma trận)
ANALYSIS_FIELDS = [
    ("problem", "Vấn đề nghiên cứu (1 câu)"),
    ("method", "Phương pháp / đề xuất"),
    ("mode", "Mode 1 / Mode 2"),
    ("params", "Tham số được điều chỉnh"),
    ("ue_info", "Thông tin UE sử dụng"),
    ("mobility", "Kịch bản mobility"),
    ("baseline", "Baseline so sánh"),
    ("metrics", "Metrics"),
    ("findings", "Kết quả chính"),
    ("limitations", "Hạn chế"),
    ("ns3", "Tái lập bằng ns-3? (có/không/một phần)"),
]


def j(v):
    return json.dumps(v, ensure_ascii=False)


def link(name):
    return f"[[{name}]]"


def pdf_path(num, grp, stem, typ):
    if typ == "code":
        return ""
    ext = "zip" if num == 30 else "pdf"
    return f"{PDF_BASE}/{GROUPS[grp]}/{num:02d}_{stem}.{ext}"


def write_new(path, text):
    """Chỉ ghi khi file chưa tồn tại hoặc rỗng."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 0:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def paper_note(r):
    num, grp, stem, title, authors, year, venue, doi, typ, topics, prio, sections = r
    pdf = pdf_path(num, grp, stem, typ)
    is_doi = doi.startswith("10.")
    url = f"https://doi.org/{doi}" if is_doi else doi
    fm = [
        "---",
        f"ref: {num}",
        f"title: {j(title)}",
        f"authors: {j(authors)}",
        f"year: {year}",
        f"venue: {j(venue)}",
        f"doi: {j(doi if is_doi else '')}",
        f"url: {j(url)}",
        f"citekey: {j('')}",
        f"zotero: {j('')}",
        f"group: {j(GROUPS[grp])}",
        f"type: {j(typ)}",
        f"status: {j('to-read')}",
        f"priority: {j(prio)}",
        f"topics: {j([link(t) for t in topics])}",
        f"sections: {j(sections)}",
    ]
    fm += [f"{k}: {j('')}" for k, _ in ANALYSIS_FIELDS]
    fm += [f"supports: {j([])}", f"contradicts: {j([])}", f"related: {j([])}", f"chapter: {j([])}", "---", ""]

    pdf_line = f"> 📄 [[{pdf}|Mở file]]" if pdf else f"> 💻 {url}"
    body = f"""# [{num:02d}] {title}

> {authors} ({year}). *{venue}*.{f" [DOI]({url})" if url else ""}
{pdf_line}
{f"> 📌 Mục cần đọc: **{sections}**" if sections else ""}

## 1. Vấn đề nghiên cứu


## 2. Phương pháp đề xuất


## 3. Thiết lập thực nghiệm
- Kịch bản:
- Baseline:
- Metrics:

## 4. Kết quả chính


## 5. Hạn chế / giả định


## 6. Liên quan đến luận văn


## 7. Nhận xét & ý tưởng của tôi

"""
    return "\n".join(fm) + body


def concept_note(name, desc):
    return f"""---
type: concept
---
# {name}

{desc}

## Định nghĩa / ghi chú của tôi


## Tài liệu liên quan (tự cập nhật)
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", status AS "Trạng thái", findings AS "Kết quả chính"
FROM [[]] AND "{NOTES}"
SORT ref ASC
```
"""


def hypothesis_note(h):
    return f"""---
type: hypothesis
---
# {h}

**Phát biểu:** (viết giả thuyết {h} tại đây)

Để một tài liệu xuất hiện ở đây, thêm `"[[{h}]]"` vào thuộc tính `supports` hoặc `contradicts` của ghi chú tài liệu.

## Bằng chứng ủng hộ
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", findings AS "Kết quả chính", limitations AS "Hạn chế"
FROM "{NOTES}"
WHERE contains(supports, [[{h}]])
SORT ref ASC
```

## Bằng chứng phản bác / thách thức
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", findings AS "Kết quả chính"
FROM "{NOTES}"
WHERE contains(contradicts, [[{h}]])
SORT ref ASC
```
"""


MATRIX = f"""# Literature Matrix — NR Sidelink Mode 2

> Bảng này tự cập nhật từ thuộc tính (properties) của các ghi chú trong `{NOTES}`.
> Muốn sửa dữ liệu: mở ghi chú tài liệu và điền vào phần Properties ở đầu ghi chú.

## 1. Tiến độ đọc
```dataview
TABLE WITHOUT ID status AS "Trạng thái", length(rows) AS "Số tài liệu"
FROM "{NOTES}"
GROUP BY status
```

## 2. Ưu tiên cao chưa đọc
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", group AS "Nhóm"
FROM "{NOTES}"
WHERE priority = "high" AND status = "to-read"
SORT ref ASC
```

## 3. Ma trận phân tích chính
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", status AS "TT", problem AS "Vấn đề", method AS "Phương pháp", params AS "Tham số", mobility AS "Mobility", baseline AS "Baseline", metrics AS "Metrics", findings AS "Kết quả", limitations AS "Hạn chế", ns3 AS "ns-3", supports AS "Hỗ trợ"
FROM "{NOTES}"
WHERE type = "paper" OR type = "survey"
SORT ref ASC
```

## 4. Độ phủ chủ đề (tìm research gap)
Chủ đề có ít tài liệu là ứng viên cho khoảng trống nghiên cứu.
```dataviewjs
const pages = dv.pages('"{NOTES}"');
const map = {{}};
for (const p of pages) for (const t of (p.topics ?? [])) {{
  const k = (t && t.path) ? t.path.split("/").pop().replace(".md", "") : String(t).replace(/\\[|\\]/g, "");
  (map[k] ??= []).push(p);
}}
dv.table(["Chủ đề", "Số tài liệu", "Tài liệu"],
  Object.entries(map).sort((a, b) => b[1].length - a[1].length).map(([k, ps]) =>
    [dv.fileLink(k), ps.length, ps.sort((a, b) => a.ref - b.ref).map(p => dv.fileLink(p.file.path, false, String(p.ref).padStart(2, "0"))).join(" · ")]));
```

## 5. Ứng viên baseline cho mô phỏng
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", baseline AS "Baseline của họ", ns3 AS "Tái lập ns-3"
FROM "{NOTES}"
WHERE ns3 = "có" OR contains(file.tags, "baseline")
SORT ref ASC
```

## 6. Đã đọc nhưng chưa phân tích xong
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái"
FROM "{NOTES}"
WHERE (status = "reviewed" OR status = "reading") AND (!findings OR findings = "")
SORT ref ASC
```

## 7. Theo nhóm
```dataview
TABLE WITHOUT ID group AS "Nhóm", length(rows) AS "Số", rows.file.link AS "Tài liệu"
FROM "{NOTES}"
GROUP BY group
SORT group ASC
```
"""

TEMPLATE = """---
ref:
title: ""
authors: ""
year:
venue: ""
doi: ""
url: ""
citekey: ""
zotero: ""
group: ""
type: "paper"
status: "to-read"
priority: "medium"
topics: []
sections: ""
problem: ""
method: ""
mode: ""
params: ""
ue_info: ""
mobility: ""
baseline: ""
metrics: ""
findings: ""
limitations: ""
ns3: ""
supports: []
contradicts: []
related: []
chapter: []
---
# {{title}}

## 1. Vấn đề nghiên cứu

## 2. Phương pháp đề xuất

## 3. Thiết lập thực nghiệm
- Kịch bản:
- Baseline:
- Metrics:

## 4. Kết quả chính

## 5. Hạn chế / giả định

## 6. Liên quan đến luận văn

## 7. Nhận xét & ý tưởng của tôi
"""


# ---------- đọc lại thuộc tính để xuất CSV ----------
def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.startswith(("  - ", "- ")) and key:  # dạng danh sách YAML do Obsidian ghi lại
            item = line.split("- ", 1)[1].strip().strip('"').strip("'")
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(item)
            continue
        if ":" in line and not line.startswith(" "):
            key, val = line.split(":", 1)
            key, val = key.strip(), val.strip()
            if val == "":
                data[key] = ""
                continue
            try:
                data[key] = json.loads(val)
            except Exception:
                data[key] = val.strip('"').strip("'")
    return data


def flat(v):
    if isinstance(v, list):
        return "; ".join(str(x).replace("[[", "").replace("]]", "") for x in v)
    return "" if v is None else str(v)


def export_csv(vault):
    notes_dir = vault / NOTES
    rows = []
    for f in sorted(notes_dir.glob("*.md")):
        d = parse_frontmatter(f.read_text(encoding="utf-8"))
        if "ref" in d:
            d["note"] = f.name
            rows.append(d)
    rows.sort(key=lambda d: int(d.get("ref") or 999))
    cols = ["ref", "title", "authors", "year", "venue", "doi", "citekey", "group", "type", "status", "priority",
            "topics", "sections"] + [k for k, _ in ANALYSIS_FIELDS] + ["supports", "contradicts", "related", "chapter", "note"]
    out = vault / LITREV / "literature-matrix.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as fh:  # utf-8-sig để Excel đọc đúng tiếng Việt
        w = csv.writer(fh)
        w.writerow(cols)
        for d in rows:
            w.writerow([flat(d.get(c, "")) for c in cols])
    return out, len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", default=str(VAULT))
    ap.add_argument("--csv", action="store_true", help="Chỉ xuất lại CSV từ ghi chú")
    args = ap.parse_args()
    vault = Path(args.vault)
    if not vault.is_dir():
        print(f"Không thấy thư mục vault: {vault.resolve()}")
        return

    if not args.csv:
        n_new = sum(write_new(vault / NOTES / f"{r[0]:02d}_{r[2]}.md", paper_note(r)) for r in R)
        c_new = sum(write_new(vault / CONCEPTS / f"{k}.md", concept_note(k, v)) for k, v in CONCEPT_DESC.items())
        h_new = sum(write_new(vault / RQ / f"{h}.md", hypothesis_note(h)) for h in ("H1", "H2"))
        m_new = write_new(vault / LITREV / "Literature-Matrix.md", MATRIX)
        t_new = write_new(vault / "03_Templates" / "Paper-Review.md", TEMPLATE)
        print(f"Ghi chú tài liệu mới : {n_new}/{len(R)}  (đã có thì giữ nguyên)")
        print(f"Ghi chú khái niệm mới: {c_new}/{len(CONCEPT_DESC)}")
        print(f"Giả thuyết mới       : {h_new}/2")
        print(f"Literature-Matrix.md : {'tạo mới' if m_new else 'đã có, giữ nguyên'}")
        print(f"Template Paper-Review: {'tạo mới' if t_new else 'đã có, giữ nguyên'}")

    out, n = export_csv(vault)
    print(f"Đã xuất CSV ({n} dòng): {out}")


if __name__ == "__main__":
    main()
