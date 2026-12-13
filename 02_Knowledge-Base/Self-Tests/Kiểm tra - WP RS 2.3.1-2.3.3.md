---
type: quiz
source: "[[RS_WP_5G-NR-V2X_Stuhlfauth]]"
sections: "2.3.1–2.3.3"
pages: "12–18"
tuan: 2
tags: [kiem-tra]
lan_lam: 0
diem_gan_nhat:
---
# Kiểm tra — White paper R&S, mục 2.3.1–2.3.3 (PC5, chồng giao thức, cấu trúc kênh)

> [!info] Cách làm
> 1. Đọc lại trang 12–18 của [[RS_WP_5G-NR-V2X_Stuhlfauth|white paper]]. Sau đó **gập tài liệu lại**.
> 2. Viết câu trả lời vào dòng `Trả lời:` **trước khi** mở đáp án (bấm vào ô *Đáp án* để mở).
> 3. Tự chấm ở bảng cuối bài. Câu sai thì đánh dấu `#on-lai`, sửa lại bằng lời của mình.
> 4. Sau 2–3 ngày làm lại, tăng `lan_lam` lên 1 và ghi `diem_gan_nhat`.
>
> Thời gian gợi ý: 30–40 phút. Tổng 30 điểm.

---

## I. Trắc nghiệm (10 câu × 1 điểm)

**1.** Theo white paper, nên hiểu PC5 là gì?
- A. Tên của kênh vật lý mang dữ liệu sidelink
- B. Một giao diện logic giữa hai thực thể, gồm giao diện vô tuyến sidelink và các lớp giao thức của cả control plane lẫn user plane
- C. Giao diện giữa UE và trạm gốc dùng cho V2X
- D. Tên của chế độ cấp phát tài nguyên do UE tự chọn

Trả lời:
> [!success]- Đáp án
> **B.** PC5 là điểm tham chiếu (reference point), hiểu như một giao diện **logic**. Nó bao gồm **sidelink** (phần vô tuyến) và cấu trúc lớp giao thức của cả control plane và user plane (tr. 12).
> - A sai: kênh dữ liệu là PSSCH.
> - C sai: UE ↔ trạm gốc là giao diện Uu.
> - D sai: đó là Mode 2.

**2.** Liên lạc V2X qua PC5 **không** hoạt động trong trường hợp nào dưới đây?
- A. UE trong vùng phủ LTE
- B. UE trong vùng phủ 5G
- C. UE không được mạng nào phục vụ (ví dụ trong hầm đường bộ)
- D. Không có trường hợp nào ở trên; PC5 hoạt động được trong cả ba

Trả lời:
> [!success]- Đáp án
> **D.** PC5 dùng được khi UE trong vùng phủ LTE, vùng phủ 5G, và cả khi **không được mạng nào phục vụ** (tr. 12). Trường hợp thứ ba đặc biệt quan trọng với xe cộ (hầm, vùng nông thôn), và đó cũng là giả thiết "ngoài vùng phủ" của luận văn.

**3.** Theo white paper, ý nào mô tả đúng **bản chất** của một liên lạc PC5?
- A. Kết nối tức thời kiểu bộ đàm, bấm nút là nói
- B. Một PC5 link phải được thiết lập, duy trì và giải phóng, và có hỗ trợ QoS
- C. Một kết nối luôn phải đi qua trạm gốc để xác thực
- D. Một kết nối chỉ hỗ trợ unicast

Trả lời:
> [!success]- Đáp án
> **B** (tr. 12). Tài liệu nhấn mạnh rằng PC5 **không** phải kết nối ad-hoc kiểu walkie-talkie.
> *Lưu ý cho đề tài:* với broadcast, phần "thiết lập/giải phóng" gần như không có (không có báo hiệu PC5-S). Phần nặng về thủ tục link thuộc về unicast.

**4.** Chồng giao thức **control plane** của PC5 (PC5-C) gồm những lớp nào?
- A. SDAP, PDCP, RLC, MAC, PHY
- B. PC5 signaling, RRC, PDCP, RLC, MAC, PHY
- C. NAS, RRC, PDCP, RLC, MAC, PHY
- D. PC5 signaling, SDAP, RLC, MAC, PHY

Trả lời:
> [!success]- Đáp án
> **B** (tr. 13, Figure 4).
> - A là chồng **user plane** (PC5-U).
> - C là control plane của giao diện **Uu**. Trên PC5, PC5-S đóng vai trò *giống* NAS nhưng không phải NAS.

