#!/usr/bin/env python3
"""
Dựng mạng tri thức cho luận văn
"Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2"
trong vault Obsidian (gốc = Research/). Dữ liệu lấy từ Đề cương UpdateV3, cập nhật theo đề cương 20/11/2026.

Cách chạy (ở thư mục gốc vault Research/):
    python3 make_knowledge.py

Không ghi đè ghi chú đã có. Riêng H1.md / H2.md: chỉ điền phần "Phát biểu" nếu còn để trống.
"""
from pathlib import Path

R = Path(__file__).resolve().parent.parent
KB = R / "02_Knowledge-Base"
PAPERS_DV = "02_Knowledge-Base/Paper-Notes"
DIR_CLAIM = KB / "Research-Synthesis"
DIR_CONCEPT = KB / "Concepts"
DIR_METHOD = KB / "Methodologies"
DIR_RQ = KB / "Research-Questions"
DIR_DESIGN = R / "01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design"

STEM = {
    1: "Ali_2021_NR-V2X-Mode2-Overview", 2: "Garcia_2021_Tutorial-5G-NR-V2X",
    8: "Todisco_2021_Mode2-OpenSource-Simulator", 9: "Gonzalez_2023_Mode2-Optimal-Management",
    10: "Lusvarghi_2024_Link-Level-Sidelink", 11: "Lusvarghi_2023_SPS-vs-Dynamic",
    15: "MolinaGalan_2024_ReEvaluation", 16: "MolinaGalan_2026_Selective-ReEvaluation",
    12: "Rolich_2025_Rethinking-Persistent-Scheduling", 13: "Rolich_2024_AoI-Persistence-Propagation",
    17: "Dayal_2023_Adaptive-RRI", 20: "Xu_2026_Velocity-Adaptive-AoI", 19: "Yin_2024_Reuse-Distance",
    21: "Elsharief_2025_Mode2-Analytical", 22: "Tabassum_2025_Collision-Probabilities",
    23: "Rehman_2023_Multiple-Access-Interference", 24: "Todisco_2024_Full-Duplex-Collision",
    25: "Bazzi_2026_Repetitions-SIC", 26: "Elsharief_2026_CRSE", 27: "Guerra_2025_Coexisting-Traffic",
    28: "Srivastava_2023_HighFreq-Power-Control", 29: "Fu_2024_Multi-Hop-Relay",
    30: "Wael_2025_Survey-Resource-Allocation", 31: "Annu_2024_Survey-6G-Sidelink",
    32: "Bazzi_2021_Sidelink-Design-Review", 33: "LeManhTuan_2025_Smart-RSU",
    4: "3GPP_2021_TS38214-v16.6.0", 3: "3GPP_2021_TS38321-v16.6.0", 5: "3GPP_2021_TS38331-v16.6.0",
    6: "3GPP_2019_TR37885-v15.3.0", 7: "CTTC_2024_5G-LENA", 40: "Morris_2019_Simulation-Studies",
    36: "Kaul_2012_Real-Time-Status", 38: "Su_2001_Mobility-Prediction",
    35: "ETSI_2019_EN302637-2-CAM-v1.4.1", 39: "Montgomery_2017_Design-Analysis-Experiments",
    41: "Law_2015_Simulation-Modeling-Analysis", 37: "AbdelAziz_2018_URLLC-AoI-Tail",
    14: "Bezmenov_2026_AoI-SPS", 34: "TTg_2024_QD36-QuyHoach-HaTangTTTT",
    18: "Rolich_2024_AoI-Congestion-Control",
}


def P(n):
    return f"[[{n:02d}_{STEM[n]}|[{n}]]]"


def Ps(ns):
    return ", ".join(P(n) for n in ns)


