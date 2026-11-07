#!/usr/bin/env python3
"""
Renumber the 41 references of NR-Sidelink-Mode2-Thesis to match the updated bibliography
(outline section 12), everywhere at once:

  1. PDF files            Research/01_Projects/NR-Sidelink-Mode2-Thesis/Papers/**/NN_*.pdf
  2. Obsidian paper notes  Research/02_Knowledge-Base/Paper-Notes/NN_*.md  (+ `ref:` and "# [NN]" heading)
  3. Links in every note / canvas / mindmap (wikilinks, aliases "[n]" / "(n)", obsidian:// URIs)
  4. Plain citations "[n]" in claims, concepts, methods, questions/hypotheses and project notes
  5. Zotero linked-attachment paths (zotero.sqlite, with automatic backup)
  6. Embedded reference numbers inside the thesis scripts in Research/_scripts

Run from the vault root (DylanTran_Work).  CLOSE Obsidian and Zotero first.

    python3 Research/_scripts/renumber_refs.py            # dry run: show what would change
    python3 Research/_scripts/renumber_refs.py --apply    # do it

Options:
    --zotero-db PATH   default: ~/Zotero/zotero.sqlite
    --no-zotero        skip the Zotero step
"""
import argparse
import datetime
import re
import shutil
import sqlite3
from pathlib import Path

R = Path("Research")
PAPERS = R / "01_Projects/NR-Sidelink-Mode2-Thesis/Papers"
NOTES = R / "02_Knowledge-Base/Paper-Notes"
SCRIPTS = R / "_scripts"

# Old number -> file stem (without number), as created by the earlier scripts
STEM = {
    1: "Ali_2021_NR-V2X-Mode2-Overview", 2: "Garcia_2021_Tutorial-5G-NR-V2X",
    3: "Todisco_2021_Mode2-OpenSource-Simulator", 4: "Gonzalez_2023_Mode2-Optimal-Management",
    5: "Lusvarghi_2024_Link-Level-Sidelink", 6: "Lusvarghi_2023_SPS-vs-Dynamic",
    7: "MolinaGalan_2024_ReEvaluation", 8: "MolinaGalan_2026_Selective-ReEvaluation",
    9: "Rolich_2025_Rethinking-Persistent-Scheduling", 10: "Rolich_2024_AoI-Persistence-Propagation",
    11: "Dayal_2023_Adaptive-RRI", 12: "Xu_2026_Velocity-Adaptive-AoI", 13: "Yin_2024_Reuse-Distance",
    14: "Elsharief_2025_Mode2-Analytical", 15: "Tabassum_2025_Collision-Probabilities",
    16: "Rehman_2023_Multiple-Access-Interference", 17: "Todisco_2024_Full-Duplex-Collision",
    18: "Bazzi_2026_Repetitions-SIC", 19: "Elsharief_2026_CRSE", 20: "Guerra_2025_Coexisting-Traffic",
    21: "Srivastava_2023_HighFreq-Power-Control", 22: "Fu_2024_Multi-Hop-Relay",
    23: "Wael_2025_Survey-Resource-Allocation", 24: "Annu_2024_Survey-6G-Sidelink",
    25: "Bazzi_2021_Sidelink-Design-Review", 26: "LeManhTuan_2025_Smart-RSU",
    27: "3GPP_2021_TS38214-v16.6.0", 28: "3GPP_2021_TS38321-v16.6.0", 29: "3GPP_2021_TS38331-v16.6.0",
    30: "3GPP_2019_TR37885-v15.3.0", 31: "CTTC_2024_5G-LENA", 32: "Morris_2019_Simulation-Studies",
    33: "Kaul_2012_Real-Time-Status", 34: "Su_2001_Mobility-Prediction",
    35: "ETSI_2019_EN302637-2-CAM-v1.4.1", 36: "Montgomery_2017_Design-Analysis-Experiments",
    37: "Law_2015_Simulation-Modeling-Analysis", 38: "AbdelAziz_2018_URLLC-AoI-Tail",
    39: "Bezmenov_2026_AoI-SPS", 40: "TTg_2024_QD36-QuyHoach-HaTangTTTT",
    41: "Rolich_2024_AoI-Congestion-Control",
}

# Old number -> new number (matched by DOI / title against the updated bibliography)
MAP = {
    1: 1, 2: 2, 28: 3, 27: 4, 29: 5, 30: 6, 31: 7, 3: 8, 4: 9, 5: 10,
    6: 11, 9: 12, 10: 13, 39: 14, 7: 15, 8: 16, 11: 17, 41: 18, 13: 19, 12: 20,
    14: 21, 15: 22, 16: 23, 17: 24, 18: 25, 19: 26, 20: 27, 21: 28, 22: 29, 23: 30,
    24: 31, 25: 32, 26: 33, 40: 34, 35: 35, 33: 36, 38: 37, 34: 38, 36: 39, 32: 40, 37: 41,
}
assert sorted(MAP) == list(range(1, 42)) and sorted(MAP.values()) == list(range(1, 42))

