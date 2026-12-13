#!/usr/bin/env python3
"""
Nối ghi chú Obsidian với Zotero: tự điền `citekey` và `zotero` (link mở bài trong Zotero)
cho các ghi chú trong Research/02_Knowledge-Base/Paper-Notes, dựa trên file .bib xuất từ Zotero.

Chuẩn bị:
  1. Zotero đã cài Better BibTeX.
  2. Zotero: File -> Export Library... -> Format: "Better BibTeX" -> lưu thành zotero.bib
     (đặt cạnh script này).

Cách chạy (ở thư mục gốc vault Research/):
    python3 import_zotero.py zotero.bib

Ghép theo DOI trước, sau đó theo tiêu đề. Chỉ điền vào ô đang trống -> không ghi đè gì bạn đã sửa.
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

NOTES = (Path(__file__).resolve().parent.parent / "02_Knowledge-Base/Paper-Notes")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def parse_bib(text):
    """Trả về list (citekey, doi, title) từ file .bib."""
    entries = []
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", text, re.S):
        key, body = m.group(1), m.group(2)

        def field(name):
            f = re.search(rf"\b{name}\s*=\s*[{{\"](.+?)[}}\"]\s*,?\s*\n", body, re.S | re.I)
            return re.sub(r"[{}]", "", f.group(1)).strip() if f else ""

        entries.append((key, field("doi").lower(), field("title")))
    return entries


def get_prop(text, name):
    m = re.search(rf"^{name}:\s*(.*)$", text, re.M)
    if not m:
        return None
    v = m.group(1).strip()
    try:
        return json.loads(v) if v else ""
    except Exception:
        return v.strip('"').strip("'")


def set_prop(text, name, value):
    """Điền giá trị cho thuộc tính nếu đang trống."""
    new = f'{name}: {json.dumps(value, ensure_ascii=False)}'
    return re.sub(rf'^{name}:\s*("")?\s*$', new, text, count=1, flags=re.M)


def main():
    if len(sys.argv) < 2:
        print("Cách dùng: python3 import_zotero.py zotero.bib")
        return
    bib = Path(sys.argv[1])
    if not bib.exists():
        print(f"Không thấy file {bib}")
        return
    if not NOTES.is_dir():
        print(f"Không thấy thư mục {NOTES.resolve()} - kiểm tra cấu trúc thư mục Research/")
        return

    entries = parse_bib(bib.read_text(encoding="utf-8"))
    by_doi = {d: k for k, d, t in entries if d}
    by_title = {norm(t): k for k, d, t in entries if t}
    print(f"Đọc được {len(entries)} mục từ {bib.name}\n")

    filled, already, unmatched, fuzzy, used = 0, 0, [], [], set()
    for f in sorted(NOTES.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        if get_prop(text, "ref") is None:
            continue
        cur = get_prop(text, "citekey")
        if cur:
            already += 1
            key = cur
            used.add(key)
        else:
            doi = (get_prop(text, "doi") or "").lower()
            title = get_prop(text, "title") or ""
            key = by_doi.get(doi) if doi else None
            key = key or by_title.get(norm(title))
            if not key:  # ghép gần đúng theo tiêu đề (tiêu đề hơi khác, thiếu DOI...)
                nt, best, score = norm(title), None, 0.0
                for k, d, t in entries:
                    if k in used or not t:
                        continue
                    s = difflib.SequenceMatcher(None, nt, norm(t)).ratio()
                    if nt and (nt in norm(t) or norm(t) in nt):
                        s = max(s, 0.9)
                    if s > score:
                        best, score = k, s
                if score >= 0.8:
                    key = best
                    fuzzy.append((f.stem, best, round(score, 2)))
            if not key:
                unmatched.append(f.stem)
                continue
            text = set_prop(text, "citekey", key)
            filled += 1
        used.add(key)
        if not get_prop(text, "zotero"):
            text = set_prop(text, "zotero", f"zotero://select/items/@{key}")
        f.write_text(text, encoding="utf-8")

    print(f"Đã điền mới : {filled}")
    print(f"Đã có sẵn   : {already}")
    if fuzzy:
        print(f"\nGhép gần đúng theo tiêu đề ({len(fuzzy)}) - hãy kiểm tra lại cho chắc:")
        for s, k, sc in fuzzy:
            print(f"    {s}  ->  {k}  (độ khớp {sc})")
    if unmatched:
        print(f"\nKhông ghép được ({len(unmatched)}) - kiểm tra bài đã có trong Zotero chưa, hoặc điền citekey tay:")
        for s in unmatched:
            print("   ", s)
    unused = [(k, t) for k, d, t in entries if k not in used]
    if unused:
        print(f"\nMục trong Zotero chưa gắn với ghi chú nào ({len(unused)}):")
        for k, t in unused:
            print(f"    {k:28s} {t[:80]}")
        print("\n-> Nếu thấy mục tương ứng, mở ghi chú trong Obsidian, điền citekey bằng tay rồi chạy lại script")
        print("   (script sẽ tự điền link zotero).")


if __name__ == "__main__":
    main()
