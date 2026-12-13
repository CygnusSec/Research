---
type: whitepaper
title: "5G NR-V2X for enhanced automotive communications — Technology deep dive into architecture, protocols and physical layer aspects"
authors: "Reiner Stuhlfauth (Rohde & Schwarz)"
version: "01.00"
docno: "3683.7025.52"
status: reading
priority: high
project: ["[[NR-Sidelink-Mode2-Thesis]]"]
aliases: ["White paper R&S", "WP R&S"]
tags: [nguon]
---
# White paper R&S — 5G NR-V2X (Stuhlfauth)

> Tài liệu tổng quan của hãng thiết bị đo, dài khoảng 100 trang, bám theo Rel-16. **Dùng làm bản đồ**, không dùng làm nguồn trích dẫn chính. Mọi chi tiết của cơ chế giữ/tái chọn tài nguyên phải đối chiếu với [[03_3GPP_2021_TS38321-v16.6.0|TS 38.321]], [[04_3GPP_2021_TS38214-v16.6.0|TS 38.214]] và [[05_3GPP_2021_TS38331-v16.6.0|TS 38.331]].
> PDF giữ trên máy, không đưa lên repo (xem `.gitignore`).

## Kế hoạch đọc theo mức liên quan với đề tài

| Mục | Trang | Liên quan | Đọc khi | Trạng thái |
|---|---|---|---|---|
| 2.1 Tổng quan NR-V2X | 6–9 | Trung bình | [[Week 02]] | ⬜ |
| 2.3.1–2.3.3 PC5, chồng giao thức, kênh | 12–18 | Trung bình | [[Week 02]] · [[Self-Test - WP RS 2.3.1-2.3.3\|bài kiểm tra]] | ⬜ |
| 2.3.4 QoS (PQI, PDB, MCR) | 18–19 | **Cao** | [[Week 02]] | ⬜ |
| 2.3.5 Ủy quyền, Mode 2 không cần USIM | 19 | Trung bình | [[Week 02]] | ⬜ |
| 2.3.7 Broadcast (không có HARQ) | 22–23 | **Cao** | [[Week 02]] | ⬜ |
| 2.3.8 Keep-alive, RLF (unicast) | 27–30 | Để phân biệt thuật ngữ | khi viết chương 1 | ⬜ |
| 2.4.1 Numerology, lưới tài nguyên, BWP | 30–33 | **Cao** | [[Week 02]] (sáng thứ Hai 14/12) | ⬜ |
| 2.4.2 PSCCH, PSSCH, PSFCH, PSBCH | 33–37 | **Cao** | [[Week 02]] (chiều thứ Hai 14/12) | ⬜ |
| 2.4.4 Cấu trúc slot | 42–45 | **Cao** | [[Week 02]] (chiều thứ Hai 14/12) | ⬜ |
| 2.4.5 SL BWP, resource pool, subchannel | 45–52 | **Cao** | [[Week 02]] (chiều thứ Hai 14/12) | ⬜ |
| 2.4.6 Lập lịch, **phần Mode 2** | 59–63 | **Rất cao** | [[Week 02]] (tối thứ Hai 14/12), đọc lại ở [[Week 08]] | ⬜ |
| SCI format 1-A | 64 | **Rất cao** | [[Week 08]] | ⬜ |
| 2.5 Đồng bộ ngoài vùng phủ | 66–71 | Thấp | khi cần | ⬜ |
| 2.7.3 Đo CBR | 84–86 | Trung bình | [[Week 09]] | ⬜ |
| 2.7.6 Cấu hình UE tự chọn (`SL ProbResourceKeep`, Figure 59) | 88–89 | **Rất cao** | [[Week 09]] | ⬜ |
| Mode 1, 2.6 bảo mật, 2.7.2 PC5-RRC | — | Bỏ qua | — | — |

## Ý cần giữ cho luận văn
- **Broadcast không có HARQ** (Figure 10, tr. 23): bên phát không biết mình đang bị xung đột. Đây là động lực cho [[Resource-Keep-Probability-p]].
- **PQI** quy định priority và PDB (Figure 8, tr. 19). Priority quyết định ngưỡng RSRP khi cảm nhận; PDB giới hạn cửa sổ chọn → [[Sensing-Exclusion]].
- **Trang 60:** timer tái lựa chọn hết hạn thì UE quyết định giữ hay tái chọn theo một xác suất cấu hình được → [[Reselection-Counter]].
- **Trang 60 và 89:** `SL-PSSCH-TxConfigList` có **ngưỡng tốc độ tuyệt đối** để chọn bộ tham số truyền (MCS, số subchannel, số lần phát lại). Chuẩn đã có thích nghi theo vận tốc cho tham số truyền, nhưng **không có cho p**. Lập luận này dùng cho [[LD09 - GAP - time-varying relative speed|LD09]] và [[LD12 - UE-side p adaptation is not standardized|LD12]].
- **Mục 2.3.8 phải phân biệt với [[Contact-Maintenance]]:** "link maintenance" ở đó là keep-alive của unicast, không phải độ mới thông tin.

## Chỗ cần đối chiếu lại với chuẩn (đã thấy lỗi hoặc giản lược)
- [ ] Tr. 13: "TS 23.283", nhiều khả năng là TS 23.287.
- [ ] Tr. 34: SCI "format 0_1/0_2"; tên đúng ở Rel-16 là 1-A và 2-A/2-B (chính tài liệu ghi đúng ở tr. 64).
- [ ] Tr. 62: ngưỡng "20 %" và mức tăng 3 dB. Ở Rel-16, tỷ lệ X% được cấu hình theo priority (`sl-TxPercentageList`) → đối chiếu TS 38.214 §8.1.4.
- [ ] Tr. 62: cách gọi "CSMA/CD" và "chọn ngẫu nhiên" là giản lược; thủ tục thật gồm loại trừ, re-evaluation, pre-emption.
- [ ] Tài liệu **không** có công thức bộ đếm tái lựa chọn và tập giá trị của `sl-ProbResourceKeep` → TS 38.321 §5.22.1.1, TS 38.331.
- [ ] Tr. 31 nói số slot "ranges from 1 to 8"; đây là số slot trong **1 ms** (subframe), không phải trong một frame.

## Bài kiểm tra
- [[Self-Test - WP RS 2.3.1-2.3.3]]

## Ghi chú theo mục (lời của mình)
### 2.3 PC5 và giao thức
- 

### 2.4.1 Lớp vật lý chung
- 

### 2.4.2–2.4.5 Kênh, slot, resource pool
- 

### 2.4.6 Mode 2
- 