OLD_NAME = {o: f"{o:02d}_{STEM[o]}" for o in STEM}
NEW_NAME = {o: f"{MAP[o]:02d}_{STEM[o]}" for o in STEM}
NAME_RE = re.compile("|".join(re.escape(n) for n in sorted(OLD_NAME.values(), key=len, reverse=True)))
OLD_BY_NAME = {v: k for k, v in OLD_NAME.items()}

# Folders whose plain "[n]" citations refer to this thesis' bibliography
CITATION_SCOPE = [
    R / "02_Knowledge-Base/Research-Synthesis", R / "02_Knowledge-Base/Research-Questions",
    R / "02_Knowledge-Base/Concepts", R / "02_Knowledge-Base/Methodologies",
    R / "01_Projects/NR-Sidelink-Mode2-Thesis",
]
PLAIN_CITE = re.compile(r"(?<![\[|\w(])\[(\d{1,2})\](?![\](:])")


def renumber_plain(text):
    return PLAIN_CITE.sub(lambda m: f"[{MAP[int(m.group(1))]}]" if int(m.group(1)) in MAP else m.group(0), text)


def update_text(text, path):
    """Return updated text for a note / canvas file."""
    # 1) old file names -> new file names (single pass, no chained replacements)
    t = NAME_RE.sub(lambda m: NEW_NAME[OLD_BY_NAME[m.group(0)]], text)
    # 2) aliases that carry the number: [[NN_x|[n] ...]] and [[NN_x|(n) ...]]
    t = re.sub(r"\[\[(\d\d)_([^\]|]+)\|\[\d+\]", lambda m: f"[[{m.group(1)}_{m.group(2)}|[{int(m.group(1))}]", t)
    t = re.sub(r"\[\[(\d\d)_([^\]|]+)\|\(\d+\)", lambda m: f"[[{m.group(1)}_{m.group(2)}|({int(m.group(1))})", t)
    # 3) markdown links of the mindmap: [(n) label](obsidian://...Paper-Notes/NN_x)
    t = re.sub(r"\[\(\d+\)([^\]]*)\]\((obsidian://[^)]*?Paper-Notes/(\d\d)_[^)]*)\)",
               lambda m: f"[({int(m.group(3))}){m.group(1)}]({m.group(2)})", t)
    # 4) plain citations "[n]" only inside the thesis scope
    if any(scope in path.parents for scope in CITATION_SCOPE):
        t = renumber_plain(t)
    return t