**5.** Trên PC5 user plane, giao thức lớp mạng nào **không** được hỗ trợ?
- A. IPv6
- B. Non-IP (ví dụ WSMP của IEEE 1609)
- C. IPv4
- D. Cả A và B đều không được hỗ trợ

Trả lời:
> [!success]- Đáp án
> **C.** Theo TS 23.287, sidelink **không hỗ trợ IPv4** (tr. 13).
> Vì không có mạng cấp địa chỉ, các UE **tự cấu hình** IPv6 bằng cơ chế stateless auto-configuration (RFC 4862) với địa chỉ link-local (tr. 13–14).

**6.** Lớp SDAP trên PC5 làm nhiệm vụ chính nào?
- A. Mã hóa và bảo vệ toàn vẹn
- B. Phân đoạn và ghép lại gói
- C. Ánh xạ PC5 QoS flow vào sidelink radio bearer (SLRB)
- D. Gửi phản hồi HARQ

Trả lời:
> [!success]- Đáp án
> **C** (tr. 14). Quy tắc ánh xạ:
> - Một hoặc nhiều QoS flow có thể đi chung **một** SL-DRB.
> - Tại một thời điểm, mỗi QoS flow chỉ thuộc **một** SL-DRB.
>
> A là việc của PDCP, B là việc của RLC, D là việc của MAC/PHY (PSFCH).

**7.** Ở chế độ **broadcast**, SDAP PDU trông thế nào?
- A. Có header chứa PQFI
- B. Không có header
- C. Có header chứa Layer-2 ID đích
- D. Có header chứa số thứ tự 18 bit

Trả lời:
> [!success]- Đáp án
> **B.** Broadcast và groupcast dùng SDAP PDU **không có header**. Chỉ unicast mới thêm header chứa PQFI (tr. 14).

**8.** Ở chế độ broadcast và groupcast, lớp RLC trên PC5 chạy chế độ nào?
- A. Chỉ AM
- B. UM hoặc TM
- C. AM hoặc UM
- D. Chỉ TM

Trả lời:
> [!success]- Đáp án
> **B** (tr. 14–15). **AM** (có truyền lại, xác nhận) chỉ dùng cho **unicast**.
> *Liên hệ đề tài:* bản tin CAM broadcast không có cơ chế xác nhận ở RLC (cũng không có HARQ). Bên phát không biết gói có tới nơi hay không.

**9.** Trong SL-SCH subheader của MAC, trường **SRC** (16 bit) mang gì?
- A. Toàn bộ 24 bit Source Layer-2 ID
- B. 16 bit cao (MSB) của Source Layer-2 ID; 8 bit còn lại nằm trong kênh điều khiển vật lý
- C. 16 bit thấp (LSB) của Destination Layer-2 ID
- D. Mã kênh logic

Trả lời:
> [!success]- Đáp án
> **B** (tr. 16). Layer-2 ID dài 24 bit được chia giữa MAC header và SCI ở lớp vật lý:
> - Source: 16 bit cao ở MAC, 8 bit thấp ở SCI.
> - Destination: 8 bit cao ở MAC, 16 bit thấp ở SCI.
>
> Mục đích: SCI gọn hơn mà vẫn đánh địa chỉ được rất nhiều thiết bị.

**10.** Kênh logic nào mang **SL-MIB**, quan trọng khi UE ở ngoài vùng phủ?
- A. SCCH
- B. STCH
- C. SBCCH
- D. SL-SCH

Trả lời:
> [!success]- Đáp án
> **C. SBCCH** (tr. 17). Kênh này chỉ có một instance, dùng RLC TM, và được ánh xạ SBCCH → SL-BCH → PSBCH (nằm trong S-SSB).
> D sai vì SL-SCH là kênh **truyền tải**, không phải kênh logic.

---

## II. Đúng hay sai? Giải thích ngắn (6 câu × 1 điểm)

**11.** LTE-V2X và NR-V2X đều dùng user plane để trao đổi báo hiệu sidelink.
Trả lời:
> [!success]- Đáp án
> **Sai.** LTE-V2X trao đổi báo hiệu sidelink qua user plane. NR-V2X có báo hiệu control plane riêng (PC5-S, PC5-RRC), đủ để hỗ trợ broadcast, groupcast và unicast (tr. 13).

**12.** Một kết nối PC5-RRC tương ứng một–một với một PC5 unicast link, và chỉ được coi là thiết lập sau khi unicast link đã có.
Trả lời:
> [!success]- Đáp án
> **Đúng** (tr. 13). Kết nối PC5-RRC là kết nối logic giữa hai UE, gắn với **một cặp** Layer-2 ID nguồn/đích. Hai UE có thể có **nhiều** kết nối PC5-RRC song song, ví dụ khi dùng các profile QoS khác nhau.

