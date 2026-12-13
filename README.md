# Research — Luận văn thạc sĩ: NR Sidelink Mode 2

Vault Obsidian cho luận văn *Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2*.

**Mở chính thư mục này (`Research/`) bằng Obsidian** (Open folder as vault). Cài plugin cộng đồng **Dataview** và **Tasks**. Thư mục template đã được đặt sẵn là `03_Templates` (`.obsidian/templates.json`).

Bắt đầu tại **`Bảng điều khiển.md`** → [[Lộ trình]].

## Cấu trúc
```
Research/
├── Bảng điều khiển.md            việc chưa xong, khái niệm chưa hiểu, bài kiểm tra, tài liệu chưa đọc
├── 00_Inbox/                     PDF mới tải, chưa phân loại (PDF không lên repo)
├── 01_Projects/
│   └── NR-Sidelink-Mode2-Thesis/
│       ├── NR-Sidelink-Mode2-Thesis.md   trang chủ đề tài
│       ├── 00_Management/
│       │   ├── Lộ trình.md               mốc chính + kế hoạch nền tảng 12 tuần, ghép với ND1–ND4
│       │   ├── Ke-hoach-tuan/            Tuần 01 … Tuần 12: đọc gì, đầu ra, câu tự kiểm tra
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
├── 03_Templates/                 Khái niệm, Nguồn, Tuần, Kiểm tra, Paper-Review, Book-Review, Zotero-Highlights
└── _scripts/                     script Python, chạy từ thư mục Research/
```

## Quy trình mỗi tuần
1. Mở ghi chú tuần ở `Ke-hoach-tuan/`, làm theo mục **Đọc**.
2. Đọc theo bốn tầng: **bản đồ** (sách, white paper) → **học thuật** (Garcia [2], Ali [1]) → **chuẩn gốc** → **mã 5G-LENA**.
3. Với mỗi khái niệm mới: viết định nghĩa bằng lời của mình, đổi tag `chua-xong` → `da-hieu`.
4. Với mỗi tài liệu: điền `findings`/`limitations`, đổi `status` theo thứ tự `to-read` → `reading` → `reviewed`.
5. Nếu có bài kiểm tra trong `Self-Tests/` thì làm, ghi `diem_gan_nhat`.
6. Cuối tuần: điền mục **Nhìn lại tuần**; câu hỏi cho thầy chuyển sang ghi chú buổi gặp tiếp theo.

## Quy ước
- Tên khái niệm luận văn dùng dạng không dấu (`Xac-suat-giu-p`) và có `aliases` tiếng Việt có dấu. Liên kết viết dạng `[[Xac-suat-giu-p|Xác suất giữ tài nguyên p]]`.
- Khi viết đề cương, luận văn, slide: dùng số tài liệu trong đề cương (`ref_dc`). Xem `01_Literature-Review/Đối chiếu số tài liệu.md`.
- Commit message: tiếng Anh, thể mệnh lệnh (ví dụ "Add week 13 plan", "Update literature matrix").

## Script (`_scripts/`)
Đường dẫn được tính theo vị trí của script, nên chạy được từ bất kỳ đâu. Ví dụ: `python3 _scripts/tao_canvas.py`.

| Script | Việc |
|---|---|
| `tao_tri_thuc.py` | Dựng luận điểm, khái niệm, Q/H, ND từ dữ liệu đề cương; **không ghi đè** ghi chú đã có |
| `tao_canvas.py` · `tao_mindmap.py` | Vẽ lại canvas liên kết và mindmap đề tài |
| `tao_ma_tran.py` | Ma trận tài liệu |
| `tai_tai_lieu.py` · `kiem_tra.py` | Tải PDF, kiểm tra thư viện và 5G-LENA |
| `noi_zotero.py` | Nối ghi chú với Zotero qua file .bib |
| `renumber_refs.py` | Đánh số lại tài liệu |
| `new_project.py` · `chia_theo_de_tai.py` | Tạo đề tài mới theo chuẩn trong `01_Projects/README.md` |
