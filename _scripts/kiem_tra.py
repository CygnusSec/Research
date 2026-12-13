#!/usr/bin/env python3
"""
Kiểm tra đã tải đủ 41 tài liệu chưa; chỉ hiện các mục còn thiếu / có vấn đề.

Cách chạy (ở thư mục gốc vault Research/; đường dẫn tự tính theo vị trí script):
    python kiem_tra_tai_lieu.py
    python kiem_tra_tai_lieu.py --out "đường/dẫn/khác/NR-V2X_41Papers"
"""
import argparse
from pathlib import Path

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

# (số, nhóm, tên file không đuôi, tên gốc, link)
REFS = [
    (1, "02", "Ali_2021_NR-V2X-Mode2-Overview", "3GPP NR V2X Mode 2: Overview, Models and System-Level Evaluation", "https://doi.org/10.1109/ACCESS.2021.3090855"),
    (2, "01", "Garcia_2021_Tutorial-5G-NR-V2X", "A Tutorial on 5G NR V2X Communications", "https://doi.org/10.1109/COMST.2021.3057017"),
    (3, "02", "Todisco_2021_Mode2-OpenSource-Simulator", "Performance Analysis of Sidelink 5G-V2X Mode 2 Through an Open-Source Simulator", "https://doi.org/10.1109/ACCESS.2021.3121151"),
    (4, "02", "Gonzalez_2023_Mode2-Optimal-Management", "Performance Evaluation and Optimal Management of Mode 2 V2X Communications in 5G Networks", "https://doi.org/10.1109/ACCESS.2023.3333680"),
    (5, "02", "Lusvarghi_2024_Link-Level-Sidelink", "Link Level Analysis of NR V2X Sidelink Communications", "https://doi.org/10.1109/JIOT.2024.3402551"),
    (6, "03", "Lusvarghi_2023_SPS-vs-Dynamic", "A comparative analysis of the semi-persistent and dynamic scheduling schemes in NR-V2X mode 2", "https://doi.org/10.1016/j.vehcom.2023.100628"),
    (7, "03", "MolinaGalan_2024_ReEvaluation", "On the Impact of Re-Evaluation in 5G NR V2X Mode 2", "https://iris.unimore.it/handle/11380/1338267"),
    (8, "03", "MolinaGalan_2026_Selective-ReEvaluation", "A Selective Re-Evaluation Mechanism for 5G NR V2X Mode 2 Communications", "https://doi.org/10.1109/TVT.2025.3597549"),
    (9, "03", "Rolich_2025_Rethinking-Persistent-Scheduling", "Rethinking Persistent Scheduling in 5G New Radio Vehicle-to-Everything Sidelink Communications", "https://doi.org/10.1109/ACCESS.2025.3611486"),
    (10, "04", "Rolich_2024_AoI-Persistence-Propagation", "Understanding the impact of persistence and propagation on the Age of Information of broadcast traffic in 5G NR-V2X sidelink communications", "https://doi.org/10.1016/j.comnet.2024.110503"),
    (11, "04", "Dayal_2023_Adaptive-RRI", "Adaptive RRI Selection Algorithms for Improved Cooperative Awareness in Decentralized NR-V2X", "https://doi.org/10.1109/ACCESS.2023.3336686"),
    (12, "04", "Xu_2026_Velocity-Adaptive-AoI", "Enhanced Velocity-Adaptive Scheme: Joint Fair Access and Age of Information Optimization in Vehicular Networks", "https://doi.org/10.1109/TMC.2025.3617145"),
    (13, "05", "Yin_2024_Reuse-Distance", "Reuse Distance-Aided Resource Selection Mechanisms for NR-V2X Sidelink Communication", "https://doi.org/10.3390/s24010253"),
    (14, "02", "Elsharief_2025_Mode2-Analytical", "Advancing NR-V2X: Evaluating Mode 2 Performance Through Analytical Modeling and Simulations", "https://doi.org/10.1109/ACCESS.2025.3596946"),
    (15, "05", "Tabassum_2025_Collision-Probabilities", "Collision Probabilities Between User Equipment Using 5G NR Sidelink Time-Domain-Based Resource Allocation in C-V2X", "https://doi.org/10.3390/electronics14040751"),
    (16, "02", "Rehman_2023_Multiple-Access-Interference", "On the Impact of Multiple Access Interference in LTE-V2X and NR-V2X Sidelink Communications", "https://doi.org/10.3390/s23104901"),
    (17, "05", "Todisco_2024_Full-Duplex-Collision", "Full duplex based collision detection to enhance the V2X sidelink autonomous mode", "https://doi.org/10.1016/j.comnet.2024.110763"),
    (18, "05", "Bazzi_2026_Repetitions-SIC", "Exploiting Repetitions and Interference Cancellation for the 6G-V2X Sidelink Autonomous Mode", "https://arxiv.org/abs/2603.03039"),
    (19, "05", "Elsharief_2026_CRSE", "Cooperative Resource Status Exchange for Reliable Vehicular Sidelink Broadcasts", "https://dspace.bracu.ac.bd/items/2ca13d3b-f55e-4dec-bdb4-cadfe299228b"),
    (20, "02", "Guerra_2025_Coexisting-Traffic", "Performance Evaluation of 5G New Radio V2X Sidelink for Coexisting Traffic", "https://doi.org/10.1109/ACCESS.2025.3590868"),
    (21, "05", "Srivastava_2023_HighFreq-Power-Control", "Enhanced Distributed Resource Selection and Power Control for High Frequency NR V2X Sidelink", "https://doi.org/10.1109/ACCESS.2023.3295822"),
    (22, "05", "Fu_2024_Multi-Hop-Relay", "Generalized Multi-Hop NR Sidelink Relay for Future V2X Communication", "https://doi.org/10.1109/TNET.2023.3327754"),
    (23, "01", "Wael_2025_Survey-Resource-Allocation", "Leveraging 3GPP Features and Optimization Techniques for 5G NR-V2X Resource Allocation: A Survey", "https://doi.org/10.1109/OJITS.2025.3584024"),
    (24, "01", "Annu_2024_Survey-6G-Sidelink", "Towards 6G V2X Sidelink: Survey of Resource Allocation—Mathematical Formulations, Challenges, and Proposed Solutions", "https://doi.org/10.1109/OJVT.2024.3368240"),
    (25, "01", "Bazzi_2021_Sidelink-Design-Review", "On the Design of Sidelink for Cellular V2X: A Literature Review and Outlook for Future", "https://doi.org/10.1109/ACCESS.2021.3094161"),
    (26, "08", "LeManhTuan_2025_Smart-RSU", "A smart roadside unit with integrated vision and 24 GHz IOT radar for real-time behavior prediction and V2X communication", "https://doi.org/10.54939/1859-1043.j.mst.IITE.2025.35-44"),
    (27, "06", "3GPP_2021_TS38214-v16.6.0", "3GPP TS 38.214 V16.6.0 (ETSI TS 138 214)", "https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/16.06.00_60/"),
    (28, "06", "3GPP_2021_TS38321-v16.6.0", "3GPP TS 38.321 V16.6.0 (ETSI TS 138 321)", "https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/16.06.00_60/"),
    (29, "06", "3GPP_2021_TS38331-v16.6.0", "3GPP TS 38.331 V16.6.0 (ETSI TS 138 331)", "https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/16.06.00_60/"),
    (30, "06", "3GPP_2019_TR37885-v15.3.0", "3GPP TR 37.885 V15.3.0", "https://www.3gpp.org/ftp/Specs/archive/37_series/37.885/"),
    (31, None, None, "5G-LENA NR V2X (mã nguồn)", "git clone https://gitlab.com/cttc-lena/nr.git"),
    (32, "07", "Morris_2019_Simulation-Studies", "Using simulation studies to evaluate statistical methods", "https://doi.org/10.1002/sim.8086"),
    (33, "04", "Kaul_2012_Real-Time-Status", "Real-time status: How often should one update?", "https://doi.org/10.1109/INFCOM.2012.6195689"),
    (34, "07", "Su_2001_Mobility-Prediction", "Mobility prediction and routing in ad hoc wireless networks", "https://doi.org/10.1002/nem.386"),
    (35, "06", "ETSI_2019_EN302637-2-CAM-v1.4.1", "ETSI EN 302 637-2 V1.4.1", "https://www.etsi.org/deliver/etsi_en/302600_302699/30263702/01.04.01_60/"),
    (36, "07", "Montgomery_2017_Design-Analysis-Experiments", "Design and Analysis of Experiments, 9th ed. (sách)", "Thư viện / mua bản điện tử"),
    (37, "07", "Law_2015_Simulation-Modeling-Analysis", "Simulation Modeling and Analysis, 5th ed. (sách)", "Thư viện / mua bản điện tử"),
    (38, "04", "AbdelAziz_2018_URLLC-AoI-Tail", "Ultra-Reliable Low-Latency Vehicular Networks: Taming the Age of Information Tail", "https://doi.org/10.1109/GLOCOM.2018.8647466"),
    (39, "04", "Bezmenov_2026_AoI-SPS", "An Age of Information Characterization of SPS", "https://arxiv.org/abs/2412.14616"),
    (40, "08", "TTg_2024_QD36-QuyHoach-HaTangTTTT", "Quyết định 36/QĐ-TTg ngày 11/01/2024", "https://vanban.chinhphu.vn"),
    (41, "04", "Rolich_2024_AoI-Congestion-Control", "AoI-Aware and Persistence-Driven Congestion Control in 5G NR-V2X Sidelink Communications", "https://doi.org/10.1109/MedComNet62012.2024.10578132"),
]