# ---------------- Luận điểm (claims) ----------------
# (mã, tên ngắn, phát biểu, nguồn, vai trò, mục đề cương, dẫn tới, khái niệm liên quan)
CLAIMS = [
    ("LD01", "Không có p tối ưu cho mọi UE",
     "UE đã chọn được tài nguyên tốt hưởng lợi khi giữ lâu (p cao), UE chọn phải tài nguyên xung đột hưởng lợi khi tái lựa chọn thường xuyên (p thấp); không có giá trị p nào tốt cho mọi UE.",
     [1], "động lực", "6.1", ["Q1", "Q2"], ["Resource-Keep-Probability-p"]),
    ("LD02", "Đánh giá p trong Ali chỉ ở cùng vận tốc",
     "Đánh giá xác suất giữ tài nguyên của [1] chỉ thực hiện khi mọi xe chạy cùng vận tốc.",
     [1], "khoảng trống", "6.1", ["LD09"], ["Mobility-Scenarios"]),
    ("LD03", "Kết quả Mode 2 phụ thuộc mô hình và cấu hình",
     "Kết quả đánh giá Mode 2 phụ thuộc đáng kể vào mô hình kênh, cấu hình vô tuyến và mức tải → cần kiểm chứng mô hình trước khi dùng.",
     [8, 9, 10], "phương pháp", "6.1", ["Model-Validation"], []),
    ("LD04", "SPS hay lập lịch động tùy dạng lưu lượng",
     "Lựa chọn giữa SPS và lập lịch động phụ thuộc dạng lưu lượng.",
     [11], "bối cảnh", "6.1", [], ["SB-SPS", "Dynamic-Scheduling", "Traffic-Model"]),
    ("LD05", "Giữ tài nguyên là con dao hai lưỡi",
     "Giữ tài nguyên giúp tái sử dụng lựa chọn tốt nhưng cũng kéo dài các lựa chọn xấu (persistence ảnh hưởng PRR và AoI của lưu lượng quảng bá).",
     [12, 13, 14], "động lực", "6.1", ["Q1"], ["Resource-Keep-Probability-p", "AoI"]),
    ("LD06", "Thời gian giữ là tham số then chốt của SPS",
     "Thời gian giữ càng dài càng ít khoảng mất cập nhật kéo dài, nhưng những khoảng còn lại có thể dài hơn; thời gian giữ cần điều chỉnh theo yêu cầu ứng dụng.",
     [14], "động lực", "6.1", ["Q1"], ["Resource-Keep-Probability-p", "AoI", "Freshness-Threshold"]),
    ("LD07", "Thích nghi p không hoàn toàn mới",
     "[18] đã thích nghi đồng thời p và RRI theo mức chiếm dụng kênh để giảm AoI, nhưng giả thiết mọi nút nghe được nhau và không bao gồm di động. Đề tài không coi việc thích nghi p là hoàn toàn mới.",
     [18], "định vị đóng góp", "6.1, 6.3", ["LD09"], ["Resource-Keep-Probability-p", "Congestion-Control"]),
    ("LD08", "Các hướng gần khác can thiệp tham số khác",
     "Các hướng gần nhất can thiệp vào tái đánh giá [15], [16], RRI [17], cửa sổ lựa chọn SPS theo vận tốc trong V2I [20], khoảng cách tái sử dụng [19] — không trực tiếp điều chỉnh p theo tiếp xúc.",
     [15, 16, 17, 20, 19], "định vị đóng góp", "6.1, Bảng 1", ["LD09"], ["Re-Evaluation", "Resource-Reselection"]),
    ("LD09", "KHOẢNG TRỐNG - vận tốc tương đối biến thiên",
     "Trong phạm vi các công trình ở Bảng 1, ảnh hưởng của di động tương đối biến thiên theo thời gian đến hiệu quả duy trì tài nguyên và độ mới thông tin giữa các UE chưa được làm rõ trong những điều kiện mô phỏng xác định. Dùng thông tin di động cục bộ (ví dụ thời gian tiếp xúc dự báo) để điều chỉnh cơ chế là một hướng cần đánh giá tính khả thi.",
     [1, 18, 17, 20], "khoảng trống", "6.1, 6.3", ["Q1", "Q2"], ["Predicted-Contact-Time", "Mobility-Scenarios"]),
    ("LD10", "Hai thang thời gian tương đương",
     "Bộ đếm tái lựa chọn 5–15 chu kỳ; với RRI 100 ms và p lớn một tài nguyên có thể giữ nhiều giây; trong vài giây đó hai xe chênh vài chục km/h dịch chuyển tương đối cùng bậc khoảng cách giữa hai xe liên tiếp trong cấu hình của [1].",
     [3, 1], "lý thuyết", "6.3", ["Q1"], ["Reselection-Counter", "Resource-Keep-Probability-p", "Predicted-Contact-Time"]),
    ("LD11", "Thông tin cũ vài trăm ms đã sai lệch hàng chục mét",
     "Ở 140 km/h xe đi gần 4 m sau mỗi 100 ms; chuẩn CA của ETSI lấy 4 m làm một ngưỡng thay đổi vị trí buộc phát bản tin mới.",
     [35], "thực tiễn", "6.3", ["Freshness-Threshold"], ["Contact-Maintenance", "Traffic-Model"]),
    ("LD12", "UE tự điều chỉnh p chưa được chuẩn hóa",
     "TS 38.331 quy định xác suất giữ là tham số do mạng hoặc cấu hình trước thiết lập; việc UE tự điều chỉnh là đề xuất nghiên cứu, chưa phải thủ tục chuẩn hóa. Cơ chế chỉ dùng các giá trị p mà tiêu chuẩn cho phép.",
     [5], "ràng buộc", "11", ["ND3"], ["Resource-Keep-Probability-p"]),
    ("LD13", "Cơ chế là thiết kế liên tầng",
     "Vị trí, vận tốc nằm trong bản tin trạng thái do tầng trên sinh ra [35]; quyết định giữ/tái lựa chọn thuộc lớp MAC [3] → thông tin phải chuyển xuống MAC. Ràng buộc hiện thực, không phải nguyên lý.",
     [35, 3], "ràng buộc", "11", ["ND3"], ["Cross-Layer-Design"]),
    ("LD14", "Sidelink trong lộ trình 6G, thích nghi di động là hướng mở",
     "Sidelink được đặt vào lộ trình 6G, phân bổ tài nguyên là bài toán mở [25], [31]; các bài tổng quan chỉ ra thích nghi với điều kiện di động vẫn là hướng mở [30]–[32].",
     [25, 31, 30, 32], "bối cảnh", "6.1, 6.3", [], ["Mobility"]),
    ("LD15", "Trong nước chưa có nghiên cứu lớp truy nhập Mode 2",
     "Nghiên cứu V2X ở Việt Nam chủ yếu ở mức ứng dụng (ví dụ [33]); chưa thấy công trình nghiên cứu cơ chế lựa chọn và giữ tài nguyên của NR Sidelink Mode 2.",
     [33], "bối cảnh", "6.2", [], []),
    ("LD16", "Định hướng 5G trong nước",
     "Quy hoạch hạ tầng TT&TT 2021–2030 đặt mục tiêu 5G phủ 99% dân số đến 2030.",
     [34], "bối cảnh", "6.3", [], []),
    ("LD17", "Mô phỏng mức hệ thống là phương pháp đánh giá chuẩn",
     "Mô phỏng mức hệ thống là phương pháp đánh giá V2X do 3GPP quy định (TR 37.885) và là phương pháp của các công trình tham chiếu; nền ns-3/5G-LENA đã có mô hình Mode 2.",
     [6, 7, 1], "phương pháp", "10.2", ["ND2"], ["Simulation-Tools", "Model-Validation"]),
    ("LD18", "Kết luận dựa trên thống kê, không dựa một lượt chạy",
     "Mỗi cấu hình chạy nhiều lượt với hạt giống khác nhau; kết luận dựa trên chênh lệch kèm khoảng tin cậy và kiểm định; tách dữ liệu chọn tham số khỏi dữ liệu kiểm định giả thuyết.",
     [40, 39, 41], "phương pháp", "10.2", ["ND4"], ["Experimental-Design", "Simulation-Methodology"]),
    ("LD19", "Nền tảng NR V2X Mode 2 và tiêu chuẩn",
     "Phân biệt Mode 1/Mode 2; thủ tục Mode 2 quy định trong TS 38.214, 38.321, 38.331; chu trình sensing: giải mã SCI, đo RSRP, loại trừ, chọn, phát theo SPS; mẫu ngẫu nhiên cho quyết định giữ rút khi bộ đếm bằng 1.",
     [2, 4, 3, 5], "lý thuyết", "5, 6.1", ["ND1"], ["SB-SPS", "Sensing-Exclusion", "Reselection-Counter"]),
    ("LD20", "Các hướng bổ sung về xung đột và độ tin cậy",
     "Mô hình phân tích, xung đột, nhiễu [21]–[23]; tăng độ tin cậy [24]–[26]; lưu lượng cùng tồn tại [27], băng tần cao [28], chuyển tiếp nhiều chặng [29] — bổ sung cách giải thích và cải thiện Mode 2.",
     [21, 22, 23, 24, 25, 26, 27, 28, 29], "bối cảnh", "6.1", [], ["Collision-Interference", "Analytical-Model"]),
]
# Tên file (tiếng Anh) của từng luận điểm; tiêu đề tiếng Việt vẫn nằm trong CLAIMS
CLAIM_EN = {
    "LD01": "No optimal p for every UE",
    "LD02": "Ali evaluates p only at equal speeds",
    "LD03": "Mode 2 results depend on model and configuration",
    "LD04": "SPS vs dynamic scheduling depends on traffic type",
    "LD05": "Keeping resources is a double-edged sword",
    "LD06": "Keep duration is the key SPS parameter",
    "LD07": "Adapting p is not entirely new",
    "LD08": "Related approaches tune other parameters",
    "LD09": "GAP - time-varying relative speed",
    "LD10": "Two comparable time scales",
    "LD11": "Info a few hundred ms old is off by tens of meters",
    "LD12": "UE-side p adaptation is not standardized",
    "LD13": "The mechanism is a cross-layer design",
    "LD14": "Sidelink in the 6G roadmap, mobility adaptation is open",
    "LD15": "No domestic research on the Mode 2 access layer",
    "LD16": "Domestic 5G direction",
    "LD17": "System-level simulation is the standard evaluation method",
    "LD18": "Conclusions rest on statistics, not a single run",
    "LD19": "NR V2X Mode 2 foundations and standards",
    "LD20": "Further directions on collisions and reliability",
}
CLAIM_NAME = {c[0]: f"{c[0]} - {CLAIM_EN[c[0]]}" for c in CLAIMS}

