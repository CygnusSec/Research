---
type: roadmap
project: ["[[NR-Sidelink-Mode2-Thesis]]"]
updated: 2026-12-13
---
# Lộ trình luận văn: từ nền tảng đến bảo vệ

> [!info] Vì sao có ghi chú này
> Kế hoạch nền tảng 12 tuần (07/12/2026 – 28/02/2027) và kế hoạch trong đề cương (ND1–ND4, bắt đầu 01/01/2027) **chồng lên nhau** từ [[Week 04]]. Ghi chú này ghép hai kế hoạch thành một. Ngày 13/12, các việc cần cho [[ND2]] (ns-3, bài Ali [1]) đã được kéo lên sớm hơn, vì đề cương đặt mốc kiểm chứng mô hình trước 28/02/2027.

## Mốc chính
| Ngày | Mốc | Ghi chú |
|---|---|---|
| 15/12/2026 | Báo cáo tiến độ lần 1 | [[2026-12-15 Progress report]] |
| 01/01/2027 | Bắt đầu [[ND1]] và [[ND2]] | Giai đoạn nền tảng vẫn chạy song song đến hết [[Week 12]] |
| 15/02/2027 | Kết thúc [[ND1]]: bản nháp tổng quan và cơ sở lý thuyết | Rơi đúng sau Tết; xin thầy lùi đến 19/02 nếu cần |
| 28/02/2027 | Kết thúc [[ND2]]: mô hình đã kiểm chứng, bộ đo, ngưỡng độ mới đã chốt | **Mốc chặt nhất**, xem phần rủi ro |
| 01/03 – 15/04/2027 | [[ND3]]: khảo sát và đánh giá tính khả thi | |
| 16/04 – 31/05/2027 | [[ND4]]: đánh giá và định hướng cải tiến | |
| 01/05 – 30/06/2027 | Hoàn thiện luận văn, bản thảo bài báo, chuẩn bị bảo vệ | |

## Giai đoạn nền tảng theo tuần (đã điều chỉnh 13/12)
| Tuần | Thời gian | Đọc chính | Công cụ / mô phỏng | Phục vụ |
|---|---|---|---|---|
| [[Week 01]] | 07–13/12 | Dahlman 1–2, 5; Wan Lei 1 | Ubuntu/WSL2, Obsidian | nền |
| [[Week 02]] | 14–20/12 | **WP R&S: PC5, sidelink, Mode 2** (cho báo cáo 15/12); Dahlman 4 | Git | nền, báo cáo |
| [[Week 03]] | 21–27/12 | Dahlman 7; Wan Lei 3 | **Cài ns-3 + 5G-LENA** *(kéo từ tuần 5)* | ND2 |
| [[Week 04]] | 28/12–03/01 | Dahlman 6; Wan Lei 4; **Ali [1] lượt 1** | Build ns-3 + 5G-LENA | ND1, ND2 |
| [[Week 05]] | 04–10/01 | Dahlman 10, 9; **Ali [1] lượt 2, chọn hình tái hiện** | Chạy ví dụ V2X có sẵn *(kéo từ tuần 7)* | ND2 |
| [[Week 06]] | 11–17/01 | Dahlman 14, 13 | Đối chiếu cấu hình Ali ↔ ví dụ 5G-LENA → `03_Experiments/configurations/` | ND2 |
| [[Week 07]] | 18–24/01 | Dahlman 23; WP 2.4.2–2.4.5; Garcia [2] phần sidelink | Chạy cấu hình gần với Ali (1 seed) | ND1, ND2 |
| [[Week 08]] | 25–31/01 | Dahlman 23; Wan Lei 8; WP 2.4.6 + SCI 1-A; Kaul [24], Bezmenov [14] | Viết bộ đo AoI / tỷ lệ thông tin đủ mới (bản đầu) | ND1, ND2 |
| [[Week 09]] | 01–07/02 | TS 38.321 §5.22.1; WP 2.7.6 | Đối chiếu TS 38.321 ↔ mã MAC sidelink của 5G-LENA | ND1, ND2 |
| [[Week 10]] | 08–14/02 | Nghỉ Tết | — | — |
| [[Week 11]] | 15–21/02 | TS 38.214 §8.1.4; TS 38.331 `SL-UE-SelectedConfigRP` | Chạy tái hiện nhiều seed; **chốt bản nháp ND1** | ND1, ND2 |
| [[Week 12]] | 22–28/02 | — | So sánh với Ali; mô hình Python đơn giản; **chốt ngưỡng độ mới** | ND2 |

## Cách đọc một tài liệu (áp dụng cho mọi tuần)
1. **Bản đồ:** sách (Dahlman, Wan Lei) và [[RS_WP_5G-NR-V2X_Stuhlfauth|WP R&S]], để biết khái niệm nằm ở đâu.
2. **Học thuật:** [[02_Garcia_2021_Tutorial-5G-NR-V2X|Garcia [2]]], [[01_Ali_2021_NR-V2X-Mode2-Overview|Ali [1]]], để có mô tả chính xác và cấu hình đánh giá.
3. **Chuẩn gốc:** chỉ đọc các mục đề cương đã ghi (TS 38.321 §5.22.1, TS 38.214 §8.1.4, TS 38.331 `SL-UE-SelectedConfig`, TR 37.885). Mọi con số đưa vào luận văn phải lấy từ đây.
4. **Mã nguồn:** ánh xạ mỗi khái niệm sang hàm hoặc biến trong 5G-LENA.

Sau mỗi tài liệu:
- Cập nhật khái niệm (tag `chua-xong` → `da-hieu`).
- Điền `findings` / `limitations` trong ghi chú tài liệu.
- Đổi `verified: true` cho các luận điểm đã đối chiếu với bài gốc.
- Nếu có bài kiểm tra trong `02_Knowledge-Base/Self-Tests/`, làm bài đó.

## Rủi ro và việc cần hỏi thầy
- [ ] **ND2 rất chặt.** Đến 28/02 phải có cả ba thứ: tái hiện [1], bộ đo độ mới, kịch bản vận tốc thay đổi. Kế hoạch nền tảng vẫn chiếm khoảng nửa thời gian đến hết tháng 2. Phương án: ưu tiên tái hiện [1] và bộ đo; kịch bản vận tốc thay đổi có thể sang tuần đầu của ND3.
- [ ] Tết (08–14/02) trùng sát mốc ND1 (15/02).
- [ ] Số thứ tự tài liệu trong vault (41) khác đề cương (27) → [[Reference-Number-Crosswalk]].

## Hướng nghiên cứu (tóm tắt)
Xem [[Project-Map]]. Theo đề cương 20/11/2026, đề tài **khảo sát** ảnh hưởng của di động lên cơ chế giữ tài nguyên ([[Q1]]), rồi **đánh giá tính khả thi** của các hướng thích nghi dùng thông tin cục bộ của UE ([[Q2]]). Thời gian tiếp xúc dự báo và điều chỉnh p là hướng tiềm năng, không phải phương án bắt buộc. [[H1]] và [[H2]] chỉ kiểm định khi ND3 chọn được phương án.
