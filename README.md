# Research — Luận văn thạc sĩ: NR Sidelink Mode 2

Vault Obsidian cho luận văn *Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2*.

**Mở chính thư mục này (`Research/`) bằng Obsidian** (Open folder as vault). Cài plugin cộng đồng **Dataview** và **Tasks**. Thư mục template đã được đặt sẵn là `03_Templates` (`.obsidian/templates.json`).

Bắt đầu tại **`Dashboard.md`** → [[Roadmap]].

## Cấu trúc
```
Research/
├── Dashboard.md                  việc chưa xong, khái niệm chưa hiểu, bài kiểm tra, tài liệu chưa đọc
├── 00_Inbox/                     PDF mới tải, chưa phân loại (PDF không lên repo)
├── 01_Projects/
│   └── NR-Sidelink-Mode2-Thesis/
│       ├── NR-Sidelink-Mode2-Thesis.md   trang chủ đề tài
│       ├── 00_Management/
│       │   ├── Roadmap.md                mốc chính + kế hoạch nền tảng 12 tuần, ghép với ND1–ND4
│       │   ├── Weekly-Plans/            Week 01 … Week 12: đọc gì, đầu ra, câu tự kiểm tra
│       │   └── meeting-notes/            buổi gặp thầy (chuẩn bị + biên bản)
│       ├── 01_Literature-Review/         ma trận tài liệu, đối chiếu số tài liệu đề cương ↔ thư viện
│       ├── 02_Research-Design/           bản đồ đề tài, ND1–ND4, mindmap, canvas
│       ├── 03_Experiments/               cấu hình, script, dữ liệu, hình, nhật ký chạy
│       ├── 04_Writing/ · 05_Presentations/ · 06_Deliverables/
│       └── Papers/
├── 02_Knowledge-Base/            tri thức dùng chung
│   ├── Paper-Notes/              41 tài liệu (bài báo, chuẩn); `ref` = số thư viện, `ref_dc` = số đề cương
│   ├── Book-Notes/               sách (Dahlman, Wan Lei), white paper R&S
│   │   └── Chapters/             ghi chú theo chương sách dùng trong kế hoạch tuần
│   ├── Foundations/              khái niệm nền (OFDM, slot, PC5, SCI…), viết bằng lời của mình
│   ├── Concepts/                 khái niệm của đề tài (p, bộ đếm, AoI, độ mới…)
│   ├── Methodologies/            phương pháp đánh giá
│   ├── Research-Questions/       Q1, Q2, H1, H2
│   ├── Research-Synthesis/       luận điểm LD01–LD20
│   └── Self-Tests/               bài kiểm tra tự chấm (đáp án gập trong callout)
├── 03_Templates/                 Concept, Source, Week, Self-Test, Paper-Review, Book-Review, Zotero-Highlights
└── _scripts/                     script Python, chạy từ thư mục Research/
```

## Quy trình mỗi tuần
1. Mở ghi chú tuần ở `Weekly-Plans/`, làm theo mục **Đọc**.
2. Đọc theo bốn tầng: **bản đồ** (sách, white paper) → **học thuật** (Garcia [2], Ali [1]) → **chuẩn gốc** → **mã 5G-LENA**.
3. Với mỗi khái niệm mới: viết định nghĩa bằng lời của mình, đổi tag `chua-xong` → `da-hieu`.
4. Với mỗi tài liệu: điền `findings`/`limitations`, đổi `status` theo thứ tự `to-read` → `reading` → `reviewed`.
5. Nếu có bài kiểm tra trong `Self-Tests/` thì làm, ghi `diem_gan_nhat`.
6. Cuối tuần: điền mục **Nhìn lại tuần**; câu hỏi cho thầy chuyển sang ghi chú buổi gặp tiếp theo.

## Quy ước
- Tên khái niệm luận văn dùng dạng không dấu (`Resource-Keep-Probability-p`) và có `aliases` tiếng Việt có dấu. Liên kết viết dạng `[[Resource-Keep-Probability-p|Xác suất giữ tài nguyên p]]`.
- Khi viết đề cương, luận văn, slide: dùng số tài liệu trong đề cương (`ref_dc`). Xem `01_Literature-Review/Reference-Number-Crosswalk.md`.
- Commit message: tiếng Anh, thể mệnh lệnh (ví dụ "Add week 13 plan", "Update literature matrix").

## Script (`_scripts/`)
Đường dẫn được tính theo vị trí của script, nên chạy được từ bất kỳ đâu. Ví dụ: `python3 _scripts/make_canvas.py`.

| Script | Việc |
|---|---|
| `make_knowledge.py` | Dựng luận điểm, khái niệm, Q/H, ND từ dữ liệu đề cương; **không ghi đè** ghi chú đã có |
| `make_canvas.py` · `make_mindmap.py` | Vẽ lại canvas liên kết và mindmap đề tài |
| `make_matrix.py` | Ma trận tài liệu |
| `download_papers.py` · `check_papers.py` | Tải PDF, kiểm tra thư viện và 5G-LENA |
| `import_zotero.py` | Nối ghi chú với Zotero qua file .bib |
| `renumber_refs.py` | Đánh số lại tài liệu |
| `new_project.py` · `split_by_project.py` | Tạo đề tài mới theo chuẩn trong `01_Projects/README.md` |
