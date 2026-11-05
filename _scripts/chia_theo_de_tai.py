#!/usr/bin/env python3
"""
Tổ chức Research theo đề tài: tri thức dùng chung (02_Knowledge-Base), PDF + dự án tách theo đề tài.

Chạy ở thư mục DylanTran_Work (nơi chứa Research/):

  1) Chuyển 41 PDF của đề tài hiện tại vào thư mục đề tài (xem trước, chưa làm gì):
        python3 Research/_scripts/chia_theo_de_tai.py move
     Thực hiện thật:
        python3 Research/_scripts/chia_theo_de_tai.py move --apply

  2) Tạo khung cho một đề tài mới sau này:
        python3 Research/_scripts/chia_theo_de_tai.py new Ten-De-Tai-Moi

Lệnh "move" sẽ:
  - chuyển Research/00_Inbox/NR-V2X_41TaiLieu/*  ->  Research/01_Projects/NR-Sidelink-Mode2-Thesis/Papers/
  - sửa mọi liên kết PDF trong ghi chú Obsidian
  - thêm thuộc tính  project: ["[[NR-Sidelink-Mode2-Thesis]]"]  cho ghi chú bài báo, luận điểm, Q/H, ND
  - tạo ghi chú trang chủ đề tài (liệt kê tài liệu, luận điểm của đề tài)
  - cập nhật đường dẫn mặc định trong các script khác
"""
import argparse
import re
import shutil
from pathlib import Path

R = Path("Research")
PROJECT = "NR-Sidelink-Mode2-Thesis"
OLD_PDF = "00_Inbox/NR-V2X_41TaiLieu"
NEW_PDF = f"01_Projects/{PROJECT}/Papers"
SCRIPTS = R / "_scripts"
TAGGED_DIRS = ["02_Knowledge-Base/Paper-Notes", "02_Knowledge-Base/Research-Synthesis",
               "02_Knowledge-Base/Research-Questions", f"01_Projects/{PROJECT}/02_Research-Design"]

PROJECT_SUBDIRS = ["Papers", "00_Management/meeting-notes", "01_Literature-Review", "02_Research-Design",
                   "03_Experiments/configurations", "03_Experiments/scripts", "03_Experiments/raw-data",
                   "03_Experiments/processed-data", "03_Experiments/figures", "03_Experiments/experiment-logs",
                   "04_Writing", "05_Presentations", "06_Deliverables"]


def home_note(name, title):
    pn = "Research/02_Knowledge-Base/Paper-Notes"
    return f"""---
type: project
status: active
---
# {title}

> Trang chủ đề tài. Mọi ghi chú có `project: ["[[{name}]]"]` sẽ tự hiện ở đây.
> PDF của đề tài: `Research/01_Projects/{name}/Papers/`

## Tài liệu của đề tài
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", year AS "Năm", status AS "Đọc", priority AS "Ưu tiên"
FROM "{pn}"
WHERE contains(project, [[{name}]])
SORT ref ASC
```

## Tiến độ đọc
```dataview
TABLE WITHOUT ID status AS "Trạng thái", length(rows) AS "Số tài liệu"
FROM "{pn}"
WHERE contains(project, [[{name}]])
GROUP BY status
```

## Luận điểm, câu hỏi, giả thuyết, nội dung
```dataview
TABLE WITHOUT ID file.link AS "Ghi chú", type AS "Loại"
FROM "Research"
WHERE contains(project, [[{name}]]) AND type != "paper" AND type != "survey" AND type != "standard"
  AND type != "book" AND type != "code" AND type != "policy"
SORT type ASC, file.name ASC
```
"""


def add_project_prop(text, name):
    """Thêm project vào frontmatter nếu chưa có."""
    if not text.startswith("---"):
        return text, False
    end = text.find("\n---", 3)
    if end < 0:
        return text, False
    fm = text[:end]
    if re.search(r"^project:", fm, re.M):
        return text, False
    return fm + f'\nproject: ["[[{name}]]"]' + text[end:], True


