#!/usr/bin/env python3
"""
Tải 41 tài liệu tham khảo NR-V2X Mode 2 và xếp vào thư mục theo nhóm chủ đề.

Cách chạy (ở thư mục gốc vault Research/; đường dẫn tự tính theo vị trí script):
    python download_papers.py --email ten_ban@example.com

--email dùng cho Unpaywall (dịch vụ miễn phí tìm bản PDF truy cập mở hợp pháp).
Không có --email thì script chỉ tải các link trực tiếp đã biết.

Kết quả:
    Research/00_Inbox/NR-V2X_41Papers/<nhóm>/<số>_<TácGiả>_<Năm>_<TừKhóa>.pdf
    Research/00_Inbox/NR-V2X_41Papers/DOWNLOAD_REPORT.txt  (danh sách đã tải / cần tải tay)
"""
import argparse
import json
import time
import urllib.parse
import urllib.request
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

ETSI = "https://www.etsi.org/deliver"

# (số, nhóm, tên file, DOI, [link trực tiếp], ghi chú khi cần tải tay)
REFS = [
    (1, "02", "Ali_2021_NR-V2X-Mode2-Overview", "10.1109/ACCESS.2021.3090855", [], ""),
    (2, "01", "Garcia_2021_Tutorial-5G-NR-V2X", "10.1109/COMST.2021.3057017", [], ""),
    (8, "02", "Todisco_2021_Mode2-OpenSource-Simulator", "10.1109/ACCESS.2021.3121151", [], ""),
    (9, "02", "Gonzalez_2023_Mode2-Optimal-Management", "10.1109/ACCESS.2023.3333680", [], ""),
    (10, "02", "Lusvarghi_2024_Link-Level-Sidelink", "10.1109/JIOT.2024.3402551", [], ""),
    (11, "03", "Lusvarghi_2023_SPS-vs-Dynamic", "10.1016/j.vehcom.2023.100628", [], ""),
    (15, "03", "MolinaGalan_2024_ReEvaluation", "10.1109/TVT.2023.3318235", [], ""),
    (16, "03", "MolinaGalan_2026_Selective-ReEvaluation", "10.1109/TVT.2025.3597549",
     ["https://uwicore.umh.es/files/paper/2025_internacional/SelectiveReevaluation_5GNRV2X_Mode2_final.pdf"], ""),
    (12, "03", "Rolich_2025_Rethinking-Persistent-Scheduling", "10.1109/ACCESS.2025.3611486", [], ""),
    (13, "04", "Rolich_2024_AoI-Persistence-Propagation", "10.1016/j.comnet.2024.110503", [], ""),
    (17, "04", "Dayal_2023_Adaptive-RRI", "10.1109/ACCESS.2023.3336686", [], ""),
    (20, "04", "Xu_2026_Velocity-Adaptive-AoI", "10.1109/TMC.2025.3617145",
     ["https://bura.brunel.ac.uk/bitstream/2438/32668/1/FullText.pdf",
      "https://arxiv.org/pdf/2507.18328"], ""),
    (19, "05", "Yin_2024_Reuse-Distance", "10.3390/s24010253", [], ""),
    (21, "02", "Elsharief_2025_Mode2-Analytical", "10.1109/ACCESS.2025.3596946", [], ""),
    (22, "05", "Tabassum_2025_Collision-Probabilities", "10.3390/electronics14040751", [], ""),
    (23, "02", "Rehman_2023_Multiple-Access-Interference", "10.3390/s23104901", [], ""),
    (24, "05", "Todisco_2024_Full-Duplex-Collision", "10.1016/j.comnet.2024.110763", [], ""),
    (25, "05", "Bazzi_2026_Repetitions-SIC", "10.1109/TVT.2025.3592028",
     ["https://arxiv.org/pdf/2603.03039"], ""),
    (26, "05", "Elsharief_2026_CRSE", "10.1109/OJITS.2026.3671296",
     ["https://dspace.bracu.ac.bd/bitstreams/6542595e-7476-4ccb-bf03-e207774ba6f0/download"], ""),
    (27, "02", "Guerra_2025_Coexisting-Traffic", "10.1109/ACCESS.2025.3590868", [], ""),
    (28, "05", "Srivastava_2023_HighFreq-Power-Control", "10.1109/ACCESS.2023.3295822", [], ""),
    (29, "05", "Fu_2024_Multi-Hop-Relay", "10.1109/TNET.2023.3327754", [], ""),
    (30, "01", "Wael_2025_Survey-Resource-Allocation", "10.1109/OJITS.2025.3584024", [], ""),
    (31, "01", "Annu_2024_Survey-6G-Sidelink", "10.1109/OJVT.2024.3368240", [], ""),
    (32, "01", "Bazzi_2021_Sidelink-Design-Review", "10.1109/ACCESS.2021.3094161", [], ""),
    (33, "08", "LeManhTuan_2025_Smart-RSU", "10.54939/1859-1043.j.mst.IITE.2025.35-44", [], ""),
    (4, "06", "3GPP_2021_TS38214-v16.6.0", "",
     [f"{ETSI}/etsi_ts/138200_138299/138214/16.06.00_60/ts_138214v160600p.pdf"],
     f"{ETSI}/etsi_ts/138200_138299/138214/"),
    (3, "06", "3GPP_2021_TS38321-v16.6.0", "",
     [f"{ETSI}/etsi_ts/138300_138399/138321/16.06.00_60/ts_138321v160600p.pdf"],
     f"{ETSI}/etsi_ts/138300_138399/138321/"),
    (5, "06", "3GPP_2021_TS38331-v16.6.0", "",
     [f"{ETSI}/etsi_ts/138300_138399/138331/16.06.00_60/ts_138331v160600p.pdf"],
     f"{ETSI}/etsi_ts/138300_138399/138331/"),
    (6, "06", "3GPP_2019_TR37885-v15.3.0", "",
     ["https://www.3gpp.org/ftp/Specs/archive/37_series/37.885/37885-f30.zip"],
     "https://www.3gpp.org/ftp/Specs/archive/37_series/37.885/"),
    (7, "08", "CTTC_2024_5G-LENA", "", [],
     "Mã nguồn, không phải PDF: git clone https://gitlab.com/cttc-lena/nr.git"),
    (40, "07", "Morris_2019_Simulation-Studies", "10.1002/sim.8086", [], ""),
    (36, "04", "Kaul_2012_Real-Time-Status", "10.1109/INFCOM.2012.6195689", [], ""),
    (38, "07", "Su_2001_Mobility-Prediction", "10.1002/nem.386", [],
     "Kiểm tra lại DOI (bản trích gốc không có DOI)"),
    (35, "06", "ETSI_2019_EN302637-2-CAM-v1.4.1", "",
     [f"{ETSI}/etsi_en/302600_302699/30263702/01.04.01_60/en_30263702v010401p.pdf"],
     f"{ETSI}/etsi_en/302600_302699/30263702/"),
    (39, "07", "Montgomery_2017_Design-Analysis-Experiments", "", [],
     "Sách thương mại - mượn thư viện / mua bản điện tử"),
    (41, "07", "Law_2015_Simulation-Modeling-Analysis", "", [],
     "Sách thương mại - mượn thư viện / mua bản điện tử"),
    (37, "04", "AbdelAziz_2018_URLLC-AoI-Tail", "10.1109/GLOCOM.2018.8647466", [], ""),
    (14, "04", "Bezmenov_2026_AoI-SPS", "10.1109/TVT.2026.3691247",
     ["https://arxiv.org/pdf/2412.14616"], "DOI TVT chưa xác nhận - đang dùng bản arXiv"),
    (34, "08", "TTg_2024_QD36-QuyHoach-HaTangTTTT", "", [],
     "Tra 'Quyết định 36/QĐ-TTg 2024' trên https://vanban.chinhphu.vn"),
    (18, "04", "Rolich_2024_AoI-Congestion-Control", "10.1109/MedComNet62012.2024.10578132", [], ""),
]

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def detect_ext(data):
    if data[:4] == b"%PDF":
        return "pdf"
    if data[:2] == b"PK":
        return "zip"
    return None  # thường là trang HTML (bị chặn / cần đăng nhập)


