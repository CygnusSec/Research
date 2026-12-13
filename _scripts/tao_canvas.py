#!/usr/bin/env python3
"""
Tạo Obsidian Canvas thể hiện toàn bộ liên kết: 41 tài liệu -> luận điểm -> khoảng trống
-> câu hỏi / giả thuyết -> nội dung -> đề tài. Mũi tên có nhãn và màu theo loại quan hệ.

Yêu cầu: đã chạy tao_ma_tran.py và tao_tri_thuc.py; đặt file này cùng thư mục với tao_tri_thuc.py.
Cách chạy (ở thư mục gốc vault Research/):
    python3 tao_canvas.py
Kết quả: Research/01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design/Ban-do-lien-ket.canvas
(Chạy lại sẽ GHI ĐÈ canvas này — nếu bạn đã tự sắp xếp lại, hãy đổi tên bản của bạn trước.)
"""
import json
from pathlib import Path

import tao_tri_thuc as T

OUT = (Path(__file__).resolve().parent.parent / "01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design/Ban-do-lien-ket.canvas")
PN = "02_Knowledge-Base/Paper-Notes"
PATH_CLAIM = "02_Knowledge-Base/Research-Synthesis"
PATH_CONCEPT = "02_Knowledge-Base/Concepts"
PATH_METHOD = "02_Knowledge-Base/Methodologies"
PATH_RQ = "02_Knowledge-Base/Research-Questions"
PATH_DESIGN = "01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design"

GROUP_OF = {1: "02", 2: "01", 8: "02", 9: "02", 10: "02", 11: "03", 15: "03", 16: "03", 12: "03", 13: "04",
            17: "04", 20: "04", 19: "05", 21: "02", 22: "05", 23: "02", 24: "05", 25: "05", 26: "05",
            27: "02", 28: "05", 29: "05", 30: "01", 31: "01", 32: "01", 33: "08", 4: "06", 3: "06",
            5: "06", 6: "06", 7: "08", 40: "07", 36: "04", 38: "07", 35: "06", 39: "07", 41: "07",
            37: "04", 14: "04", 34: "08", 18: "04"}
GROUP_LABEL = {"01": "01 Tổng quan", "02": "02 Mô phỏng & đánh giá", "03": "03 Lập lịch SPS & re-evaluation",
               "04": "04 AoI", "05": "05 Cải tiến cấp phát", "06": "06 Tiêu chuẩn 3GPP/ETSI",
               "07": "07 Phương pháp luận", "08": "08 Khác"}

# loại quan hệ -> (nhãn, màu canvas: 1 đỏ, 2 cam, 3 vàng, 4 xanh lá, 5 xanh lơ, 6 tím)
REL = {
    "basis": ("là cơ sở", "5"),
    "leads": ("dẫn tới", "2"),
    "hyp": ("giả thuyết", "1"),
    "answer": ("trả lời trong", "6"),
    "test": ("kiểm định trong", "6"),
    "use": ("sử dụng", "4"),
    "topic": ("thuộc đề tài", "3"),
}

W, H, GAP = 440, 64, 26
COL = {"paper": 0, "claim": 1000, "concept": 2000, "rq": 3000, "nd": 3900, "topic": 4800}

nodes, edges, ids = [], [], {}
eid = 0


def add_file(key, path, x, y, color=None, w=W, h=H):
    if not (Path(__file__).resolve().parent.parent / path).exists():
        print(f"  ! bỏ qua (không thấy file): {path}")
        return
    n = {"id": key, "type": "file", "file": path, "x": x, "y": y, "width": w, "height": h}
    if color:
        n["color"] = color
    nodes.append(n)
    ids[key] = n


def add_group(label, x, y, w, h, color=None):
    g = {"id": f"g-{label}", "type": "group", "label": label, "x": x, "y": y, "width": w, "height": h}
    if color:
        g["color"] = color
    nodes.append(g)


def edge(a, b, rel):
    global eid
    if a not in ids or b not in ids or a == b:
        return
    label, color = REL[rel]
    eid += 1
    edges.append({"id": f"e{eid}", "fromNode": a, "fromSide": "right", "toNode": b, "toSide": "left",
                  "label": label, "color": color})


def stack(items, x, y0, label=None, color=None):
    """Xếp các mục theo cột trong một group; trả về y kết thúc."""
    pad, head = 30, 50 if label else 0
    y = y0 + head + pad
    for key, path, c in items:
        add_file(key, path, x + pad, y, c)
        y += H + GAP
    end = y - GAP + pad
    if label:
        add_group(label, x, y0, W + 2 * pad, end - y0, color)
    return end + 60


def paper_key(n):
    return f"p{n}"