def patch_script(name, text):
    """Rewrite embedded reference numbers in the thesis scripts."""
    m = lambda n: MAP[int(n)] if int(n) in MAP else int(n)
    if name in ("tai_tai_lieu.py", "kiem_tra_tai_lieu.py", "tao_ma_tran.py"):
        # tuples:  (N, "GG", "Stem", ...
        text = re.sub(r'^(\s*)\((\d+), "(\d\d)", "', lambda g: f'{g.group(1)}({m(g.group(2))}, "{g.group(3)}", "', text, flags=re.M)
    if name == "tao_tri_thuc.py":
        # STEM dict keys  N: "Stem"
        stems = "|".join(re.escape(s) for s in STEM.values())
        text = re.sub(rf'(?<![\w"])(\d+): "({stems})"', lambda g: f'{m(g.group(1))}: "{g.group(2)}"', text)
        # integer lists [a, b, c] (reference lists of claims / concepts / methods)
        text = re.sub(r"\[(\d+(?:, \d+)*)\]", lambda g: "[" + ", ".join(str(m(x)) for x in g.group(1).split(", ")) + "]", text)
    if name == "tao_mindmap.py":
        text = re.sub(r"P\((\d+(?:, \d+)*)\)", lambda g: "P(" + ", ".join(str(m(x)) for x in g.group(1).split(", ")) + ")", text)
    if name == "tao_canvas.py":
        text = re.sub(r'(?<=[{ ])(\d+): "(\d\d)"', lambda g: f'{m(g.group(1))}: "{g.group(2)}"', text)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--zotero-db", default=str(Path.home() / "Zotero" / "zotero.sqlite"))
    ap.add_argument("--no-zotero", action="store_true")
    a = ap.parse_args()
    if not R.is_dir():
        print("Không thấy Research/ - hãy chạy ở thư mục DylanTran_Work")
        return

    print("THỰC HIỆN" if a.apply else "XEM TRƯỚC (thêm --apply để làm thật)")
    print("\nBảng đổi số (cũ -> mới):")
    for o in sorted(STEM, key=lambda x: MAP[x]):
        if o != MAP[o]:
            print(f"   [{o:2d}] -> [{MAP[o]:2d}]  {STEM[o]}")

    # ---- collect file renames ----
    renames = []
    for o in STEM:
        if o == MAP[o]:
            continue
        for f in list(PAPERS.rglob(f"{OLD_NAME[o]}.*")) + list(NOTES.glob(f"{OLD_NAME[o]}.md")):
            renames.append((f, f.with_name(NEW_NAME[o] + f.suffix)))
    n_pdf = sum(1 for s, _ in renames if s.suffix != ".md")
    n_note = sum(1 for s, _ in renames if s.suffix == ".md")

    # ---- collect text changes (computed on original paths, written after rename) ----
    text_files = [p for p in list(R.rglob("*.md")) + list(R.rglob("*.canvas"))
                  if "Highlights" not in p.parts and "_scripts" not in p.parts]
    changes = {}
    for p in text_files:
        old = p.read_text(encoding="utf-8")
        new = update_text(old, p)
        if p.parent == NOTES and NAME_RE.fullmatch(p.stem):
            num = MAP[OLD_BY_NAME[p.stem]]
            new = re.sub(r"^ref: \d+", f"ref: {num}", new, count=1, flags=re.M)
            new = re.sub(r"^# \[\d+\]", f"# [{num:02d}]", new, count=1, flags=re.M)
            if p.stem == OLD_NAME[39]:
                new = new.replace("IEEE Transactions on Vehicular Technology (arXiv:2412.14616)",
                                  "IEEE Transactions on Vehicular Technology, vol. 75, no. 9, pp. 20547-20560")
        if new != old:
            changes[p] = new

    scripts = {}
    for s in SCRIPTS.glob("*.py"):
        if s.name == Path(__file__).name:
            continue
        old = s.read_text(encoding="utf-8")
        new = patch_script(s.name, old)
        if new != old:
            scripts[s] = new

    print(f"\n1. Đổi tên {n_pdf} file PDF")
    print(f"2. Đổi tên {n_note} ghi chú bài báo")
    print(f"3. Cập nhật nội dung {len(changes)} ghi chú / canvas")
    print(f"4. Cập nhật số tài liệu trong {len(scripts)} script: {', '.join(s.name for s in scripts) or '-'}")

    # ---- Zotero ----
    zdb = Path(a.zotero_db).expanduser()
    zplan = []
    if not a.no_zotero:
        if not zdb.exists():
            print(f"5. Zotero: không thấy {zdb} (dùng --zotero-db để chỉ đường dẫn, hoặc --no-zotero)")
        else:
            try:
                con = sqlite3.connect(f"file:{zdb}?mode=ro", uri=True, timeout=1)
                rows = con.execute("SELECT itemID, path FROM itemAttachments WHERE path IS NOT NULL").fetchall()
                con.close()
            except sqlite3.OperationalError as e:
                print(f"5. Zotero: không đọc được database ({e}). Hãy ĐÓNG Zotero rồi chạy lại.")
                return
            new_by_old = {OLD_NAME[o]: NEW_NAME[o] for o in STEM if o != MAP[o]}
            skipped = 0
            for item_id, path in rows:
                fname = path.replace("\\", "/").rsplit("/", 1)[-1].split(":", 1)[-1]
                stem, dot, ext = fname.rpartition(".")
                if stem in new_by_old:
                    if path.startswith("storage:"):
                        skipped += 1  # stored copy inside Zotero, independent of the vault
                        continue
                    zplan.append((item_id, path, path[: len(path) - len(fname)] + new_by_old[stem] + dot + ext))
            print(f"5. Zotero: cập nhật {len(zplan)} đường dẫn PDF liên kết"
                  + (f" (bỏ qua {skipped} bản lưu trong Zotero storage)" if skipped else ""))

    if not a.apply:
        print("\nKiểm tra xong. Nhớ: commit Git trước, đóng Obsidian và Zotero, rồi chạy lại với --apply.")
        return

    # ---- apply: two-phase rename to avoid name collisions ----
    tmp = [(src, src.with_name(src.name + ".renumber_tmp"), dst) for src, dst in renames]
    for src, t, _ in tmp:
        src.rename(t)
    for _, t, dst in tmp:
        t.rename(dst)
    old_to_new_path = {src: dst for src, dst in renames}
    for p, content in changes.items():
        old_to_new_path.get(p, p).write_text(content, encoding="utf-8")
    for s, content in scripts.items():
        s.write_text(content, encoding="utf-8")

    if zplan:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = zdb.with_name(f"zotero.sqlite.bak-renumber-{stamp}")
        shutil.copy2(zdb, backup)
        con = sqlite3.connect(zdb, timeout=1)
        with con:
            for item_id, _, new_path in zplan:
                con.execute("UPDATE itemAttachments SET path = ? WHERE itemID = ?", (new_path, item_id))
        con.close()
        print(f"\nĐã sao lưu Zotero: {backup}")

    print("\nXong. Tiếp theo:")
    print("  - Mở Zotero, mở thử vài PDF")
    print("  - Mở Obsidian, kiểm tra Literature-Matrix, Bản đồ đề tài, Mindmap")
    print("  - python3 Research/_scripts/kiem_tra_tai_lieu.py")
    print('  - cd Research && git add -A && git commit -m "Renumber references to match updated bibliography" && git push')


if __name__ == "__main__":
    main()