def unpaywall_urls(doi, email):
    try:
        api = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={urllib.parse.quote(email)}"
        info = json.loads(fetch(api, timeout=30))
    except Exception:
        return []
    urls = []
    locs = [info.get("best_oa_location")] + (info.get("oa_locations") or [])
    for loc in locs:
        if loc and loc.get("url_for_pdf") and loc["url_for_pdf"] not in urls:
            urls.append(loc["url_for_pdf"])
    return urls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--email", default="", help="Email cho Unpaywall API")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "00_Inbox/NR-V2X_41Papers"))
    args = ap.parse_args()

    base = Path(args.out)
    for g in GROUPS.values():
        (base / g).mkdir(parents=True, exist_ok=True)
    if not args.email:
        print("! Không có --email: bỏ qua Unpaywall, chỉ tải link trực tiếp.\n")

    ok, manual = [], []
    for num, grp, name, doi, direct, note in REFS:
        folder = base / GROUPS[grp]
        stem = f"{num:02d}_{name}"
        existing = list(folder.glob(stem + ".*"))
        if existing:
            print(f"[{num:02d}] đã có  -> {existing[0].name}")
            ok.append((num, existing[0]))
            continue

        candidates = list(direct)
        if doi and args.email:
            candidates += [u for u in unpaywall_urls(doi, args.email) if u not in candidates]

        saved = None
        for url in candidates:
            try:
                data = fetch(url)
                ext = detect_ext(data)
                if ext:
                    saved = folder / f"{stem}.{ext}"
                    saved.write_bytes(data)
                    break
            except Exception:
                pass
            time.sleep(1)

        if saved:
            print(f"[{num:02d}] OK     -> {GROUPS[grp]}/{saved.name}")
            ok.append((num, saved))
        else:
            link = f"https://doi.org/{doi}" if doi else ""
            print(f"[{num:02d}] TẢI TAY -> {link or note}")
            manual.append((num, GROUPS[grp], f"{stem}.pdf", link, note))
        time.sleep(1)

    report = base / "DOWNLOAD_REPORT.txt"
    with report.open("w", encoding="utf-8") as f:
        f.write(f"ĐÃ TẢI: {len(ok)}/{len(REFS)}\n\n")
        for num, p in ok:
            f.write(f"  [{num:02d}] {p.relative_to(base)}\n")
        f.write(f"\nCẦN TẢI TAY: {len(manual)}\n")
        f.write("(Tải về, đổi tên theo cột 'Tên file' và đặt vào đúng thư mục)\n\n")
        for num, g, fname, link, note in manual:
            f.write(f"  [{num:02d}] {g}/{fname}\n")
            if link:
                f.write(f"       Link: {link}\n")
            if note:
                f.write(f"       Ghi chú: {note}\n")
    print(f"\nXong: {len(ok)} đã tải, {len(manual)} cần tải tay. Xem {report}")


if __name__ == "__main__":
    main()