VALID_EXT = {".pdf", ".zip", ".doc", ".docx", ".epub"}
MIN_SIZE = 20 * 1024  # file nhỏ hơn 20 KB thường là trang lỗi / HTML


def check_file(p):
    """Trả về None nếu file ổn, ngược lại trả về mô tả lỗi."""
    if p.suffix.lower() not in VALID_EXT:
        return f"đuôi file lạ ({p.suffix})"
    size = p.stat().st_size
    if size < MIN_SIZE:
        return f"file quá nhỏ ({size} byte) - có thể tải lỗi"
    if p.suffix.lower() == ".pdf":
        with p.open("rb") as f:
            head = f.read(1024)
        if b"%PDF" not in head:
            return "không phải PDF thật (có thể là trang HTML đã lưu nhầm)"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "00_Inbox/NR-V2X_41Papers"))
    ap.add_argument("--lena", default=str(Path(__file__).resolve().parent.parent / "01_Projects/NR-Sidelink-Mode2-Thesis/03_Experiments/nr"),
                    help="Nơi đã git clone 5G-LENA")
    args = ap.parse_args()
    base = Path(args.out)
    if not base.is_dir():
        print(f"Không thấy thư mục: {base.resolve()}")
        print("Kiểm tra cấu trúc thư mục Research/, hoặc dùng --out để chỉ đường dẫn.")
        return

    all_files = [p for p in base.rglob("*") if p.is_file() and p.name != "BAO_CAO_TAI.txt"]
    used = set()
    ok, missing, wrong_place, broken = 0, [], [], []

    for num, grp, stem, title, link in REFS:
        if grp is None:  # [31] mã nguồn
            if Path(args.lena).is_dir():
                ok += 1
            else:
                missing.append((num, "03_Experiments/nr (git clone)", title, link))
            continue

        full_stem = f"{num:02d}_{stem}"
        expected_dir = base / GROUPS[grp]
        matches = [p for p in all_files if p.stem == full_stem]
        # cũng nhận file chỉ bắt đầu bằng số thứ tự, vd "07_..." đặt tên hơi khác
        if not matches:
            matches = [p for p in all_files if p.name.startswith(f"{num:02d}_")]

        if not matches:
            missing.append((num, f"{GROUPS[grp]}/{full_stem}.pdf", title, link))
            continue

        p = matches[0]
        used.update(matches)
        err = check_file(p)
        if err:
            broken.append((num, p.relative_to(base), err, link))
        elif p.parent != expected_dir:
            wrong_place.append((num, p.relative_to(base), GROUPS[grp]))
        else:
            ok += 1
            if p.stem != full_stem:
                wrong_place.append((num, p.relative_to(base), f"{GROUPS[grp]}  (nên đổi tên thành {full_stem}{p.suffix})"))
                ok -= 1

    extras = [p for p in all_files if p not in used]

    total = len(REFS)
    print(f"\n=== ĐÃ ĐỦ: {ok}/{total} ===\n")

    if missing:
        print(f"--- CÒN THIẾU ({len(missing)}) ---")
        for num, dest, title, link in missing:
            print(f"[{num:02d}] {title}")
            print(f"     Lưu thành: {dest}")
            print(f"     Link     : {link}\n")
    if broken:
        print(f"--- FILE LỖI, CẦN TẢI LẠI ({len(broken)}) ---")
        for num, path, err, link in broken:
            print(f"[{num:02d}] {path}  ->  {err}")
            print(f"     Link: {link}\n")
    if wrong_place:
        print(f"--- SAI THƯ MỤC / SAI TÊN ({len(wrong_place)}) ---")
        for num, path, should in wrong_place:
            print(f"[{num:02d}] {path}  ->  chuyển vào: {should}")
        print()
    if extras:
        print(f"--- FILE KHÔNG NHẬN RA ({len(extras)}) - kiểm tra tên có đúng số thứ tự không ---")
        for p in extras:
            print(f"     {p.relative_to(base)}")
        print()

    if not (missing or broken or wrong_place or extras):
        print("Hoàn tất! Đã đủ tất cả tài liệu, đúng tên và đúng thư mục. 🎉")


if __name__ == "__main__":
    main()