# ---------------- Khái niệm riêng của đề tài ----------------
# tên -> (tiêu đề, mô tả, nguồn, liên kết khái niệm khác)
CONCEPTS = {
    "Contact-Maintenance": ("Duy trì liên lạc (định nghĩa của đề tài)",
        "Máy thu luôn có thông tin trạng thái **đủ mới** của UE nguồn trong suốt thời gian hai UE còn ở gần nhau. Vì truyền quảng bá không thiết lập kết nối riêng, *không* mang nghĩa duy trì kết nối hay chuyển giao.",
        [], ["Fresh-Info-Ratio", "AoI"]),
    "Resource-Keep-Probability-p": ("Xác suất giữ tài nguyên p (sl-ProbResourceKeep)",
        "Khi bộ đếm tái lựa chọn về 0, UE giữ tài nguyên cũ với xác suất p hoặc chọn mới. Hiện p là tham số cấu hình cố định. **Là tham số trung tâm của cơ chế nền được khảo sát.** Điều chỉnh p là một hướng thích nghi tiềm năng, không phải phương án bắt buộc (đề cương mục 8). Mọi điều chỉnh chỉ dùng tập giá trị TS 38.331 cho phép.",
        [1, 3, 5], ["Reselection-Counter", "Resource-Reselection", "SB-SPS"]),
    "Reselection-Counter": ("Bộ đếm tái lựa chọn (SL_RESOURCE_RESELECTION_COUNTER)",
        "Đặt bằng số nguyên ngẫu nhiên khi chọn tài nguyên (5–15 chu kỳ với RRI 100 ms), giảm sau mỗi chu kỳ phát; về 0 thì ra quyết định giữ/tái lựa chọn.",
        [3], ["Resource-Keep-Probability-p"]),
    "Predicted-Contact-Time": ("Thời gian tiếp xúc dự báo",
        "Thời gian còn lại mà láng giềng ở trong phạm vi đánh giá, dự báo từ vị trí, vận tốc và dấu thời gian trong bản tin trạng thái. **Một nguồn đầu vào tiềm năng cho hướng thích nghi; chưa phải phương án bắt buộc (đề cương mục 8).**",
        [38, 35], ["Mobility", "Evaluation-Scope", "Contact-Indicator"]),
    "Contact-Indicator": ("Chỉ báo mức độ sắp rời phạm vi của tập láng giềng",
        "Tổng hợp từ thời gian tiếp xúc dự báo của các láng giềng, rồi ánh xạ sang p. Cách lọc, dạng chỉ báo, chiều ánh xạ và tham số **xác định từ khảo sát ở ND3, không giả định trước**. Không có láng giềng hợp lệ → p dự phòng.",
        [], ["Predicted-Contact-Time", "Resource-Keep-Probability-p"]),
    "Fresh-Info-Ratio": ("Chỉ tiêu chính: tỷ lệ thời gian máy thu có thông tin đủ mới",
        "Thông tin đủ mới khi tuổi bản tin mới nhất nhận thành công không vượt ngưỡng; khoảng chưa nhận được bản tin hợp lệ không tính là đủ mới. Chỉ tính khi hai UE còn trong phạm vi đánh giá. Chỉ tiêu phụ: PRR, PIR.",
        [36, 37, 6, 1], ["AoI", "Freshness-Threshold", "Evaluation-Scope", "PRR-Reliability"]),
    "Freshness-Threshold": ("Ngưỡng độ mới",
        "Ngưỡng tuổi thông tin để coi là đủ mới; đặt theo cách ràng buộc ngưỡng tuổi cho V2V [37]; nêu rõ khi báo cáo kết quả.",
        [37, 36, 35], ["Fresh-Info-Ratio"]),
    "Evaluation-Scope": ("Phạm vi đánh giá",
        "Cách tính dựa trên phạm vi của TR 37.885, bán kính kế thừa từ cấu hình tham chiếu của [1].",
        [6, 1], ["Fresh-Info-Ratio", "Predicted-Contact-Time"]),
    "Mobility-Scenarios": ("Kịch bản di động",
        "Cao tốc nhiều làn cùng chiều (TR 37.885), V2V quảng bá một chặng, ngoài vùng phủ. **Bắt buộc:** vận tốc ổn định (→ H2), thay đổi vận tốc (→ H1). **Nếu đủ thời gian:** vượt, chuyển làn.",
        [6, 1], ["Mobility"]),
    "Non-Inferiority-Margin": ("Biên không thua kém (cho H2)",
        "Mức giảm tối đa chấp nhận được của chỉ tiêu khi không có di động tương đối; xác lập theo ý nghĩa kỹ thuật, thống nhất với cán bộ hướng dẫn và **khóa trước khi chạy đánh giá**.",
        [40], ["Experimental-Design"]),
    "Cross-Layer-Design": ("Thiết kế liên tầng",
        "Thông tin vị trí/vận tốc ở bản tin trạng thái tầng trên, quyết định giữ tài nguyên ở lớp MAC.",
        [35, 3], ["Resource-Keep-Probability-p"]),
}

