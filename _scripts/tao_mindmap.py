#!/usr/bin/env python3
"""
Tạo MINDMAP liên kết tài liệu với đề tài (dạng cây, đề tài ở giữa, nhánh tỏa hai bên).

Tạo 2 file trong Research/01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design/:
  - Mindmap-de-tai.canvas : mở trực tiếp trong Obsidian (Canvas), mỗi ô bấm vào mở ghi chú
  - Mindmap-de-tai.md     : cùng cây cho plugin Mindmap NextGen (gập/mở nhánh, bấm để mở ghi chú).
                            Mở file -> Cmd+P -> gõ "Mindmap" -> mở preview.

Yêu cầu: đặt cùng thư mục với tao_tri_thuc.py. Chạy ở DylanTran_Work:
    python3 tao_mindmap.py
Chạy lại sẽ ghi đè 2 file trên.
"""
import json
from pathlib import Path

import tao_tri_thuc as T

OUTDIR = Path("Research/01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design")


# ---------- nhãn & liên kết ----------
def paper(n):
    a, y, *rest = T.STEM[n].split("_")
    kw = rest[0] if rest else ""
    return ("paper", f"[[{n:02d}_{T.STEM[n]}|[{n}] {a} {y} · {kw}]]", [])


def claim(code, children):
    name = T.CLAIM_NAME[code]
    return ("claim", f"[[{name}|{code} · {name.split(' - ', 1)[1]}]]", children)


def concept(key, children):
    return ("concept", f"[[{key}|{T.CONCEPTS[key][0] if key in T.CONCEPTS else T.METHODS[key][0]}]]", children)


def note(target, label, children=()):
    return ("note", f"[[{target}|{label}]]", list(children))


def branch(label, children):
    return ("branch", label, children)


def P(*ns):
    return [paper(n) for n in ns]


# ---------- cây mindmap (mỗi tài liệu xuất hiện ở nơi nó phục vụ) ----------
RIGHT = [
    ("1", branch("❓ Câu hỏi & giả thuyết", [
        note("Q1", "Q1 · Di động thay đổi → độ mới thông tin dưới p cố định?", [note("ND3", "Trả lời ở ND3")]),
        note("Q2", "Q2 · p thích nghi theo thời gian tiếp xúc tốt hơn p cố định?", [
            note("H1", "H1 · Tăng tỷ lệ thông tin đủ mới khi di động thay đổi"),
            note("H2", "H2 · Không thua kém quá biên khi không di động tương đối"),
            note("ND4", "Kiểm định ở ND4"),
        ]),
    ])),
    ("2", ("branchlink", f"[[{T.CLAIM_NAME['LD09']}|🎯 Khoảng trống (LD09)]]", [
        branch("Động lực", [
            claim("LD01", P(1)),
            claim("LD05", P(9, 10, 39)),
            claim("LD06", P(39)),
        ]),
        branch("Định vị so với công trình gần nhất", [
            claim("LD02", P(1)),
            claim("LD07", P(41)),
            claim("LD08", P(7, 8, 11, 12, 13)),
        ]),
    ])),
    ("5", branch("📐 Cơ sở lý thuyết", [
        claim("LD19", P(2, 27, 28, 29)),
        claim("LD10", P(28, 1)),
        branch("Khái niệm then chốt", [
            concept("Xac-suat-giu-p", P(1, 28, 29)),
            concept("Bo-dem-tai-lua-chon", P(28)),
            concept("Thoi-gian-tiep-xuc-du-bao", P(34, 35)),
            concept("Ty-le-thong-tin-du-moi", P(33, 38, 30, 1)),
            concept("Nguong-do-moi", P(38, 33, 35)),
            concept("Pham-vi-danh-gia", P(30, 1)),
        ]),
    ])),
]
LEFT = [
    ("4", branch("🧪 Phương pháp", [
        concept("Kiem-chung-mo-hinh", [claim("LD03", P(3, 4, 5)), *P(1, 31)]),
        claim("LD17", P(30, 31)),
        concept("Phuong-an-doi-chung", P(1, 36)),
        concept("Thiet-ke-thuc-nghiem", [claim("LD18", P(32, 36, 37))]),
        concept("Bien-khong-thua-kem", P(32)),
    ])),
    ("6", branch("⚙️ Ràng buộc hiện thực", [
        claim("LD12", P(29)),
        claim("LD13", P(35, 28)),
    ])),
    ("3", branch("🌏 Bối cảnh & ý nghĩa", [
        claim("LD04", P(6)),
        claim("LD11", P(35)),
        claim("LD14", P(18, 24, 23, 25)),
        claim("LD15", P(26)),
        claim("LD16", P(40)),
        claim("LD20", P(14, 15, 16, 17, 18, 19, 20, 21, 22)),
    ])),
]

# ---------- bố cục cây ----------
W = {0: 520, 1: 400, 2: 420, 3: 400, 4: 360}
HN, VGAP, HGAP = 72, 16, 90
nodes, edges = [], []
counter = [0]


def nid():
    counter[0] += 1
    return f"n{counter[0]}"