def main():
    if not Path(__file__).resolve().parent.parent.is_dir():
        print("Không thấy Research/ - kiểm tra cấu trúc thư mục Research/")
        return

    # --- Cột 1: tài liệu theo nhóm ---
    y = 0
    for g in GROUP_LABEL:
        items = [(paper_key(n), f"{PN}/{n:02d}_{T.STEM[n]}.md", None)
                 for n in sorted(T.STEM) if GROUP_OF[n] == g]
        y = stack(items, COL["paper"], y, f"📄 {GROUP_LABEL[g]}", "5")
    total_h = y

    # --- Cột 2: luận điểm theo vai trò (trừ LD09 đặt riêng) ---
    roles = ["động lực", "định vị đóng góp", "khoảng trống", "lý thuyết", "ràng buộc",
             "phương pháp", "thực tiễn", "bối cảnh"]
    claims = [c for c in T.CLAIMS if c[0] != "LD09"]
    n_claim = len(claims) + len(roles)
    y = max(0, (total_h - n_claim * (H + GAP) - len(roles) * 140) / 2)
    for r in roles:
        items = [(c[0], f"{PATH_CLAIM}/{T.CLAIM_NAME[c[0]]}.md", None) for c in claims if c[4] == r]
        if items:
            y = stack(items, COL["claim"], y, f"💡 {r}", "3")

    # --- Cột 3: khái niệm & phương pháp ---
    y = max(0, total_h / 2 - 900)
    y = stack([(k, f"{PATH_CONCEPT}/{k}.md", None) for k in T.CONCEPTS], COL["concept"], y,
              "🔑 Khái niệm của đề tài", "4")
    stack([(k, f"{PATH_METHOD}/{k}.md", None) for k in T.METHODS], COL["concept"], y,
          "🧪 Phương pháp", "4")

    # --- Cột 4: khoảng trống, câu hỏi, giả thuyết ---
    mid = total_h / 2
    add_file("LD09", f"{PATH_CLAIM}/{T.CLAIM_NAME['LD09']}.md", COL["rq"], mid - 600, "1", W, 90)
    stack([("Q1", f"{PATH_RQ}/Q1.md", "1"), ("Q2", f"{PATH_RQ}/Q2.md", "1"),
           ("H1", f"{PATH_RQ}/H1.md", "6"), ("H2", f"{PATH_RQ}/H2.md", "6")],
          COL["rq"] - 30, mid - 420, "❓ Câu hỏi & giả thuyết", "1")

    # --- Cột 5: nội dung ---
    stack([(k, f"{PATH_DESIGN}/{k}.md", "6") for k in T.CONTENTS], COL["nd"] - 30, mid - 300,
          "🗂 Nội dung nghiên cứu", "6")

    # --- Cột 6: đề tài ---
    nodes.append({"id": "topic", "type": "text", "x": COL["topic"], "y": mid - 200, "width": 520, "height": 300,
                  "color": "2", "text": "# ĐỀ TÀI\n**Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động "
                  "giữa các UE trong mạng 5G NR Sidelink Mode 2**\n\nBiến điều khiển: [[Xac-suat-giu-p]]\n"
                  "Đầu vào: [[Thoi-gian-tiep-xuc-du-bao]]\nChỉ tiêu: [[Ty-le-thong-tin-du-moi]]\n\n[[Ban-do-de-tai]]"})
    ids["topic"] = nodes[-1]

    # --- Cạnh ---
    for c in T.CLAIMS:
        code, _, _, src, _, _, feeds, _ = c
        for n in src:
            edge(paper_key(n), code, "basis")
        for f in feeds:
            edge(code, f, "leads")
    for k, (_, _, src, _) in T.CONCEPTS.items():
        for n in src:
            edge(paper_key(n), k, "basis")
    for k, (_, _, src) in T.METHODS.items():
        for n in src:
            edge(paper_key(n), k, "basis")
    for q, (_, _, _, contents, hyps) in T.RQS.items():
        for h in hyps:
            edge(q, h, "hyp")
        for nd in contents:
            edge(q, nd, "answer")
        edge(q, "topic", "topic")
    for h in T.HYP:
        edge(h, "ND4", "test")
    for nd, v in T.CONTENTS.items():
        for k in v[5]:
            edge(k, nd, "use")
        edge(nd, "topic", "topic")
    edge("Ty-le-thong-tin-du-moi", "H1", "use")
    edge("Ty-le-thong-tin-du-moi", "H2", "use")
    edge("Bien-khong-thua-kem", "H2", "use")

    # --- Chú giải ---
    legend = "## Chú giải\n" + "\n".join(
        f"- {['', '🔴', '🟠', '🟡', '🟢', '🔵', '🟣'][int(c)]} **{lbl}**" for lbl, c in REL.values())
    nodes.append({"id": "legend", "type": "text", "x": COL["topic"], "y": mid + 160, "width": 520,
                  "height": 320, "text": legend})

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=1), encoding="utf-8")
    n_file = sum(1 for n in nodes if n["type"] == "file")
    print(f"Đã tạo canvas: {OUT}")
    print(f"  {n_file} thẻ ghi chú, {len(edges)} liên kết có nhãn")


if __name__ == "__main__":
    main()