def cmd_move(apply):
    src, dst = R / OLD_PDF, R / NEW_PDF
    if not R.is_dir():
        print("Không thấy Research/ - hãy chạy ở thư mục DylanTran_Work")
        return
    items = sorted(src.iterdir()) if src.is_dir() else []
    mds = [f for f in R.rglob("*.md") if "_scripts" not in f.parts]
    link_files = [f for f in mds if OLD_PDF in f.read_text(encoding="utf-8")]
    tag_files = [f for d in TAGGED_DIRS for f in (R / d).glob("*.md")]
    scripts = [f for f in SCRIPTS.glob("*.py") if OLD_PDF in f.read_text(encoding="utf-8") and f.name != Path(__file__).name]

    print(f"{'THỰC HIỆN' if apply else 'XEM TRƯỚC (thêm --apply để làm thật)'}\n")
    print(f"1. Chuyển {len(items)} mục:  Research/{OLD_PDF}/  ->  Research/{NEW_PDF}/")
    for i in items:
        print(f"     {i.name}")
    print(f"2. Sửa liên kết PDF trong {len(link_files)} ghi chú")
    print(f"3. Gắn project cho tối đa {len(tag_files)} ghi chú (bỏ qua ghi chú đã có)")
    print(f"4. Tạo trang chủ đề tài: Research/01_Projects/{PROJECT}/{PROJECT}.md")
    print(f"5. Cập nhật đường dẫn trong {len(scripts)} script: {', '.join(s.name for s in scripts) or '-'}")
    if not apply:
        if not items:
            print(f"\n! Không thấy Research/{OLD_PDF} (có thể đã chuyển rồi).")
        return

    dst.mkdir(parents=True, exist_ok=True)
    for i in items:
        target = dst / i.name
        if target.exists():
            print(f"  ! đã có, bỏ qua: {target}")
            continue
        shutil.move(str(i), str(target))
    if src.is_dir() and not any(src.iterdir()):
        src.rmdir()
    (R / "00_Inbox").mkdir(exist_ok=True)
    (R / "00_Inbox" / ".gitkeep").touch()  # giữ thư mục Inbox rỗng trên Git

    for f in link_files:
        f.write_text(f.read_text(encoding="utf-8").replace(OLD_PDF, NEW_PDF), encoding="utf-8")

    tagged = 0
    for f in tag_files:
        new, changed = add_project_prop(f.read_text(encoding="utf-8"), PROJECT)
        if changed:
            f.write_text(new, encoding="utf-8")
            tagged += 1

    home = R / "01_Projects" / PROJECT / f"{PROJECT}.md"
    if not home.exists():
        home.write_text(home_note(PROJECT, "Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động "
                                  "giữa các UE trong mạng 5G NR Sidelink Mode 2"), encoding="utf-8")

    for s in scripts:
        s.write_text(s.read_text(encoding="utf-8").replace(f"Research/{OLD_PDF}", f"Research/{NEW_PDF}")
                     .replace(f'"{OLD_PDF}"', f'"{NEW_PDF}"'), encoding="utf-8")

    print(f"\nXong. Đã gắn project cho {tagged} ghi chú.")
    print("Tiếp theo: đổi Linked Attachment Base Directory trong Zotero sang thư mục Papers mới, rồi commit Git.")


def cmd_new(name):
    base = R / "01_Projects" / name
    if base.exists():
        print(f"Đã có thư mục {base}")
        return
    for d in PROJECT_SUBDIRS:
        (base / d).mkdir(parents=True, exist_ok=True)
        if not any((base / d).iterdir()):
            (base / d / ".gitkeep").touch()
    (base / f"{name}.md").write_text(home_note(name, name.replace("-", " ")), encoding="utf-8")
    print(f"Đã tạo đề tài mới: {base}")
    print(f"  - PDF đặt vào: {base}/Papers/")
    print(f'  - Ghi chú bài báo của đề tài: thêm  project: ["[[{name}]]"]  vào Properties')
    print(f"  - Trang chủ: {base}/{name}.md")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("move")
    m.add_argument("--apply", action="store_true")
    n = sub.add_parser("new")
    n.add_argument("name")
    a = ap.parse_args()
    cmd_move(a.apply) if a.cmd == "move" else cmd_new(a.name)


if __name__ == "__main__":
    main()