def leaves(t):
    return max(1, sum(leaves(c) for c in t[2]))


def place(t, depth, side, x_parent_edge, y_top, color):
    """Đặt nút t; trả về id. x_parent_edge: cạnh của cha phía hướng ra."""
    kind, text, children = t
    w = W.get(depth, 360)
    span = leaves(t) * (HN + VGAP)
    y = y_top + span / 2 - HN / 2
    x = x_parent_edge + HGAP if side > 0 else x_parent_edge - HGAP - w
    i = nid()
    n = {"id": i, "type": "text", "text": text, "x": round(x), "y": round(y), "width": w, "height": HN, "color": color}
    if kind in ("branch", "branchlink"):
        n["text"] = f"**{text}**"
    nodes.append(n)
    cy = y_top
    for c in children:
        cid = place(c, depth + 1, side, x + w if side > 0 else x, cy, color)
        edges.append({"id": f"e{len(edges)}", "fromNode": i, "toNode": cid,
                      "fromSide": "right" if side > 0 else "left",
                      "toSide": "left" if side > 0 else "right", "color": color, "toEnd": "none"})
        cy += leaves(c) * (HN + VGAP)
    return i


def build_canvas():
    total_r = sum(leaves(b) for _, b in RIGHT) * (HN + VGAP) + 120 * (len(RIGHT) - 1)
    total_l = sum(leaves(b) for _, b in LEFT) * (HN + VGAP) + 120 * (len(LEFT) - 1)
    cw, ch = 560, 220
    center = {"id": "center", "type": "text", "x": -cw // 2, "y": -ch // 2, "width": cw, "height": ch, "color": "2",
              "text": "# ĐỀ TÀI\n**Cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong 5G NR "
                      "Sidelink Mode 2**\n\n[[Xac-suat-giu-p|Biến: p]] · [[Thoi-gian-tiep-xuc-du-bao|Đầu vào: tiếp xúc]] "
                      "· [[Ty-le-thong-tin-du-moi|Chỉ tiêu: độ mới]]"}
    nodes.append(center)
    for side, branches, total in ((1, RIGHT, total_r), (-1, LEFT, total_l)):
        y = -total / 2
        edge_x = cw // 2 if side > 0 else -cw // 2
        for color, b in branches:
            bid = place(b, 1, side, edge_x + (60 if side > 0 else -60), y, color)
            edges.append({"id": f"e{len(edges)}", "fromNode": "center", "toNode": bid,
                          "fromSide": "right" if side > 0 else "left",
                          "toSide": "left" if side > 0 else "right", "color": color, "toEnd": "none"})
            y += leaves(b) * (HN + VGAP) + 120
    return {"nodes": nodes, "edges": edges}


def build_md():
    """Mindmap cho plugin Mindmap NextGen: link dạng obsidian:// để bấm mở ghi chú."""
    import re
    import urllib.parse
    vault = Path.cwd().name  # tên vault = thư mục đang chạy (DylanTran_Work)
    paths = {f.stem: f.with_suffix("").as_posix() for f in Path("Research").rglob("*.md")}

    def mdlink(text):
        def rep(m):
            target, label = m.group(1), m.group(2)
            if target not in paths:
                return label
            uri = "obsidian://open?vault=" + urllib.parse.quote(vault) + "&file=" + urllib.parse.quote(paths[target])
            return f"[{label.replace('[', '(').replace(']', ')')}]({uri})"
        return re.sub(r"\[\[([^|\]]+)\|(.+?)\]\](?!\])", rep, text)

    out = ["---", "type: moc", "markmap:", "  initialExpandLevel: 2", "  colorFreezeLevel: 2",
           "  coloring: branch", "  maxWidth: 380", "---",
           "# ĐỀ TÀI: Duy trì liên lạc thích nghi theo tính di động – 5G NR Sidelink Mode 2"]

    def walk(t, d):
        kind, text, ch = t
        label = mdlink(text)
        out.append(f"## {label}" if d == 0 else "  " * (d - 1) + "- " + label)
        for c in ch:
            walk(c, d + 1)
    for _, b in RIGHT + LEFT:
        walk(b, 0)
    return "\n".join(out) + "\n"


def main():
    if not Path("Research").is_dir():
        print("Không thấy Research/ - hãy chạy ở thư mục DylanTran_Work")
        return
    OUTDIR.mkdir(parents=True, exist_ok=True)
    data = build_canvas()
    (OUTDIR / "Mindmap-de-tai.canvas").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUTDIR / "Mindmap-de-tai.md").write_text(build_md(), encoding="utf-8")
    used = {int(n["text"].split("|[")[1].split("]")[0]) for n in data["nodes"] if "|[" in n["text"]}
    print(f"Đã tạo: {OUTDIR}/Mindmap-de-tai.canvas  ({len(data['nodes'])} ô)")
    print(f"Đã tạo: {OUTDIR}/Mindmap-de-tai.md")
    missing = sorted(set(T.STEM) - used)
    print("Tài liệu có trong mindmap:", len(used), "/ 41", f"(thiếu: {missing})" if missing else "")


if __name__ == "__main__":
    main()
