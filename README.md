# Research — Hướng dẫn sử dụng từ A đến Z

Kho nghiên cứu cá nhân, dùng chung cho mọi đề tài: tài liệu, ghi chú, ma trận tổng hợp, mạng tri thức, thực nghiệm.

- **Vault Obsidian:** `DylanTran_Work/` (thư mục chứa `Research/`)
- **Git repo:** `Research/` (GitHub, private)
- **Mọi lệnh script đều chạy ở `DylanTran_Work/`** — ví dụ `python3 Research/_scripts/<script>.py`

---

## Mục lục
1. [Hệ thống gồm những gì](#1-hệ-thống-gồm-những-gì)
2. [Cấu trúc thư mục & quy ước đặt tên](#2-cấu-trúc-thư-mục--quy-ước-đặt-tên)
3. [Cài đặt một lần](#3-cài-đặt-một-lần)
4. [Quy trình A→Z cho một đề tài mới](#4-quy-trình-az-cho-một-đề-tài-mới)
5. [Danh sách script](#5-danh-sách-script)
6. [Làm việc hằng ngày & hằng tuần](#6-làm-việc-hằng-ngày--hằng-tuần)
7. [Git](#7-git)
8. [Phụ lục: thuộc tính chuẩn, template, truy vấn mẫu](#8-phụ-lục)
9. [Xử lý sự cố](#9-xử-lý-sự-cố)

---

## 1. Hệ thống gồm những gì

| Công cụ | Vai trò | Nguồn dữ liệu chính của |
|---|---|---|
| **Zotero** (+ Better BibTeX) | Thư viện tài liệu: metadata, PDF, highlight, trích dẫn | Tài liệu & trích dẫn |
| **Obsidian** (+ Dataview, Git, Zotero Integration, Mindmap NextGen, Canvas Mindmap) | Ghi chú, ma trận, luận điểm, giả thuyết, mindmap | Hiểu biết & lập luận |
| **Git + GitHub** | Đồng bộ, sao lưu, lịch sử thay đổi | Phiên bản |
| **Python scripts** (`_scripts/`) | Tự động hóa: tạo đề tài, tải/kiểm tra PDF, ma trận, nối Zotero | — |

**Nguyên tắc:** mỗi loại dữ liệu có một nơi gốc duy nhất. Một bài báo = **một** ghi chú duy nhất trong `02_Knowledge-Base/Paper-Notes/`, dù dùng cho nhiều đề tài.

---

## 2. Cấu trúc thư mục & quy ước đặt tên

```
Research/
├── README.md                    ← tài liệu này
├── 00_Inbox/                    ← PDF mới tải, chưa phân loại (tạm thời)
├── 01_Projects/                 ← MỖI ĐỀ TÀI MỘT THƯ MỤC
│   ├── README.md                ← quy ước đặt tên đề tài
│   └── <Topic>-<Type>/
│       ├── <Topic>-<Type>.md    ← trang chủ đề tài (thông tin + bảng tự cập nhật)
│       ├── Papers/              ← PDF của đề tài (Zotero liên kết tới đây)
│       ├── 00_Management/       ← kế hoạch, timeline, ghi chú họp GVHD
│       ├── 01_Literature-Review/← Literature-Matrix.md, research-gap, related-work
│       ├── 02_Research-Design/  ← câu hỏi, giả thuyết, ND, bản đồ, mindmap, canvas
│       ├── 03_Experiments/      ← configurations, scripts, raw-data, processed-data, figures, experiment-logs
│       ├── 04_Writing/          ← bản thảo luận văn / bài báo
│       ├── 05_Presentations/
│       └── 06_Deliverables/     ← bản đã nộp, giữ cố định
├── 02_Knowledge-Base/           ← TRI THỨC DÙNG CHUNG cho mọi đề tài
│   ├── Paper-Notes/             ← ghi chú bài báo (1 bài = 1 ghi chú)
│   │   └── Highlights/          ← highlight kéo từ Zotero
│   ├── Concepts/                ← khái niệm
│   ├── Research-Synthesis/      ← luận điểm (claims)
│   ├── Research-Questions/      ← câu hỏi & giả thuyết
│   └── Methodologies/           ← phương pháp
├── 03_Templates/                ← template ghi chú
└── _scripts/                    ← công cụ Python
```

### Quy ước đặt tên

| Đối tượng | Chuẩn | Ví dụ |
|---|---|---|
| Thư mục đề tài | `<Topic>-<Type>` — Topic tiếng Anh, nối bằng `-`; Type ∈ `Thesis` `Paper` `Proposal` `Report` `Course` `Study` | `NR-Sidelink-Mode2-Thesis`, `V2X-AoI-Paper` |
| PDF | `<NN>_<TácGiả>_<Năm>_<TừKhóa>.pdf` (NN = số thứ tự trong danh mục của đề tài) | `07_MolinaGalan_2024_ReEvaluation.pdf` |
| Ghi chú bài báo (đề tài mới) | `<TácGiả>_<Năm>_<TừKhóa>` — **không đánh số** vì ghi chú dùng chung giữa các đề tài | `Rolich_2024_AoI-Congestion-Control` |
| Ghi chú bài báo (đề tài NR-Sidelink-Mode2-Thesis) | Giữ tên có số như hiện tại | `01_Ali_2021_NR-V2X-Mode2-Overview` |
| Luận điểm | `LDnn - <câu khẳng định ngắn>` | `LD05 - Giữ tài nguyên là con dao hai lưỡi` |
| Commit message | Tiếng Anh, thể mệnh lệnh | `Add project V2X-AoI-Paper`, `Update literature matrix` |
| Comment trong code | Tiếng Anh | |

---

## 3. Cài đặt một lần

### 3.1. Công cụ dòng lệnh (macOS)
```bash
git --version                # nếu chưa có, macOS sẽ đề nghị cài Command Line Tools
brew install gh              # GitHub CLI
gh auth login                # GitHub.com → HTTPS → Login with a web browser
git config --global user.name  "Tran Dai Duong"
git config --global user.email "<email GitHub>"
```

### 3.2. Obsidian
1. **Open folder as vault** → chọn `DylanTran_Work`.
2. **Settings → Community plugins** → bật, rồi cài:

| Plugin | Cấu hình |
|---|---|
| **Dataview** | Bật *Enable JavaScript Queries* |
| **Git** (Vinzent) | *Custom base path* = `Research` · *Auto commit-and-sync interval* = `10` · *Pull on startup* = bật · *Commit message* = `vault backup: {{date}}` |
| **Zotero Integration** | *Note Import Location* = `Research/02_Knowledge-Base/Paper-Notes/Highlights` · bấm *Download* PDF Utility · Import format xem mục 4.5 |
| **Mindmap NextGen** | Mặc định |
| **Canvas Mindmap** | Mặc định |

3. **Settings → Core plugins** → bật **Templates**, thư mục template = `Research/03_Templates`.
4. **Settings → Files and links → Excluded files** → thêm `__pycache__`.

### 3.3. Zotero
1. Cài **Zotero 7** và plugin **Better BibTeX** (Tools → Plugins → kéo file `.xpi`).
2. **Settings → Advanced → Files and Folders → Linked Attachment Base Directory** = thư mục **`Research`**.
   → Zotero lưu đường dẫn PDF *tương đối* so với `Research/`, nên dùng được cho mọi đề tài và trên mọi máy.
3. **Không** đặt thư mục dữ liệu Zotero (`~/Zotero`) trong iCloud/Dropbox/Syncthing.

### 3.4. Máy thứ hai
```bash
mkdir DylanTran_Work && cd DylanTran_Work
gh repo clone Research
```
Mở `DylanTran_Work` bằng Obsidian, cài lại các plugin ở 3.2, đặt Zotero base directory như 3.3.

---

## 4. Quy trình A→Z cho một đề tài mới

Ví dụ: đề tài bài báo về AoI trong V2X.

### A. Tạo đề tài
```bash
python3 Research/_scripts/new_project.py V2X-AoI --type Paper \
  --title-en "Age of Information in V2X Sidelink" \
  --title-vi "Tuổi thông tin trong V2X Sidelink" \
  --supervisor "..." --push
```
→ Tạo `01_Projects/V2X-AoI-Paper/` đủ cấu trúc chuẩn + trang chủ `V2X-AoI-Paper.md`, commit `Add project V2X-AoI-Paper` và push.

### B. Thu thập tài liệu (PDF)
1. Tải PDF về `00_Inbox/`.
2. Đổi tên theo chuẩn `<NN>_<TácGiả>_<Năm>_<TừKhóa>.pdf`.
3. Chuyển vào `01_Projects/V2X-AoI-Paper/Papers/` (có thể chia thư mục con theo nhóm chủ đề, ví dụ `01_Survey/`, `02_Simulation/`).
4. **Sau khi đã đưa vào Zotero thì không đổi tên/di chuyển PDF nữa.**

> Bài đã có trong đề tài khác: **không cần** tải lại PDF. Chỉ cần thêm đề tài mới vào thuộc tính `project` của ghi chú bài đó (bước D).

### C. Đưa vào Zotero
1. Tạo collection trùng tên đề tài: `V2X-AoI-Paper` (có thể chia collection con theo nhóm).
2. Trong Finder, chọn các PDF → **giữ `Cmd + Option`** và kéo vào collection → Zotero tạo *liên kết* (không chép file).
3. Chờ Zotero tự lấy metadata. File nào chỉ hiện biểu tượng PDF đơn lẻ: chuột phải → **Retrieve Metadata for PDF**, không được thì **Create Parent Item…** → dán DOI.
4. Tiêu chuẩn / sách / phần mềm: tạo tay bằng **New Item** (Standard, Book, Software…).

### D. Tạo ghi chú bài báo trong Obsidian
Với mỗi bài (chưa có ghi chú):
1. Tạo ghi chú mới trong `02_Knowledge-Base/Paper-Notes/`, tên `<TácGiả>_<Năm>_<TừKhóa>`.
2. `Cmd+P` → **Templates: Insert template** → `Paper-Review`.
3. Điền Properties: `title`, `authors`, `year`, `venue`, `doi`, `type`, `priority`, `topics`, và **`project: ["[[V2X-AoI-Paper]]"]`**.
4. Ở thân ghi chú, thêm link mở PDF: `[[01_Projects/V2X-AoI-Paper/Papers/<file>.pdf|Mở file]]`.

Bài đã có ghi chú (từ đề tài khác): chỉ thêm đề tài vào `project`, ví dụ
`project: ["[[NR-Sidelink-Mode2-Thesis]]", "[[V2X-AoI-Paper]]"]`.

### E. Nối ghi chú với Zotero (citekey + link mở Zotero)
1. Zotero: **File → Export Library…** → *Better BibTeX* → lưu `DylanTran_Work/zotero.bib`.
2. Chạy:
```bash
python3 Research/_scripts/noi_zotero.py zotero.bib
```
→ Điền `citekey` và `zotero` (link `zotero://select/items/@citekey`) cho mọi ghi chú còn trống. Mục nào không ghép được: chép citekey từ Zotero vào ô `citekey` bằng tay rồi chạy lại.

### F. Literature Matrix của đề tài
1. Chép `01_Projects/NR-Sidelink-Mode2-Thesis/01_Literature-Review/Literature-Matrix.md` sang `01_Projects/V2X-AoI-Paper/01_Literature-Review/`.
2. Trong mỗi khối ```` ```dataview ````, thêm điều kiện lọc theo đề tài:
```
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[V2X-AoI-Paper]])
```
(nếu khối đã có `WHERE`, nối thêm bằng `AND contains(project, [[V2X-AoI-Paper]])`).
3. Ma trận tự cập nhật khi bạn điền Properties của các ghi chú bài báo (`problem`, `method`, `findings`, `limitations`, `baseline`, `ns3`…).

Trang chủ đề tài (`V2X-AoI-Paper.md`) đã có sẵn bảng *tài liệu của đề tài* và *tiến độ đọc*.

### G. Đọc bài & highlight
1. Mở PDF trong Zotero, highlight (có thể thêm comment).
2. Obsidian: `Cmd+P` → **Zotero Integration: Highlights** → chọn bài → highlight được kéo vào `Paper-Notes/Highlights/<citekey>.md`.
3. Mở ghi chú chính của bài, điền Properties phân tích và viết phần thân (7 mục của template).
4. Đổi `status`: `to-read` → `reading` → `reviewed` → `synthesized`.

### H. Mạng tri thức: luận điểm, câu hỏi, giả thuyết
1. **Luận điểm:** tạo ghi chú trong `02_Knowledge-Base/Research-Synthesis/` tên `LDnn - <câu khẳng định>`, chèn template `Luan-diem`, điền nguồn `[[...]]` và `project`.
2. **Câu hỏi / giả thuyết:** trong `Research-Questions/`, template `Cau-hoi-gia-thuyet`. Nên đặt tên có tiền tố đề tài nếu dễ trùng, ví dụ `AoI-Q1`, `AoI-H1`.
3. **Khái niệm:** trong `Concepts/`, template `Khai-niem`.
4. Liên kết bằng `[[...]]` trong câu viết; mỗi liên kết là một cạnh trong Graph view.

### I. Bản đồ / mindmap
- **Graph view:** `Cmd+G`; Settings của graph → *Groups* tô màu theo `path:` (xem 8.4).
- **Canvas (tay):** chuột phải `02_Research-Design/` → **New canvas** → kéo ghi chú vào, kéo cạnh để nối; Canvas Mindmap: chọn thẻ, `Tab` = nút con, `Enter` = nút ngang hàng.
- **Mindmap NextGen:** viết dàn ý (`#` gốc, `##` nhánh, danh sách lồng nhau với `[[link]]`) → `Cmd+P` → *Mindmap NextGen: open preview*.

### J. Thực nghiệm (`03_Experiments/`)
- `configurations/`: mỗi kịch bản một file cấu hình, ví dụ `K1_deltaV60.yaml`.
- `raw-data/`: kết quả thô theo `<kịch-bản>_seed<NNN>/` — **không sửa tay**.
- `processed-data/`, `figures/`: luôn tạo lại được bằng script trong `scripts/`.
- `experiment-logs/`: mỗi lần chạy ghi lại commit, phiên bản phần mềm (ns-3/5G-LENA…), cấu hình, seed, thời điểm, cách xử lý dữ liệu.
- Dữ liệu mô phỏng rất lớn: cân nhắc không đưa lên Git (thêm vào `.gitignore`) hoặc dùng Git LFS.

### K. Kết thúc đề tài
- Bản nộp: chép vào `06_Deliverables/` (không sửa nữa).
- Trang chủ đề tài: đổi `status: "done"`.
- Commit: `git commit -m "Finalize project V2X-AoI-Paper"`.

---

## 5. Danh sách script

Tất cả nằm trong `Research/_scripts/`, chạy ở `DylanTran_Work/`.

| Script | Chức năng | Phạm vi | Lệnh |
|---|---|---|---|
| `new_project.py` | Tạo/hoàn thiện đề tài theo chuẩn, commit & push | **Mọi đề tài** | `python3 Research/_scripts/new_project.py <Topic> --type <Type> --title-en "..." --push` |
| `noi_zotero.py` | Điền `citekey` + link `zotero` cho ghi chú từ file `.bib` | **Mọi đề tài** | `python3 Research/_scripts/noi_zotero.py zotero.bib` |
| `tai_tai_lieu.py` | Tự tải PDF truy cập mở theo danh sách DOI, đặt tên & xếp nhóm | NR-Sidelink-Mode2-Thesis (danh sách 41 tài liệu viết trong file) | `python3 Research/_scripts/tai_tai_lieu.py --email <email>` |
| `kiem_tra_tai_lieu.py` | Kiểm tra đã đủ PDF, đúng tên, đúng thư mục, file lỗi | NR-Sidelink-Mode2-Thesis | `python3 Research/_scripts/kiem_tra_tai_lieu.py` |
| `tao_ma_tran.py` | Tạo 41 ghi chú bài báo, khái niệm, Literature-Matrix, xuất CSV | NR-Sidelink-Mode2-Thesis | `python3 Research/_scripts/tao_ma_tran.py` · chỉ xuất CSV: `--csv` |
| `tao_tri_thuc.py` | Tạo luận điểm LD01–LD20, khái niệm, Q/H, ND1–4, Bản đồ đề tài từ đề cương | NR-Sidelink-Mode2-Thesis | `python3 Research/_scripts/tao_tri_thuc.py` |
| `tao_canvas.py` | Canvas liên kết dạng cột (`Ban-do-lien-ket.canvas`) | NR-Sidelink-Mode2-Thesis | `python3 Research/_scripts/tao_canvas.py` |
| `tao_mindmap.py` | Mindmap `.md` (NextGen) + `.canvas`; dựng lại canvas từ `.md` | NR-Sidelink-Mode2-Thesis | Lần đầu: `python3 Research/_scripts/tao_mindmap.py` · sau khi sửa `.md`: `--from-md` |
| `chia_theo_de_tai.py` | Di chuyển PDF từ Inbox vào đề tài, sửa link, gắn `project` (đã chạy, dùng một lần) | NR-Sidelink-Mode2-Thesis | `python3 Research/_scripts/chia_theo_de_tai.py move` → `--apply` |

**Lưu ý quan trọng:**
- Các script ghi "NR-Sidelink-Mode2-Thesis" chứa dữ liệu riêng của đề tài này (danh sách tài liệu, luận điểm từ đề cương). Với đề tài mới, làm thủ công trong Obsidian theo mục 4 — hoặc sao chép script, sửa danh sách dữ liệu ở đầu file.
- Các script **không ghi đè** ghi chú đã có, trừ: `tao_canvas.py`, `tao_mindmap.py` (ghi đè canvas/mindmap — nhân bản trước nếu đã tự sắp xếp), `tao_ma_tran.py --csv` (ghi đè CSV). Sau khi đã tự sửa `Mindmap-de-tai.md`, **chỉ** chạy `tao_mindmap.py --from-md`.
- `tao_canvas.py` và `tao_mindmap.py` cần `tao_tri_thuc.py` ở cùng thư mục.

---

## 6. Làm việc hằng ngày & hằng tuần

**Hằng ngày**
1. Mở Obsidian → plugin Git tự pull bản mới.
2. Đọc bài (Zotero) → highlight → import highlight → điền ghi chú, Properties.
3. Ý mới → tạo luận điểm / khái niệm, nối bằng `[[...]]`.
4. Plugin Git tự commit & push mỗi 10 phút.

**Hằng tuần (20–30 phút)**
- [ ] Dọn `00_Inbox/`: đổi tên, chuyển PDF vào `Papers/` của đề tài, đưa vào Zotero.
- [ ] Chạy `noi_zotero.py` cho bài mới.
- [ ] Xem trang chủ đề tài (tiến độ đọc) và Literature-Matrix: bảng *Ưu tiên cao chưa đọc*, *Đã đọc nhưng chưa phân tích xong*.
- [ ] Bản đồ đề tài: *Luận điểm chưa đối chiếu* (`verified: false`).
- [ ] `git status` trong `Research/` → sạch.

---

## 7. Git

```bash
cd Research
git status                                  # xem thay đổi
git add -A
git commit -m "Update literature matrix"    # tiếng Anh, thể mệnh lệnh
git push
git log --oneline -10                       # lịch sử gần đây
```

- `.gitignore` của `Research/` bỏ qua: `.DS_Store`, `__pycache__/`, `*.tmp`. PDF **có** được đưa lên.
- GitHub chặn file > 100 MB; kiểm tra trước: `find . -type f -size +50M`.
- Commit lỡ tiếng Việt, **chưa push**: `git commit --amend -m "<English message>"`. Đã push: để nguyên.

Mẫu commit message:

| Việc | Message |
|---|---|
| Tạo đề tài | `Add project <Name>` |
| Thêm PDF | `Add papers for <Name>` |
| Ghi chú bài | `Add notes for <Author> <Year>` |
| Ma trận | `Update literature matrix for <Name>` |
| Luận điểm | `Add claim LDnn` / `Verify claims LD07, LD09` |
| Thực nghiệm | `Add K1 deltaV60 results (seeds 1-30)` |
| Script | `Fix path handling in kiem_tra_tai_lieu.py` |

---

## 8. Phụ lục

### 8.1. Thuộc tính chuẩn của ghi chú bài báo

| Thuộc tính | Giá trị | Ghi chú |
|---|---|---|
| `type` | `paper` `survey` `standard` `book` `code` `policy` | |
| `project` | `["[[<Topic>-<Type>]]", ...]` | một bài có thể thuộc nhiều đề tài |
| `status` | `to-read` → `reading` → `reviewed` → `synthesized` | chỉ một giá trị |
| `priority` | `high` `medium` `low` `cite-only` | |
| `topics` | `["[[SB-SPS]]", "[[AoI]]"]` | liên kết khái niệm |
| `citekey`, `zotero` | do `noi_zotero.py` điền | |
| `problem` `method` `mode` `params` `ue_info` `mobility` `baseline` `metrics` `findings` `limitations` `ns3` | mỗi ô một câu ngắn | = cột của ma trận |
| `supports` / `contradicts` | `["[[H1]]"]` | bài ủng hộ / thách thức giả thuyết |
| `related` | `["[[<ghi chú bài khác>]]"]` | nối bài kế thừa nhau |

### 8.2. Template (đặt trong `Research/03_Templates/`)

**`Paper-Review.md`** — thêm dòng `project` nếu template hiện tại chưa có:
```yaml
---
type: "paper"
project: []
status: "to-read"
priority: "medium"
title: ""
authors: ""
year:
venue: ""
doi: ""
citekey: ""
zotero: ""
topics: []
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
---
```

**`Luan-diem.md`**
```markdown
---
type: claim
project: []
verified: false
---
# {{title}}

> Phát biểu:

- **Nguồn:** [[ ]]
- **Dẫn tới:** [[ ]]
- **Khái niệm:** [[ ]]

## Kiểm tra khi đọc bài gốc
- [ ] Đối chiếu bài gốc — trang/mục:
```

**`Cau-hoi-gia-thuyet.md`**
```markdown
---
type: hypothesis
project: []
---
# {{title}}

**Phát biểu:**

- **Thuộc câu hỏi:** [[ ]]
- **Xuất phát từ luận điểm:** [[ ]]
- **Cách kiểm chứng:**
- **Kết luận:**
```

**`Khai-niem.md`**
```markdown
---
type: concept
---
# {{title}}

Định nghĩa:

- **Nguồn:** [[ ]]
- **Liên quan:** [[ ]]
```

### 8.3. Truy vấn Dataview mẫu
**Lưu ý:** đường dẫn trong truy vấn luôn bắt đầu bằng `Research/` vì vault là `DylanTran_Work`.

Tài liệu ưu tiên cao chưa đọc của một đề tài:
````markdown
```dataview
TABLE WITHOUT ID file.link AS "Tài liệu", year AS "Năm"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE contains(project, [[V2X-AoI-Paper]]) AND priority = "high" AND status = "to-read"
SORT year DESC
```
````

Bài dùng chung cho nhiều đề tài:
````markdown
```dataview
TABLE WITHOUT ID file.link AS "Tài liệu", project AS "Đề tài"
FROM "Research/02_Knowledge-Base/Paper-Notes"
WHERE length(project) > 1
```
````

Luận điểm dẫn tới một câu hỏi:
````markdown
```dataview
LIST FROM "Research/02_Knowledge-Base/Research-Synthesis"
WHERE contains(file.outlinks, [[Q1]])
```
````

### 8.4. Nhóm màu Graph view
| Query | Màu |
|---|---|
| `path:Research/02_Knowledge-Base/Paper-Notes` | xanh lá |
| `path:Research/02_Knowledge-Base/Research-Synthesis` | trắng |
| `path:Research/02_Knowledge-Base/Concepts` | xanh dương |
| `path:Research/02_Knowledge-Base/Research-Questions` | đỏ |
| `path:Research/01_Projects` | vàng |

Filter: `-path:00_Inbox -path:03_Templates -path:Highlights`, tắt *Attachments*.

---

## 9. Xử lý sự cố

| Hiện tượng | Nguyên nhân / cách xử lý |
|---|---|
| Bảng Dataview trống | Đường dẫn trong `FROM` phải bắt đầu bằng `Research/`; kiểm tra Dataview đã bật; bảng dùng `dataviewjs` cần bật *Enable JavaScript Queries* |
| Zotero không mở được PDF | Base directory chưa đúng (phải là `Research`), hoặc PDF đã bị đổi tên/di chuyển; chạy `kiem_tra_tai_lieu.py` |
| Link "Mở file" trong ghi chú hỏng | PDF bị di chuyển ngoài Obsidian; di chuyển file **trong Obsidian** để link tự cập nhật |
| `git push` lỗi xác thực | `gh auth login` lại |
| `git push` bị từ chối vì file lớn | File > 100 MB: bỏ khỏi commit (`git rm --cached <file>`), thêm vào `.gitignore` |
| Plugin Git không thấy thay đổi | *Custom base path* phải là `Research`; khởi động lại Obsidian |
| Xuất hiện `__pycache__` | Do Python tạo; an toàn để xóa; đã nằm trong `.gitignore` |
| Script báo "Không thấy Research/" | Chạy script ở `DylanTran_Work/`, không phải trong `Research/` |
| Mindmap NextGen hiện ô `markmap` lỗi trong Properties | Bình thường (Obsidian không biết kiểu object); không sửa ô này trong Properties |