METHODS = {
    "Model-Validation": ("Kiểm chứng mô hình mô phỏng",
        "Tái hiện một kết quả đã công bố của [1] trên ns-3/5G-LENA trước khi dùng cho nghiên cứu mới; nếu sai khác thì xác định nguồn và ảnh hưởng đến câu hỏi nghiên cứu. Bộ đo chỉ tiêu tự viết được kiểm bằng trường hợp có đáp án biết trước. **Mốc: cuối 02/2027.**",
        [1, 7, 8, 9, 10]),
    "Baseline-Schemes": ("Phương án đối chứng",
        "So sánh cơ chế đề xuất với (1) xác suất giữ cố định đang dùng (được chọn tốt) và (2) lựa chọn ngẫu nhiên; cùng kịch bản, chỉ khác cơ chế lựa chọn tài nguyên.",
        [1, 39]),
    "Experimental-Design": ("Thiết kế thực nghiệm & thống kê",
        "Nhiều lượt độc lập, hạt giống khác nhau; khoảng tin cậy + kiểm định phù hợp; tách dữ liệu khảo sát/chọn tham số khỏi dữ liệu kiểm định giả thuyết.",
        [40, 39, 41]),
}

RQS = {
    "Q1": ("Câu hỏi 1",
        "Khi tính di động tương đối giữa các UE thay đổi theo thời gian, độ mới của thông tin nhận được thay đổi như thế nào dưới cơ chế giữ tài nguyên với xác suất cố định?",
        "MT2", ["ND3"], []),
    "Q2": ("Câu hỏi 2",
        "Những hướng thích nghi nào cho cơ chế lựa chọn, duy trì tài nguyên là khả thi khi chỉ dùng thông tin quan sát được tại UE (vị trí, vận tốc, trạng thái liên lạc; ví dụ thời gian tiếp xúc dự báo hay điều chỉnh xác suất giữ)? Nếu chọn được một phương án, nó có cải thiện độ mới thông tin so với cấu hình giữ tài nguyên cố định không, và trong điều kiện nào?",
        "MT3, MT4", ["ND3", "ND4"], ["H1", "H2"]),
}
HYP = {
    "H1": ("Khi di động thay đổi theo thời gian, phương án thích nghi được chọn làm **tăng tỷ lệ thời gian máy thu có thông tin đủ mới** so với xác suất giữ cố định.",
           "Kịch bản thay đổi vận tốc (bắt buộc); vượt, chuyển làn (nếu đủ thời gian)"),
    "H2": ("Khi các UE không có di động tương đối, phương án thích nghi được chọn **không làm giảm chỉ tiêu này quá một biên không thua kém** định trước.",
           "Kịch bản vận tốc ổn định"),
}

