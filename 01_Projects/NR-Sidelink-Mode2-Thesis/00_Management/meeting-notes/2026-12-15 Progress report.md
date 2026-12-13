---
type: meeting
date: 2026-12-15
with: "PGS.TS. Phạm Thanh Giang"
project: ["[[NR-Sidelink-Mode2-Thesis]]"]
tuan: 2
---
# Báo cáo tiến độ — sáng thứ Ba 15/12/2026

## Chuẩn bị (thứ Hai 14/12)
- [ ] Sáng: [[RS_WP_5G-NR-V2X_Stuhlfauth|WP R&S]] 2.3.1–2.3.3 và 2.4.1, rồi làm [[Self-Test - WP RS 2.3.1-2.3.3]]
- [ ] Chiều: WP 2.4.2, 2.4.4–2.4.5 (kênh, slot, resource pool)
- [ ] Tối: WP 2.4.6 phần Mode 2 (tr. 59–64) và Figure 59 (tr. 89)
- [ ] Đọc lướt [[01_Ali_2021_NR-V2X-Mode2-Overview|Ali [1]]] phần mô hình và kết quả về xác suất giữ; **chọn một hình để tái hiện**
- [ ] Đọc [[03_3GPP_2021_TS38321-v16.6.0|TS 38.321]] §5.22.1.1: bộ đếm, p, các điều kiện tái lựa chọn
- [ ] Làm slide theo khung bên dưới, lưu vào `05_Presentations/`

## Khung trình bày (6–8 slide)
1. **Bài toán:** Mode 2, SPS, [[Resource-Keep-Probability-p|p]] cố định, trong khi tập láng giềng thay đổi theo di động.
2. **Nền tảng PC5 và sidelink:**
   - PC5 là giao diện logic, sidelink là phần vô tuyến của nó.
   - Một tài nguyên Mode 2 là một ô (slot × subchannel) trong resource pool.
   - Bản tin CAM broadcast đi STCH → SL-SCH → PSSCH.
3. **Cơ chế:** cảm nhận → chọn → [[Reselection-Counter|bộ đếm]] → giữ/tái chọn (Hình 1 trong đề cương), kèm số mục chuẩn.
4. **Vì sao di động gây vấn đề:**
   - Broadcast không có HARQ, nên UE phát không biết mình đang bị xung đột.
   - Ví dụ số: ở 120 km/h, xe đi khoảng 37 m trong một cửa sổ cảm nhận 1,1 s.
5. **Khoảng trống:** chuẩn đã có ngưỡng tốc độ cho tham số truyền (WP tr. 60, 89) nhưng không có cho p. Kèm Bảng 1 của đề cương.
6. **Chỉ tiêu:** [[Fresh-Info-Ratio]] (dựa trên [[AoI]]), cùng PRR/PIR để giải thích. Phân biệt với keep-alive của unicast → [[Contact-Maintenance]].
7. **Kế hoạch:** [[Roadmap]], hình nào trong [1] sẽ được tái hiện; tình trạng cài ns-3/5G-LENA.
8. **Xin ý kiến thầy** (xem mục dưới).

## Câu hỏi dự kiến từ thầy
- p được phép nhận những giá trị nào theo TS 38.331? Một tài nguyên được giữ trung bình bao lâu?
- Vì sao không dùng PRR làm chỉ tiêu chính?
- Đề tài khác [[18_Rolich_2024_AoI-Congestion-Control|Rolich (đề cương [16])]] và [[17_Dayal_2023_Adaptive-RRI|Dayal [17]]] ở đâu?
- Tái hiện kết quả của [1] không khớp thì xử lý thế nào? → [[Model-Validation]]
- PC5 và sidelink khác nhau thế nào? Một "tài nguyên" Mode 2 được xác định bởi những gì?

## Xin ý kiến thầy
- [ ] **Tiến độ ND2:** đề cương đặt mốc kiểm chứng mô hình (tái hiện [1]) trước 28/02/2027. Kế hoạch nền tảng cũ để ns-3 ở tuần 5–7. [[Roadmap]] đã kéo việc này lên sớm hơn; xin thầy xác nhận thứ tự ưu tiên.
- [ ] Chọn ngưỡng độ mới thế nào? Chốt trước khi đánh giá chính thức → [[Freshness-Threshold]]
- [ ] Có đưa kịch bản vận tốc thay đổi vào ngay từ đầu, hay làm vận tốc ổn định trước? → [[Mobility-Scenarios]]
- [ ] Số thứ tự tài liệu: vault dùng danh sách 41 tài liệu, còn đề cương 20/11 dùng 27. Khi báo cáo, dùng số của đề cương → [[Reference-Number-Crosswalk]].

## Biên bản (điền sau buổi gặp)
- **Thầy góp ý:**
- **Quyết định:**
- **Việc cần làm:**
  - [ ] 