**13.** PDCP trên sidelink hỗ trợ nhân bản gói (packet duplication) giống trên Uu.
Trả lời:
> [!success]- Đáp án
> **Sai.** Sidelink PDCP **không** có packet duplication. Giao gói không theo thứ tự chỉ có ở unicast. Timer `t-reordering` do UE tự quyết định theo cách triển khai, không do mạng cấu hình (tr. 14).

**14.** Một sidelink grant chỉ có thể đến từ trạm gốc qua PDCCH.
Trả lời:
> [!success]- Đáp án
> **Sai.** Có ba nguồn (tr. 15):
> 1. Cấp động qua PDCCH trên Uu.
> 2. Cấu hình bán cố định qua RRC.
> 3. **MAC tự chọn.** Nguồn thứ ba chính là Mode 2.

**15.** Hai UE có thể có nhiều SLRB giữa chúng cùng lúc.
Trả lời:
> [!success]- Đáp án
> **Đúng** (tr. 17). Lý do: hai UE có thể dùng song song nhiều cast mode (ví dụ unicast và groupcast), và một UE có thể có nhiều Layer-2 ID cùng lúc. Một SLRB chỉ nối hai thực thể có **cùng Layer-2 ID và cùng cast mode**.

**16.** Ở Rel-16, báo cáo CSI trên sidelink gồm RI, CQI và PMI để hỗ trợ beamforming.
Trả lời:
> [!success]- Đáp án
> **Sai.** CSI hiện chỉ gồm **RI và CQI**. Các báo cáo CSI phục vụ beamforming chưa có, để dành cho các bản phát hành sau (tr. 15).

---

## III. Trả lời ngắn (8 câu × 1 điểm)

**17.** Cấu hình tham số V2X của UE có thể đến từ những nguồn nào? Nó chứa những gì? Kể ít nhất 4 thành phần.
Trả lời:
> [!success]- Đáp án
> **Nguồn:** cấu hình sẵn theo UE hoặc USIM, hoặc mạng cấu hình qua báo hiệu (tr. 12).
> **Nội dung:** thông tin ủy quyền; định danh dịch vụ và thiết bị; tham số bảo mật; chính sách truy cập vô tuyến; (tùy chọn) tham số QoS flow (tr. 12–13).

**18.** Ba trường nào của SL-SCH subheader **luôn có kích thước cố định** và dài bao nhiêu bit?
Trả lời:
> [!success]- Đáp án
> - **V** (version): 4 bit.
> - **SRC:** 16 bit.
> - **DST:** 8 bit.
>
> Cả subheader có kích thước cố định, tổng 4 octet gồm các bit R (tr. 16, Figure 6). Các trường LCID (6 bit), L (8/16 bit) và F (1 bit) nằm trong **MAC subheader** của từng subPDU, không thuộc SL-SCH subheader.

**19.** Trường V trong SL-SCH subheader kết hợp với DST cho biết điều gì?
Trả lời:
> [!success]- Đáp án
> Cho biết Destination ID là loại nào: **unicast (V=1), groupcast (V=2) hay broadcast (V=3)** (tr. 16). Trường version cũng để dành chỗ cho các nâng cấp ở release sau.

**20.** Kể 4 dạng của một MAC subPDU.
Trả lời:
> [!success]- Đáp án
> 1. Chỉ có subheader (kể cả padding).
> 2. Subheader + MAC SDU (dữ liệu lớp trên).
> 3. Subheader + MAC CE (thông tin điều khiển).
> 4. Subheader + padding.
>
> (tr. 16)

**21.** Kể 3 loại MAC CE được nhắc tới cho sidelink.
Trả lời:
> [!success]- Đáp án
> 1. CSI report.
> 2. Xác nhận sidelink configured grant (khi configured grant type 2 được kích hoạt).
> 3. Buffer status report (BSR).
>
> (tr. 17)

**22.** Viết chuỗi ánh xạ đầy đủ từ kênh logic → kênh truyền tải → kênh vật lý cho: (a) dữ liệu người dùng; (b) báo hiệu RRC/PC5-S; (c) thông tin hệ thống sidelink.
Trả lời:
> [!success]- Đáp án
> - (a) **STCH → SL-SCH → PSSCH**
> - (b) **SCCH → SL-SCH → PSSCH**
> - (c) **SBCCH → SL-BCH → PSBCH** (nằm trong S-SSB)
>
> Sidelink chỉ có **hai** kênh truyền tải: SL-SCH và SL-BCH (tr. 17, Figure 7).