CONTENTS = {
    "ND1": ("Tổng quan và cơ sở lý thuyết", "MT1", "01/01/2027–15/02/2027", [],
        ["Tổng quan NR V2X Mode 2, cơ chế lựa chọn và giữ tài nguyên, các hướng cải tiến; xác định khoảng trống",
         "Nghiên cứu thủ tục lựa chọn tài nguyên dựa trên cảm nhận và SPS theo 3GPP; phân tích vai trò của xác suất giữ tài nguyên",
         "Nghiên cứu khái niệm và chỉ tiêu nền: độ mới thông tin, đặc trưng di động tương đối (có thể gồm thời gian tiếp xúc), phương pháp đánh giá V2X"],
        ["SB-SPS", "Sensing-Exclusion", "Resource-Keep-Probability-p", "Reselection-Counter", "AoI", "Predicted-Contact-Time"],
        ["LD19", "LD01", "LD05", "LD07", "LD08", "LD09"]),
    "ND2": ("Xây dựng và kiểm chứng mô hình mô phỏng", "MT1", "01/01/2027–28/02/2027", [],
        ["Xây dựng mô hình Mode 2 theo cấu hình tham chiếu đã công bố [1]",
         "Kiểm chứng: tái hiện ít nhất một kết quả đã công bố của [1]; phân tích sai khác và giới hạn trước khi dùng tiếp",
         "Bổ sung kịch bản di động thay đổi theo thời gian",
         "Xây dựng và kiểm tra riêng bộ đo tỷ lệ thời gian có thông tin đủ mới, kèm chỉ tiêu nhận gói; xác định rõ trường hợp chưa nhận được bản tin hợp lệ",
         "Chốt phạm vi đánh giá và ngưỡng độ mới trước đánh giá chính thức; tách dữ liệu chọn tham số khỏi dữ liệu đánh giá"],
        ["Model-Validation", "Mobility-Scenarios", "Fresh-Info-Ratio", "Evaluation-Scope", "Freshness-Threshold"],
        ["LD03", "LD17"]),
    "ND3": ("Khảo sát ảnh hưởng của tính di động và khả năng thích nghi của cơ chế duy trì tài nguyên", "MT2, MT3", "01/03/2027–15/04/2027", ["Q1"],
        ["Khảo sát ảnh hưởng của các điều kiện di động, trước hết với cấu hình giữ tài nguyên cố định làm mốc (trả lời [[Q1]])",
         "Phân tích liên hệ giữa đặc trưng di động tương đối, trạng thái liên lạc và hiệu quả lựa chọn, duy trì tài nguyên",
         "Khảo sát các hướng thích nghi; đánh giá khả thi theo thông tin đầu vào cần có, khả năng hiện thực, mức can thiệp vào cơ chế và điều kiện áp dụng. Thời gian tiếp xúc dự báo và điều chỉnh p là hướng có thể xét, không bắt buộc",
         "Tổng hợp, chọn phương án để đánh giá sâu nếu đủ điều kiện; nếu chưa khả thi, làm rõ nguyên nhân và giới hạn (trả lời phần khả thi của [[Q2]])"],
        ["Predicted-Contact-Time", "Contact-Indicator", "Resource-Keep-Probability-p", "Cross-Layer-Design"],
        ["LD10", "LD12", "LD13"]),
    "ND4": ("Đánh giá kết quả nghiên cứu và đề xuất định hướng cải tiến", "MT4", "16/04/2027–31/05/2027", ["Q2", "H1", "H2"],
        ["Đánh giá định lượng ảnh hưởng của điều kiện di động bằng cấu hình tham chiếu và chỉ tiêu thống nhất",
         "Nếu có phương án thích nghi đủ cơ sở: mô phỏng có đối chứng, đánh giá tác động, ưu nhược điểm và chi phí ([[Q2]], [[H1]], [[H2]])",
         "Tổng hợp kết quả, phân tích phạm vi áp dụng và giới hạn; đề xuất định hướng cải tiến dựa trên bằng chứng"],
        ["Baseline-Schemes", "Experimental-Design", "Non-Inferiority-Margin", "Fresh-Info-Ratio"],
        ["LD18"]),
}


def lk(name):
    return f"[[{CLAIM_NAME.get(name, name)}|{name}]]" if name in CLAIM_NAME else f"[[{name}]]"


def lks(names):
    return " · ".join(lk(n) for n in names) if names else "—"


def write_new(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 0:
        return False
    path.write_text(text, encoding="utf-8")
    return True


SOURCES_DV = f"""```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Trạng thái", findings AS "Kết quả chính"
FROM "{PAPERS_DV}"
WHERE ref AND contains(this.file.outlinks, file.link)
SORT ref ASC
```"""

USED_BY_DV = """```dataview
LIST
FROM [[]] AND !"02_Knowledge-Base/Paper-Notes"
SORT file.name ASC
```"""


def claim_note(c):
    code, short, text, src, role, sec, feeds, concepts = c
    return f"""---
type: claim
code: {code}
role: "{role}"
section: "{sec}"
verified: false
---
# {code} — {short}

> {text}

- **Vai trò trong lập luận:** {role}
- **Dùng ở mục đề cương:** {sec}
- **Nguồn:** {Ps(src)}
- **Dẫn tới:** {lks(feeds)}
- **Khái niệm:** {lks(concepts)}

## Bằng chứng từ tài liệu (tự cập nhật khi bạn điền ghi chú bài)
{SOURCES_DV}

## Kiểm tra khi đọc bài gốc
- [ ] Đối chiếu đúng ý tác giả — trang/mục:
- [ ] Đổi `verified: true` khi đã kiểm xong

## Ghi chú
"""


def concept_note(name, title, desc, src, rel):
    return f"""---
type: concept
scope: thesis
---
# {title}

{desc}

- **Nguồn:** {Ps(src) if src else "— (định nghĩa của đề tài)"}
- **Liên quan:** {lks(rel)}

## Tài liệu nguồn
{SOURCES_DV}

## Được dùng bởi (luận điểm, nội dung, giả thuyết)
{USED_BY_DV}

## Ghi chú của tôi
"""


def method_note(name, title, desc, src):
    return f"""---
type: method
---
# {title}

{desc}

- **Nguồn:** {Ps(src)}

## Tài liệu nguồn
{SOURCES_DV}

## Được dùng bởi
{USED_BY_DV}
"""


def rq_note(code, title, text, obj, contents, hyps):
    return f"""---
type: research-question
---
# {code} — {title}

> {text}

- **Mục tiêu tương ứng:** {obj}
- **Trả lời trong:** {lks(contents)}
- **Giả thuyết:** {lks(hyps)}
- **Xuất phát từ:** {lk("LD09")} · {lk("LD01")} · {lk("LD05")}

## Luận điểm dẫn tới câu hỏi này
{USED_BY_DV}

## Kết quả / câu trả lời (điền sau thực nghiệm)
"""


def content_note(code, title, obj, time, rqs, tasks, concepts, claims):
    t = "\n".join(f"- [ ] {x}" for x in tasks)
    return f"""---
type: content
objective: "{obj}"
period: "{time}"
---
# {code} — {title}

- **Mục tiêu:** {obj}
- **Thời gian:** {time}
- **Câu hỏi / giả thuyết:** {lks(rqs)}
- **Khái niệm & phương pháp:** {lks(concepts)}
- **Luận điểm sử dụng:** {lks(claims)}

## Công việc
{t}

## Nhật ký / kết quả
"""


HUB = f"""---
type: moc
---
# Bản đồ đề tài

**Nghiên cứu cơ chế duy trì liên lạc thích nghi theo tính di động giữa các UE trong mạng 5G NR Sidelink Mode 2**

Định nghĩa trung tâm: [[Contact-Maintenance]] · Cơ chế nền: [[Resource-Keep-Probability-p]] cố định · Hướng thích nghi tiềm năng (không bắt buộc): [[Predicted-Contact-Time]], điều chỉnh p · Chỉ tiêu: [[Fresh-Info-Ratio]]

```mermaid
flowchart TD
  ND1["ND1: Tổng quan & lý thuyết"] --> GAP["LD09: Khoảng trống<br/>vận tốc tương đối biến thiên"]
  LIT["Luận điểm LD01–LD08"] --> GAP
  GAP --> Q1["Q1: Di động thay đổi ảnh hưởng<br/>độ mới thông tin dưới p cố định?"]
  GAP --> Q2["Q2: Hướng thích nghi nào khả thi,<br/>có cải thiện so với p cố định?"]
  Q2 -.->|nếu chọn được phương án| H1["H1: Tăng tỷ lệ thông tin đủ mới<br/>khi di động thay đổi"]
  Q2 -.->|nếu chọn được phương án| H2["H2: Không thua kém quá biên<br/>khi không di động tương đối"]
  ND2["ND2: Mô hình, kiểm chứng, chỉ tiêu"] --> ND3
  Q1 --> ND3["ND3: Khảo sát & đánh giá khả thi"]
  Q2 --> ND3
  ND3 --> ND4["ND4: Đánh giá & định hướng cải tiến"]
  H1 --> ND4
  H2 --> ND4
  ND2 --> M["Chỉ tiêu: tỷ lệ thời gian<br/>thông tin đủ mới"]
  M -.-> H1
  M -.-> H2
```

## Mục tiêu
- **MT1** Xác lập cơ sở lý thuyết về lựa chọn và duy trì tài nguyên; xây dựng và kiểm tra mô hình mô phỏng → [[ND1]], [[ND2]]
- **MT2** Khảo sát, phân tích ảnh hưởng của điều kiện di động đến hiệu quả lựa chọn, duy trì tài nguyên và độ mới thông tin → [[Q1]], [[ND3]]
- **MT3** Đánh giá tính khả thi của các hướng thích nghi (ví dụ thời gian tiếp xúc dự báo, điều chỉnh p), làm cơ sở chọn phương án → [[Q2]], [[ND3]]
- **MT4** Đánh giá kết quả khảo sát và phương án được chọn (nếu có); xác định khả năng áp dụng, giới hạn, định hướng cải tiến → [[Q2]], [[H1]], [[H2]], [[ND4]]

## Câu hỏi & giả thuyết
[[Q1]] · [[Q2]] · [[H1]] · [[H2]]

## Nội dung
[[ND1]] · [[ND2]] · [[ND3]] · [[ND4]]

## Luận điểm theo vai trò
```dataview
TABLE WITHOUT ID file.link AS "Luận điểm", section AS "Mục", choice(verified, "✅", "⬜") AS "Đã kiểm"
FROM "02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim"
GROUP BY role
```

## Tài liệu → được dùng cho gì
```dataview
TABLE WITHOUT ID ref AS "#", file.link AS "Tài liệu", status AS "Đọc",
  filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis")) AS "Luận điểm",
  filter(file.inlinks, (l) => contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/")) AS "Khái niệm / PP"
FROM "{PAPERS_DV}"
WHERE ref
SORT ref ASC
```

## ⚠️ Tài liệu chưa được luận điểm hay khái niệm nào dùng
```dataview
LIST
FROM "{PAPERS_DV}"
WHERE ref AND length(filter(file.inlinks, (l) => contains(l.path, "Research-Synthesis") OR contains(l.path, "Concepts/") OR contains(l.path, "Methodologies/"))) = 0
SORT ref ASC
```

## ⚠️ Luận điểm chưa đối chiếu với bài gốc
```dataview
LIST
FROM "02_Knowledge-Base/Research-Synthesis"
WHERE type = "claim" AND verified != true
SORT file.name ASC
```
"""


def update_hypothesis(code):
    path = DIR_RQ / f"{code}.md"
    text, cond = HYP[code]
    extra = f"""**Phát biểu:** {text}

- **Thuộc câu hỏi:** [[Q2]]
- **Chỉ tiêu:** [[Fresh-Info-Ratio]]
- **Điều kiện kiểm định:** {cond} → [[Mobility-Scenarios]]
- **So với:** [[Baseline-Schemes]]{" · Biên: [[Non-Inferiority-Margin]]" if code == "H2" else ""}
- **Kiểm định trong:** [[ND4]]
- **Kết luận (điền sau ND4):** """
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\ntype: hypothesis\n---\n# {code}\n\n{extra}\n", encoding="utf-8")
        return "tạo mới"
    old = path.read_text(encoding="utf-8")
    placeholder = f"**Phát biểu:** (viết giả thuyết {code} tại đây)"
    if placeholder in old:
        path.write_text(old.replace(placeholder, extra), encoding="utf-8")
        return "đã điền phát biểu"
    return "đã có nội dung, giữ nguyên"


def main():
    if not R.is_dir():
        print("Không thấy thư mục Research/ - kiểm tra cấu trúc thư mục Research/")
        return
    n = {"claim": 0, "concept": 0, "method": 0, "rq": 0, "content": 0}
    for c in CLAIMS:
        n["claim"] += write_new(DIR_CLAIM / f"{CLAIM_NAME[c[0]]}.md", claim_note(c))
    for k, (t, d, s, rel) in CONCEPTS.items():
        n["concept"] += write_new(DIR_CONCEPT / f"{k}.md", concept_note(k, t, d, s, rel))
    for k, (t, d, s) in METHODS.items():
        n["method"] += write_new(DIR_METHOD / f"{k}.md", method_note(k, t, d, s))
    for k, v in RQS.items():
        n["rq"] += write_new(DIR_RQ / f"{k}.md", rq_note(k, *v))
    for k, v in CONTENTS.items():
        n["content"] += write_new(DIR_DESIGN / f"{k}.md", content_note(k, *v))
    hub = write_new(DIR_DESIGN / "Project-Map.md", HUB)
    print(f"Luận điểm   : {n['claim']}/{len(CLAIMS)} mới")
    print(f"Khái niệm   : {n['concept']}/{len(CONCEPTS)} mới")
    print(f"Phương pháp : {n['method']}/{len(METHODS)} mới")
    print(f"Câu hỏi     : {n['rq']}/{len(RQS)} mới")
    print(f"Nội dung    : {n['content']}/{len(CONTENTS)} mới")
    for h in HYP:
        print(f"{h}          : {update_hypothesis(h)}")
    print(f"Bản đồ đề tài: {'tạo mới' if hub else 'đã có, giữ nguyên'}")
    print("\nMở: Research/01_Projects/NR-Sidelink-Mode2-Thesis/02_Research-Design/Project-Map.md")


if __name__ == "__main__":
    main()