**23.** Lớp MAC sidelink được cấu hình tối đa bao nhiêu SL BWP? Dữ liệu sidelink dùng kênh truyền tải nào?
Trả lời:
> [!success]- Đáp án
> **Tối đa một SL BWP.** Dữ liệu dùng kênh truyền tải **SL-SCH** (tr. 15). (Mục 2.4.1 sẽ nói rõ hơn về BWP.)

**24.** PFI là gì? Nhiều ứng dụng V2X có thể dùng chung một PFI không?
Trả lời:
> [!success]- Đáp án
> **PFI** (PC5 QoS Flow Identifier) định danh một PC5 QoS flow. Mỗi ứng dụng V2X nhận một profile QoS 5G, định danh bằng PFI.
> **Có thể dùng chung:** nhiều ứng dụng có **cùng** profile QoS được ghép chung một PFI (tr. 17).

---

## IV. Vận dụng cho đề tài (3 câu × 2 điểm)

**25.** Một xe phát bản tin CAM ở chế độ broadcast. Liệt kê những thành phần của chồng giao thức PC5 trong mục 2.3.2 mà bản tin này **không** dùng tới. Từ đó rút ra một câu về vị trí của đề tài trong chồng giao thức.
Trả lời:
> [!success]- Đáp án
> **Các thành phần không dùng tới:**
> - Báo hiệu PC5-S và PC5-RRC (không có thiết lập link).
> - Header SDAP (broadcast không có header).
> - Bảo mật PDCP của unicast, giao gói không theo thứ tự.
> - RLC AM.
> - Phản hồi HARQ và báo cáo CSI (chỉ có ở unicast/groupcast).
>
> **Kết luận:** với broadcast, việc quyết định gói có tới được hay không dồn về **lớp MAC (chọn và giữ tài nguyên) và PHY**. Đó chính là nơi đề tài can thiệp.

**26.** Vì sao việc chia Layer-2 ID giữa SCI (lớp vật lý) và MAC header lại liên quan đến thủ tục **cảm nhận tài nguyên** ở Mode 2?
Trả lời:
> [!success]- Đáp án
> SCI tầng 1 được **mọi UE** giải mã được, nên nó phải gọn. Đặt một phần ID và thông tin lập lịch vào SCI cho phép UE khác vừa lọc nhanh gói không dành cho mình, vừa **biết tài nguyên nào đang bị chiếm** khi cảm nhận kênh. (Phần về cảm nhận kênh sẽ học ở mục 2.4.6 và SCI 1-A, tr. 61–64.)

**27.** Câu "PC5 link phải được thiết lập, duy trì và giải phóng" (tr. 12) có mâu thuẫn với định nghĩa "duy trì liên lạc" trong đề cương không? Giải thích.
Trả lời:
> [!success]- Đáp án
> **Không mâu thuẫn, nhưng phải phân biệt rõ.**
> - "Duy trì link" trong white paper là thủ tục của **unicast** (keep-alive, RLF, mục 2.3.8).
> - [[Duy-tri-lien-lac|Duy trì liên lạc]] trong đề cương là **độ mới thông tin ở máy thu** khi truyền quảng bá. Ở đây không có kết nối nào để duy trì.
>
> Nên ghi rõ sự phân biệt này trong chương cơ sở lý thuyết.

---

## Tự chấm

| Phần | Điểm tối đa | Điểm của tôi | Câu sai |
|---|---|---|---|
| I. Trắc nghiệm | 10 | | |
| II. Đúng/Sai | 6 | | |
| III. Trả lời ngắn | 8 | | |
| IV. Vận dụng | 6 | | |
| **Tổng** | **30** | | |

- **≥ 26:** chuyển sang mục 2.4.1.
- **20–25:** ôn lại các câu sai, làm lại sau 2 ngày.
- **< 20:** đọc lại tr. 12–18, chú ý Figure 4 và Figure 7.

## Khái niệm cần cập nhật sau bài này
- [ ] [[PC5]]: viết định nghĩa bằng lời của mình (câu 1, 3)
- [ ] [[Sidelink]] (câu 1, 2)
- [ ] [[Ngăn xếp giao thức NR]]: thêm sơ đồ PC5-U/PC5-C (câu 4–8)
- [ ] [[PSSCH]], [[S-SSB]] (câu 22)
- [ ] [[SCI]] (câu 9, 26)

> [!note] Ghi chú về tài liệu
> Ở tr. 13, white paper ghi "TS 23.283". Nhiều khả năng đây là lỗi đánh máy của **TS 23.287**, vì đó là spec được viện dẫn ở mọi chỗ khác trong mục 2.3.
