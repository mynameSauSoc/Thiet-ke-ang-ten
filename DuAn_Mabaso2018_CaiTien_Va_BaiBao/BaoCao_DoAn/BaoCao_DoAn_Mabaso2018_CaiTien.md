---
title: Thiết kế, mô phỏng HFSS 2020 R1 và cải tiến ăng-ten patch băng kép cấu trúc DGS cho ứng dụng Bluetooth (2.4 GHz) và WLAN (5.8 GHz)
school: ĐẠI HỌC BÁCH KHOA HÀ NỘI
faculty: TRƯỜNG ĐIỆN - ĐIỆN TỬ
department: Khoa Kỹ thuật Truyền thông
major: Kỹ thuật Điện tử - Viễn thông
course: Đồ án chuyên ngành / Nghiên cứu Anten & Siêu cao tần
authors: Nhóm nghiên cứu Anten & RF
advisor: Bộ môn Kỹ thuật Siêu cao tần & Anten
city: Hà Nội
year: 2026
doc_type: BÁO CÁO ĐỒ ÁN KỸ THUẬT
preset: hust
---

# Lời cảm ơn

Nhóm thực hiện xin trân trọng cảm ơn các thầy cô thuộc chuyên ngành Kỹ thuật Anten và Siêu cao tần đã hướng dẫn phương pháp phân tích bài báo khoa học, xây dựng mô hình điện từ toàn sóng (full-wave EM simulation) trên ANSYS HFSS 2020 R1 và phản biện nghiêm túc các giả thiết kỹ thuật qua nhiều vòng thẩm định độc lập. Mọi số liệu mô phỏng trong báo cáo này đều được trích xuất trực tiếp từ tập tin .csv, conv.txt, mesh.txt và profile.txt sau khi giải hội tụ thực tế, bảo đảm tính minh bạch và khả năng tái lập.

# Tóm tắt

Báo cáo tái dựng mô hình ăng-ten patch băng kép cấu trúc mặt đất khuyết (DGS) của Mabaso và Kumar (*IJMOT*, 2018) trên ANSYS HFSS 2020 R1 (bản tái dựng — cấu hình **V11**: f₁ = 2.370 GHz lệch 0.22% so với CST; f₂ = 5.510 GHz sát đỉnh đo VNA ≈ 5.476 GHz) và đề xuất phiên bản cải tiến khắc phục sáu hạn chế kỹ thuật của thiết kế gốc.

Mô hình cải tiến dùng đế FR-4 dày 1.6 mm (εᵣ = 4.4, tan δ = 0.02), giữ kích thước mạch 50 × 50 mm, thu nhỏ patch xuống 23.5 × 23.5 mm (-11.6% diện tích), tinh chỉnh ba khe DGS (YB = -5.97 mm) và giữ nguyên đầu dò tại (-1.0, 6.5) mm. Quá trình giải đạt hội tụ tại Pass 8/12 (27,877 phần tử tứ diện, ΔS = 0.01458).

Hai băng thông trở kháng (|S₁₁| ≤ -10 dB) đạt BW₁ = 107.09 MHz (2.3882–2.4953 GHz, FBW = 4.39%) và BW₂ = 186.78 MHz (5.7104–5.8971 GHz, FBW = 3.22%), phủ 100.0% Bluetooth (2.400–2.4835 GHz, biên dư +11.78 / +11.82 MHz) và 100.0% WLAN 5.8 GHz (5.725–5.875 GHz, biên dư +14.65 / +22.13 MHz). Tại tâm hai băng, độ lợi thực đạt 3.65 dBi (ηrad = 69.36%, XPD = 30.33 dB) và 6.02 dBi (ηrad = 64.79%, XPD = 36.18 dB trên E-plane). Đối chứng trên đế Rogers RO4003C (εᵣ = 3.55, tan δ = 0.0027) nâng ηrad lên 92.43% (5.03 dBi) và 95.69% (7.68 dBi).

# Mục lục

# Danh mục hình vẽ

# Danh mục bảng biểu

# Danh mục ký hiệu và chữ viết tắt

- **CST** (*Computer Simulation Technology*): Phần mềm mô phỏng điện từ dựa trên kỹ thuật tích phân hữu hạn.
- **DGS** (*Defected Ground Structure*): Cấu trúc mặt đất khuyết.
- **FBR** (*Front-to-Back Ratio*): Tỷ số bức xạ trước/sau (dB).
- **FBW** (*Fractional Bandwidth*): Băng thông tương đối (%).
- **FEM** (*Finite Element Method*): Phương pháp phần tử hữu hạn (ANSYS HFSS).
- **FIT** (*Finite Integration Technique*): Kỹ thuật tích phân hữu hạn (CST Microwave Studio).
- **HFSS** (*High Frequency Structure Simulator*): Phần mềm mô phỏng điện từ toàn sóng 3D của ANSYS.
- **HPBW** (*Half-Power Beamwidth*): Độ rộng búp sóng nửa công suất (-3 dB).
- **ISM** (*Industrial, Scientific and Medical*): Băng tần công nghiệp, khoa học và y tế miễn giấy phép.
- **PTFE** (*Polytetrafluoroethylene*): Vật liệu điện môi Teflon dùng trong đầu nối đồng trục.
- **RP-SMA**: Đầu nối đồng trục SMA đảo cực (*Reverse Polarity SubMiniature version A*).
- **SLL** (*Side Lobe Level*): Mức búp phụ so với búp chính (dB).
- **SMA** (*SubMiniature version A*): Đầu nối đồng trục cao tần chuẩn 50 Ω.
- **TLM** (*Transmission Line Model*): Mô hình đường truyền phân tích ăng-ten vi dải.
- **VNA** (*Vector Network Analyzer*): Máy phân tích mạng vectơ đo tham số tán xạ S.
- **VSWR** (*Voltage Standing Wave Ratio*): Tỷ số sóng đứng điện áp.
- **XPD** (*Cross-Polarization Discrimination*): Độ phân biệt phân cực chéo (dB).
- **εᵣ**: Hằng số điện môi tương đối của vật liệu nền.
- **tan δ**: Hệ số tổn hao điện môi (góc tổn hao).
- **λ₀**: Bước sóng trong không gian tự do (m).

[[PAGEBREAK]]

# Tổng quan đề tài và phân tích bài báo gốc

Chương này trình bày tổng quan về nhu cầu thiết kế ăng-ten patch băng kép cấu trúc DGS, phân tích định lượng bài báo gốc và xác định phạm vi nghiên cứu. Cụ thể, mục 1.1 nêu bối cảnh đề tài, mục 1.2 chỉ ra sáu lỗ hổng kỹ thuật trong bài báo gốc, mục 1.3 xác lập mục tiêu và mục 1.4 tóm lược bố cục báo cáo.

## Bối cảnh và lý do chọn đề tài

Các thiết bị truyền thông không dây hiện đại (IoT, thiết bị đeo, điểm truy cập Wi-Fi) thường tích hợp đồng thời nhiều chuẩn vô tuyến hoạt động ở các dải tần tách biệt như **Bluetooth (2.400–2.4835 GHz)** và **WLAN 5.8 GHz (5.725–5.875 GHz)** [1], [2]. Việc bố trí nhiều ăng-ten đơn băng rời rạc làm tăng kích thước mạch in, chi phí chế tạo và gây tương hỗ điện từ (*mutual coupling*). Vì vậy, ăng-ten patch vi dải băng kép sử dụng một phần tử bức xạ duy nhất trên đế FR-4 giá thành thấp kết hợp **cấu trúc mặt đất khuyết (DGS)** là giải pháp phù hợp nhờ cấu trúc phẳng (*low profile*), dễ gia công PCB hai lớp và khả năng thu nhỏ kích thước điện [3]–[5].

## Phân tích bài báo gốc và 6 lỗ hổng kỹ thuật

Bài báo gốc của M. Mabaso và P. Kumar (*IJMOT*, Vol. 13, No. 5, pp. 393–400, Sept. 2018) [1] đề xuất patch vuông 25 × 25 mm trên đế FR-4 (εᵣ = 4.4, h = 1.5 mm), ground 50 × 50 mm, tiếp điện đồng trục tại (-1.0, 6.5) mm và khoét 3 khe DGS (2 khe chữ nhật 20 × 3 mm, 1 khe elip c = 5 mm, d = 3 mm). Quá trình rà soát độc lập phát hiện **6 lỗ hổng kỹ thuật** được tổng hợp tại Bảng 1.1.

Table: Tổng hợp 6 lỗ hổng kỹ thuật phát hiện trong bài báo gốc Mabaso & Kumar (2018)
| STT | Lỗ hổng kỹ thuật | Bằng chứng định lượng trong bài báo | Hệ quả kỹ thuật |
|---|---|---|---|
| 1 | Thiếu tọa độ (x, y) 3 khe DGS và tan δ của FR-4 | Table 1 [1] bỏ sót tọa độ tâm Slot A, B, C; không ghi rõ c, d là bán trục hay trục toàn phần; thiếu tan δ | Không thể tái lập chính xác mô hình; dự báo sai hiệu suất thực tế |
| 2 | Hụt nặng hai băng tần ISM thương mại | Băng 1 mô phỏng 2.3236–2.4065 GHz (**chỉ phủ 7.8% Bluetooth**, hụt **92.2%**); băng 2 5.7995–5.9616 GHz (**chỉ phủ 50.3% WLAN**, hụt **49.7%**) | Không đáp ứng tiêu chuẩn thương mại dù tiêu đề và kết luận khẳng định đạt |
| 3 | Lệch mô phỏng so với đo đạc lớn ở băng 5.8 GHz | Fig. 4 [1]: đỉnh đo VNA tụt về **≈ 5.476 GHz** (lệch **-405 MHz / -6.9%** so với CST 5.881 GHz), mũi khoan SMA lệch 1.3 → 1.5 mm | Tác giả đánh giá quá lạc quan (“little shift”), thiếu phân tích dung sai |
| 4 | Thiếu *Design Evolution* và *Parametric Study* | Kết luận nhắc phân tích tham số nhưng bài không có đồ thị tách vai trò từng khe A, B, C hay phân bố dòng | Không minh chứng được cơ chế vật lý sinh băng kép và tách kênh |
| 5 | Bất nhất số liệu, nhãn và đơn vị trong các bảng | Fig. 5(b) dán nhầm “(a) H-plane”; Table 2 ghi “Side lobe label” (SLL = -0.6 / -0.9 dB); Table 3 thừa ngoặc "5.9 GHz)" | Gây hiểu sai đặc tính búp phụ và độ chặt chẽ phản biện |
| 6 | Thiếu Realized Gain, Co-pol/Cross-pol và chuẩn hóa Table 4 | Fig. 7 vẽ Gain tăng trơn ngay cả khi S₁₁ ≈ -0.3 dB; Table 4 chỉ so diện tích **patch**, không tính **ground**, không quy đổi λ₀, thiếu FBW | Che giấu tổn hao phản xạ và thổi phồng mức độ nhỏ gọn |

## Mục tiêu, phạm vi và phương pháp tiếp cận

Đồ án đặt ra 5 mục tiêu định lượng rõ ràng:
1. Tái dựng trung thực tái dựng gốc (V11) trên ANSYS HFSS 2020 R1 với 100% kích thước Table 1, giải thích sự khớp cả mô phỏng CST (f₁ = 2.370 GHz) lẫn thực nghiệm VNA (f₂ = 5.510 GHz).
2. Chứng minh cơ chế vật lý từng nhóm khe DGS thông qua mô phỏng thật **Design Evolution 3 bước (Ant.1 → Ant.2 → Ant.3)** và **Parametric Sweep** (YB, Lp).
3. Thiết kế bản cải tiến trên **FR-4 thương mại 1.6 mm** (εᵣ = 4.4, tan δ = 0.02) nhằm **phủ kín 100.0%** Bluetooth (2.400–2.4835 GHz) và **100.0%** WLAN 5.8 GHz (5.725–5.875 GHz) với biên dự phòng cân đối hai đầu, không xuất hiện hài giả trong 2.6–5.6 GHz.
4. Kiểm chứng toàn diện S₁₁, biểu đồ Smith và Zin(f), Directivity/GainTotal/RealizedGain, ηrad/ηtotal, giản đồ cực **Co-pol và Cross-pol**, góc cực đại 3D, chuẩn hóa Table 4 (Patch, Ground, FBW) và giới hạn Chu-Harrington.
5. Định lượng rủi ro dung sai lô mạch **εᵣ ∈ {4.3, 4.4, 4.5}** và chạy mô hình đối chứng thật trên đế cao tần **Rogers RO4003C (εᵣ = 3.55, tan δ = 0.0027)**.

## Bố cục báo cáo

Báo cáo gồm năm chương chính. Chương 1 trình bày bối cảnh, phân tích sáu lỗ hổng của bài báo gốc và xác định năm mục tiêu nghiên cứu. Chương 2 hệ thống hóa cơ sở lý thuyết đường truyền (TLM), cơ chế sóng chậm của DGS và giới hạn băng thông Chu-Harrington. Chương 3 mô tả quy trình thiết kế mô hình HFSS 2020 R1, tiến hóa thiết kế ba bước và khảo sát tham số. Chương 4 trình bày kết quả mô phỏng toàn sóng, đối chiếu chuẩn hóa với các công trình trước và đánh giá dung sai vật liệu. Chương 5 tổng kết kết quả theo từng mục tiêu, nêu hạn chế và hướng phát triển.

Tóm lại, Chương 1 đã xác định rõ bài toán kỹ thuật và năm mục tiêu định lượng cần giải quyết. Chương tiếp theo trình bày cơ sở lý thuyết ăng-ten vi dải và cơ chế vật lý của cấu trúc DGS.

# Cơ sở lý thuyết và giải mã vật lý cấu trúc DGS

Chương này trình bày nền tảng lý thuyết phục vụ phân tích và cải tiến ăng-ten patch băng kép. Cụ thể, mục 2.1 nêu mô hình đường truyền (TLM), mục 2.2 giải thích cơ chế sóng chậm của DGS và mục 2.3 trình bày quan hệ độ lợi thực cùng giới hạn băng thông Chu-Harrington.

## Mô hình đường truyền (TLM) cho ăng-ten patch chữ nhật

Theo lý thuyết ăng-ten vi dải của Balanis và Garg [2], [6], đối với patch hoạt động ở mode cơ bản TM₀₁ (kích thích dọc trục Y bởi đầu dò tại xf = -1.0 mm, yf = +6.5 mm, phân cực tuyến tính E ∥ Y) trên đế điện môi hằng số εᵣ, bề dày h, chiều rộng bức xạ W được xác định theo (2.1):

$$ W = (c_0 / (2f_r)) · √(2 / (ε_r + 1)) $$ {#eq}

Trong đó: c₀ = 3 × 10⁸ m/s là vận tốc ánh sáng trong chân không; fᵣ (Hz) là tần số cộng hưởng thiết kế; εᵣ (không thứ nguyên) là hằng số điện môi tương đối của vật liệu nền; W (m) là chiều rộng cạnh bức xạ của patch.

Hằng số điện môi hiệu dụng εᵣeff, độ kéo dài hiệu dụng mỗi biên ΔL do trường rìa và chiều dài vật lý thực L lần lượt được xác định theo (2.2)–(2.4):

$$ ε_{reff} = (ε_r + 1)/2 + ((ε_r - 1)/2) · (1 + 12h/W)^{-1/2} $$ {#eq}

$$ ΔL = 0.412h · \frac{(ε_{reff} + 0.3)(W/h + 0.264)}{(ε_{reff} - 0.258)(W/h + 0.8)} $$ {#eq}

$$ L = c_0 / (2f_r √(ε_{reff})) - 2ΔL $$ {#eq}

Trong đó: εᵣeff (không thứ nguyên) là hằng số điện môi hiệu dụng; h (m) là bề dày đế điện môi; ΔL (m) là độ kéo dài hiệu dụng mỗi biên do hiệu ứng trường rìa; L (m) là chiều dài vật lý thực của patch. Áp dụng cho FR-4 (εᵣ = 4.4, h = 1.5 mm) tại fᵣ = 2.40 GHz thu được patch không DGS cần kích thước 38.04 × 29.48 mm. Ngược lại, patch vuông **23.5 × 23.5 mm** trên FR-4 1.6 mm không khoét DGS cộng hưởng tại **f₁ = 2.930 GHz** (được xác nhận bằng mô phỏng HFSS ở mục 3.3).

## Cơ chế sóng chậm và mạch tương đương của DGS

Khi khoét các khe chữ nhật (Slot A, B) và elip (Slot C) trên mặt phẳng đất dưới cạnh patch, dòng điện hồi tiếp đi vòng quanh biên khe, làm tăng **điện cảm nối tiếp Ldgs**, trong khi khe hở tích lũy **điện dung song song Cdgs**, tạo thành mạch cộng hưởng RLC song song mắc nối tiếp trên đường truyền [5]. Trở kháng tương đương của khe DGS được xác định theo (2.5):

$$ Z_{DGS}(ω) = (1/R_{dgs} + jωC_{dgs} + 1/(jωL_{dgs}))^{-1} $$ {#eq}

Trong đó: ω = 2πf (rad/s) là tần số góc; Rdgs (Ω) là điện trở tổn hao đặc trưng cho bức xạ và tổn hao dẫn/điện môi; Ldgs (H) là điện cảm tương đương do đường dòng hồi tiếp kéo dài; Cdgs (F) là điện dung ký sinh tích lũy qua khe hở.

Nhờ **hiệu ứng sóng chậm** (*slow-wave effect*), tần số cộng hưởng f₁ của patch 23.5 × 23.5 mm giảm **490 MHz** từ 2.930 GHz xuống **2.440 GHz** (thu nhỏ kích thước điện patch còn 0.191λ₀ × 0.191λ₀), đồng thời duy trì hài bậc cao quanh 5.80 GHz. Bức xạ rò qua mặt sau (-Z) của khe DGS làm giảm tỷ số trước/sau (FBR) và gây nghiêng hoặc chẻ búp ở tần số cao.

## Độ lợi thực, phân cực chéo và giới hạn Chu-Harrington

Mối liên hệ giữa độ định hướng D, độ lợi tổng G và **độ lợi thực Greal** được biểu diễn theo (2.6):

$$ G_{real} = η_{total} · D = η_{rad} · (1 - |S_{11}|^2) · D $$ {#eq}

Trong đó: Greal (tuyến tính hoặc dBi) là độ lợi thực đã kể đến tổn hao phản xạ; ηtotal (tỷ lệ không thứ nguyên) là hiệu suất tổng; ηrad (tỷ lệ không thứ nguyên) là hiệu suất bức xạ; |S₁₁| là biên độ hệ số phản xạ tại cổng; D là độ định hướng cực đại.

Với bán kính hình cầu ngoại tiếp toàn bo mạch a = √(25² + 25² + (h/2)²) = 35.36 mm, hệ số phẩm chất Chu-Harrington tối thiểu QChu và băng thông tương đối cực đại ứng với VSWR = 2 được xác định lần lượt theo (2.7) và (2.8):

$$ Q_{Chu} = 1/(ka)^3 + 1/(ka) $$ {#eq}

$$ FBW_{max} ≈ 1 / (√2 · Q_{Chu}) $$ {#eq}

Trong đó: k = 2π/λ₀ (rad/m) là số sóng trong không gian tự do; a (m) là bán kính hình cầu ngoại tiếp nhỏ nhất chứa toàn bộ cấu trúc bức xạ; QChu (không thứ nguyên) là hệ số phẩm chất giới hạn dưới; FBWmax (tỷ lệ hoặc %) là băng thông tương đối cực đại ứng với tiêu chuẩn phối hợp trở kháng VSWR = 2.

Tại 2.44 GHz (λ₀ = 122.87 mm), ka = 1.808 > 1, QChu = 0.722, FBWChu = 97.9%. Như vậy thiết kế **không thuộc nhóm ăng-ten nhỏ về điện** (ka < 1); băng thông thực tế bị giới hạn bởi chiều dày đế mỏng (h/λ₀ = 0.013) và hệ số phẩm chất Q cao của hốc vi dải phẳng.

Tóm lại, Chương 2 đã thiết lập các phương trình (2.1)–(2.8) làm cơ sở tính toán và lý giải vật lý. Chương tiếp theo trình bày quy trình dựng mô hình HFSS 2020 R1, tiến hóa thiết kế và khảo sát tham số.

# Thiết kế, tiến hóa cấu trúc và khảo sát tham số trên HFSS 2020 R1

Chương này trình bày quy trình dựng mô hình toàn sóng trên ANSYS HFSS 2020 R1 và phân tích vai trò từng phần tử DGS. Cụ thể, mục 3.1 mô tả phép đo ngược tọa độ và cổng tiếp điện đồng trục, mục 3.2 so sánh hình học bản cải tiến với bản tái dựng gốc, mục 3.3 trình bày tiến hóa thiết kế ba bước và mục 3.4 phân tích khảo sát tham số.

## Phép đo ngược tọa độ DGS và mô hình Wave Port đồng trục

Từ bản vẽ Fig. 1(b) và ảnh mạch thật Fig. 3(a)–(b) [1], hai mũi tên c, d xuất phát từ tâm elip ra biên khẳng định c = 5 mm, d = 3 mm là **bán trục** (toàn phần 10 × 6 mm). Đầu nối đồng trục RP-SMA được dựng đầy đủ gồm lõi đồng ri = 0.65 mm, vòng điện môi PTFE (ro = 2.335 mm, εᵣ = 2.1, tan δ = 0.0002 [SUY LUẬN]), vỏ bọc và nắp bích PEC đỡ cổng Wave Port. Trở kháng đặc tính của đường đồng trục được tính theo (3.1):

$$ Z_0 = (60 / √2.1) · ln(2.335 / 0.65) = 52.95 Ω $$ {#eq}

Trong đó: Z₀ (Ω) là trở kháng đặc tính của đường đồng trục tiếp điện; ri = 0.65 mm là bán kính lõi đồng trong; ro = 2.335 mm là bán kính trong của vỏ bọc ngoài; εᵣ = 2.1 là hằng số điện môi của lớp PTFE.

Cổng được chuẩn hóa về RenormImp = 50 Ω. Hai mặt đồng Patch và Ground sử dụng biên **2D Finite Conductivity (copper, σ = 5.8 × 10⁷ S/m)** không bật SolveInside, AirPad = 38 mm (≥ λ₀/4 tại 2.0 GHz), giúp hội tụ chính xác trong giới hạn an toàn (Adaptive 1.121 GB, Sweep 3.563 GB, dưới 3.6 GB RAM trên máy 8 GB).

## Cấu trúc cải tiến so với bản tái dựng gốc (V11)

Bảng 3.1 và Hình 3.1 đối chiếu toàn bộ thông số hình học chính xác giữa bản tái dựng gốc (V11) và bản cải tiến.

Table: So sánh thông số hình học và vật liệu: bản tái dựng gốc (V11) và bản cải tiến
| Thông số | Bản tái dựng gốc (V11) | Bản cải tiến | Cơ sở vật lý của thay đổi |
|---|---|---|---|
| Đế điện môi FR-4 (εᵣ / tan δ) | 4.4 / 0.02 [SL] | 4.4 / 0.02 | Giữ nguyên vật liệu giá thành thấp |
| Bề dày đế h (mm) | 1.5 (phi tiêu chuẩn) | **1.6 (chuẩn thương mại)** | Mở rộng băng thông và sẵn xưởng PCB |
| Kích thước Ground Lg × Wg (mm) | 50 × 50 | 50 × 50 | Không tăng kích thước tổng bo mạch |
| Kích thước Patch Lp × Wp (mm) | 25 × 25 (625 mm²) | **23.5 × 23.5 (552.25 mm²)** | Giảm **11.6%** diện tích patch, đưa f₂ về 5.80 GHz |
| Tọa độ Feed (xf, yf) (mm) | (-1.0, 6.5) | **(-1.0, 6.5)** | Giữ nguyên Table 1, nâng Re(Zin) mở rộng BW₁ lên 107.09 MHz |
| Khe dọc Slot A (3 × 20 mm) | tâm (-18.5, 9.0) | tâm **(-19.0, 10.0)** | Giảm ghép ký sinh không mong muốn |
| Khe ngang Slot B (20 × 3 mm) | tâm (-10.0, -7.6) | tâm **(-10.0, -5.97)** | Cân đối hai đầu Bluetooth (+11.78 / +11.82 MHz) |
| Khe elip Slot C (c = 5, d = 3 mm) | tâm (13.5, 0.0), xoay 0° | tâm **(12.5, 0.0), xoay 90°** | Gộp đơn đỉnh tại 5.80 GHz, loại bỏ mode ngoài dải |

![So sánh hình học và mặt cắt đứng giữa bản tái dựng gốc (V11) và bản cải tiến (đầy đủ tọa độ)](figs/fig01_so_sanh_hinh_hoc.png){width=14.2}

Như thể hiện ở Hình 3.1, mặt bằng tổng thể 50 × 50 mm và vị trí đầu dò đồng trục (-1.0, 6.5) mm được giữ nguyên so với thiết kế gốc để thuận tiện lắp đặt cơ khí. Thay đổi chính tập trung ở việc giảm kích thước patch xuống 23.5 × 23.5 mm, tăng nhẹ độ dày đế lên chuẩn 1.6 mm và xoay khe elip Slot C một góc 90° nhằm điều chỉnh trực tiếp đáp ứng cộng hưởng băng cao.

## Tiến hóa thiết kế (Design Evolution: Ant.1 → Ant.2 → Ant.3)

Để khắc phục lỗ hổng số 4 của bài báo gốc, nhóm thực hiện mô phỏng HFSS tách riêng vai trò từng nhóm khe DGS trên cùng kích thước Patch = 23.5 × 23.5 mm, FR-4 1.6 mm. Kết quả được trình bày ở Hình 3.2 và Bảng 3.2.

![Quá trình tiến hóa thiết kế (Design Evolution): Ant.1 (patch trơn), Ant.2 (+Slot A, B) và Ant.3 (+Slot C, bản cải tiến)](figs/fig02_design_evolution.png){width=13.8}

Table: Tổng hợp định lượng quá trình tiến hóa thiết kế (Design Evolution) trên HFSS 2020 R1
| Cấu hình | Mô tả cấu trúc | f₁ / S₁₁ (GHz / dB) | BW₁ (MHz) | f₂ / S₁₁ (GHz / dB) | BW₂ (MHz) | Phủ BT / WLAN |
|---|---|---|---|---|---|---|
| **Ant.1** | Patch trơn, không DGS | 2.930 / -13.21 | 76.0 | 5.830 / -22.03 | 171.4 | 0.0% / 87.8% |
| **Ant.2** | Patch + Slot A, B (không C) | 2.470 / -31.99 | 102.1 | 5.840 / -42.67 | 189.3 | 73.0% / 85.0% |
| **Ant.3** | **Bản cải tiến (Đề xuất)** (+Slot C, YB = -5.97, Yf = 6.5) | **2.440 / -33.18** | **107.09** | **5.800 / -20.49** | **186.78** | **100.0% / 100.0%** |

Kết quả chỉ rõ vai trò vật lý từng khối: cặp khe **Slot A + Slot B** tạo hiệu ứng sóng chậm rõ rệt kéo f₁ từ 2.930 xuống 2.470 GHz (Δf₁ = -460 MHz) và nới BW₁ thêm 34%, nhưng cả hai chuẩn ISM vẫn hụt biên dưới. Việc bổ sung khe elip **Slot C** xoay 90° tại (12.5, 0.0) tiếp tục dịch f₁ xuống 2.440 GHz (-30 MHz) và f₂ xuống 5.800 GHz (-40 MHz), đưa độ phủ cả hai băng đạt **100.0%**.

## Khảo sát tham số (Parametric Study: YB và Lp)

Hình 3.3 và Bảng 3.3 trình bày hai phép quét tham số hệ thống trên HFSS 2020 R1:
- **Quét vị trí khe ngang YB ∈ {-5.4, -5.8, -5.9, -5.97, -6.4} mm:** f₁ dịch gần tuyến tính từ 2.400 lên 2.470 GHz (**Δf₁/ΔYB ≈ 70 MHz/mm**), trong khi **f₂ gần như cố định tại 5.80–5.81 GHz**. Điều này cho thấy khả năng **điều khiển độc lập tần số băng thấp** (*decoupled tuning*), thuận lợi khi tối ưu thực tế. *(Riêng bản đề xuất kết hợp YB = -5.97 mm với Yf = 6.5 mm theo đúng Table 1 để nâng nhẹ Re(Zin) ở biên trên, nới BW₁ lên 107.09 MHz và cân đối biên dư +11.78 / +11.82 MHz.)*
- **Quét kích thước patch vuông Lp = Wp ∈ {22.5, 23.5, 24.5} mm:** f₁ dịch **-115 MHz/mm** và f₂ dịch **-240 MHz/mm**. Khi Lp = 24.5 mm bắt đầu xuất hiện mode thứ ba tại 6.410 GHz, giải thích nguyên nhân patch lớn 25 mm của bài báo gốc có mode 6.26 GHz.

![Khảo sát tham số (Parametric Study) trên HFSS 2020 R1: (a) quét vị trí khe Slot B (YB); (b) quét kích thước Patch (Lp = Wp)](figs/fig03_parametric_sweep.png){width=14.2}

Table: Kết quả khảo sát độ nhạy tham số YB và Lp trên HFSS 2020 R1
| Tham số quét | Giá trị (mm) | f₁ (GHz) / S₁₁ (dB) | BW₁ (MHz) | f₂ (GHz) / S₁₁ (dB) | Phủ BT / WLAN |
|---|---|---|---|---|---|
| YB (Lp = 23.5) | -5.4 | 2.400 / -29.40 | 103.8 | 5.810 / -21.82 | 68.2% / 100.0% |
| YB (Lp = 23.5) | -5.8 | 2.430 / -26.61 | 104.4 | 5.810 / -21.42 | 100.0% / 100.0% |
| YB (Lp = 23.5) | -5.9 | 2.440 / -25.49 | 104.4 | 5.810 / -21.55 | 100.0% / 100.0% |
| **YB (Đề xuất, Yf = 6.5)** | **-5.97** | **2.440 / -33.18** | **107.09** | **5.800 / -20.49** | **100.0% / 100.0%** |
| YB (Lp = 23.5) | -6.4 | 2.470 / -27.02 | 103.6 | 5.800 / -20.89 | 76.8% / 100.0% |
| Lp (YB = -5.9) | 22.5 | 2.560 / -33.51 | 113.4 | 6.050 / -19.93 | 0.0% / 0.0% |
| Lp (YB = -5.9) | 24.5 | 2.330 / -25.69 | 93.8 | 5.570 / -23.09 (f₃ = 6.41) | 0.0% / 0.0% |

Tóm lại, Chương 3 đã xây dựng hoàn chỉnh mô hình HFSS 2020 R1 và chứng minh vai trò của từng khe DGS qua mô phỏng tiến hóa và khảo sát tham số. Chương tiếp theo trình bày chi tiết kết quả mô phỏng toàn sóng, đối chiếu chuẩn hóa và phân tích dung sai vật liệu.

# Kết quả mô phỏng, đối chiếu chuẩn hóa và đánh giá vật liệu

Chương này trình bày các kết quả mô phỏng điện từ toàn sóng và đánh giá toàn diện hiệu năng ăng-ten. Cụ thể, mục 4.1 kiểm chứng độ hội tụ và đặc tính phản xạ |S₁₁|, mục 4.2 phân tích biểu đồ Smith và trở kháng vào, mục 4.3 đánh giá độ lợi và hiệu suất trong hai dải ISM, mục 4.4 khảo sát giản đồ bức xạ cực, mục 4.5 đối chiếu chuẩn hóa với các công trình trước và mục 4.6 phân tích dung sai FR-4 cùng đế đối chứng Rogers RO4003C.

## Độ hội tụ lưới và đặc tính phản xạ |S₁₁|

Cả hai mô hình đều hội tụ theo tiêu chuẩn Max Mag. Delta S ≤ 0.025 trong 2 lượt liên tiếp. Đặc tính phản xạ |S₁₁| của hai cấu hình được trình bày ở Hình 4.1 và các thông số điện từ tổng hợp được đối chiếu ở Bảng 4.1:
- **Bản tái dựng gốc (V11):** Pass **7/12** (24,633 tetrahedra, ΔS = 0.01093, thời gian giải 328.6 s, RAM Adaptive 1.113 GB, Sweep 3.039 GB). Trong cửa sổ 2.0–6.0 GHz của bài báo, V11 cho đúng 2 đỉnh **2.370 GHz (-20.50 dB)** và **5.510 GHz (-34.73 dB)** — lệch 0.22% so với CST f₁ và lệch **0.62% (34 MHz)** so với **đỉnh đo VNA ≈ 5.476 GHz** trên Fig. 4. (Ngoài cửa sổ 6 GHz còn mode thứ ba tại 6.260 GHz, -21.70 dB.)
- **Bản cải tiến (YB = -5.97 mm, Yf = 6.5 mm):** Pass **8/12** (27,877 tetrahedra, ΔS = 0.01458, thời gian giải 403.0 s, RAM Adaptive 1.121 GB, Sweep 3.563 GB). Thiết kế phủ kín **100.0%** hai băng ISM với biên dư cân đối ở hai đầu Bluetooth (**+11.78 / +11.82 MHz**) và WLAN (**+14.65 / +22.13 MHz**), không xuất hiện hài giả dưới -10 dB trong dải chặn 2.6–5.6 GHz (đáy sâu nhất **-4.81 dB tại 5.600 GHz**).

![So sánh |S₁₁|: bản tái dựng gốc (V11) hụt băng ISM và bản cải tiến phủ kín 100% hai chuẩn ISM](figs/fig04_so_sanh_S11.png){width=14.2}

Table: Đối chiếu thông số điện từ toàn diện giữa bài báo gốc (CST/VNA), bản tái dựng gốc (V11) và bản cải tiến
| Chỉ số kỹ thuật | Bài báo gốc (CST / VNA) [1] | Tái dựng gốc (V11) | Bản cải tiến (Đề xuất) |
|---|---|---|---|
| Số Pass hội tụ / Tetrahedra | Không công bố | 7 / 24,633 (ΔS = 0.0109) | 8 / 27,877 (ΔS = 0.0146) |
| f₁ / f₂ (GHz) | CST: 2.365 / 5.881; VNA: ≈ 2.321 / ≈ 5.476 | **2.370 / 5.510** (f₃ = 6.260) | **2.440 / 5.800** (2 đỉnh sạch) |
| Đáy S₁₁ tại f₁ / f₂ (dB) | CST: -25.06 / -19.17; VNA: ≈ -19.5 / ≈ -17.2 | -20.50 / -34.73 | **-33.18 / -20.49** |
| BW₁ (-10 dB) (MHz / FBW) | 82.93 / 3.51% | 87.6 / 3.70% | **107.09 / 4.39%** (+22.2%) |
| BW₂ (-10 dB) (MHz / FBW) | 162.12 / 2.76% | 163.7 / 2.97% | **186.78 / 3.22%** (+14.1%) |
| Phủ Bluetooth 2.400–2.4835 | 7.8% (hụt 92.2%) | 17.3% (hụt 82.7%) | **100.0%** |
| Phủ WLAN 5.725–5.875 | 50.3% (hụt 49.7%) | 0.0% (hụt 100%) | **100.0%** |
| Peak Directivity f₁ / f₂ (dBi) | 5.1 / 7.923 | 5.34 / 7.73 | **5.25 / 7.92** |
| Peak GainTotal f₁ / f₂ (dBi) | 4.3 / 7.398 | 3.63 / 5.16 | **3.66 / 6.04** |
| Peak Realized Gain f₁ / f₂ (dBi) | Không báo cáo | 3.57 / 5.16 | **3.65 / 6.02** |
| Hiệu suất bức xạ ηrad (%) | 82.5–83.2 / 88.9 | 67.36 / 55.33 | **69.36 / 64.79** |
| Hiệu suất tổng ηtotal (%)* | 75.6–81.8 / 76.9–88.0 | 66.52 / 55.32 | **69.25 / 64.51** |
| Hài giả < -10 dB trong 2.6–5.6 GHz | Không | Có (5.51 GHz) | **Không** (đáy -4.81 dB) |

> Ghi chú (*): Hiệu suất tổng ηtotal = RadiatedPower / Pinc (1 W) trích trực tiếp từ cột RadiatedPower trong bảng AntParams_Low.csv và AntParams_High.csv của HFSS Discrete sweep.

## Biểu đồ Smith và trở kháng vào phức Zin(f)

Hình 4.2 thể hiện chất lượng phối hợp trở kháng trích trực tiếp từ Z(1,1): tại **2.44 GHz**, **Zin = 49.41 + j2.10 Ω** (gần thuần trở 50 Ω, vòng trở kháng nằm gọn trong vòng tròn VSWR = 2 trên toàn dải Bluetooth); tại **5.80 GHz**, **Zin = 60.25 + j1.88 Ω** (phần ảo gần 0 Ω, triệt tiêu phần lớn điện kháng dư).

![Biểu đồ Smith S₁₁ và trở kháng vào phức Zin(f) = Rin + jXin quanh 2.44 GHz và 5.80 GHz (bản cải tiến)](figs/fig05_smith_va_Zin.png){width=14.2}

## Độ lợi thực, hiệu suất và độ đồng đều trong hai dải ISM

Hình 4.3 và Bảng 4.2 cho thấy Peak Realized Gain phẳng trên toàn bộ cả hai chuẩn thương mại (dao động **0.28 dB** trên Bluetooth và **0.35 dB** trên WLAN 5.8 GHz), hiệu suất tổng luôn duy trì **≥ 60.12%** tại mọi biên dải.

![Độ lợi thực, độ định hướng và hiệu suất bức xạ/tổng của bản cải tiến trên hai băng ISM](figs/fig06_gain_directivity_eff.png){width=13.8}

Table: Chi tiết hiệu năng bản cải tiến tại biên và tâm hai chuẩn Bluetooth và WLAN 5.8 GHz
| Tần số (GHz) | Vai trò | S₁₁ (dB) | Dir. (dBi) | GainTotal (dBi) | RealizedGain (dBi) | ηrad (%) | ηtotal (%)* |
|---|---|---|---|---|---|---|---|
| 2.400 | Biên dưới Bluetooth | -12.03 | 5.23 | 3.63 | 3.39 | 69.25 | 65.51 |
| 2.440 | Tâm Bluetooth | -33.18 | 5.25 | 3.66 | 3.65 | 69.36 | 69.25 |
| 2.480 | Sát biên trên BT (-11.92 @ 2.4835) | -12.55 | 5.27 | 3.68 | 3.37 | 69.33 | 64.55 |
| 5.725 | Biên dưới WLAN 5.8 | -11.24 | 7.93 | 6.07 | 5.78 | 65.16 | 60.98 |
| 5.800 | Tâm WLAN 5.8 | -20.49 | 7.92 | 6.04 | 6.02 | 64.79 | 64.51 |
| 5.875 | Biên trên WLAN 5.8 | -11.90 | 7.87 | 5.93 | 5.66 | 63.96 | 60.12 |

> Ghi chú (*): Hiệu suất tổng ηtotal = RadiatedPower / Pinc (1 W) trích trực tiếp từ cột RadiatedPower trong bảng AntParams_Low.csv và AntParams_High.csv.

## Giản đồ bức xạ cực Co-pol và Cross-pol và góc cực đại 3D

Hình 4.4 biểu diễn thành phần đồng phân cực **Co-pol** và phân cực chéo **Cross-pol** (RealizedGainTheta và RealizedGainPhi), đồng thời thể hiện hiện tượng **xoay phân cực trực giao 90°** giữa hai băng tần:
- **Tại 2.44 GHz (mode TM₀₁ phân cực tuyến tính dọc trục Y, E ∥ Y):** Do đầu dò SMA đặt lệch theo trục +Y (xf = -1.0 mm, yf = +6.5 mm), đỉnh 3D đạt **3.65 dBi tại (θ = 0°, φ = 280°)** (chính diện thẳng góc).
  - **E-plane = mặt YZ (φ = 90°)**: Co-pol = RealizedGainTheta, Cross-pol = RealizedGainPhi, đồ thị thắt nút rõ ở θ = ±90°, **HPBW = 85.5°**, **XPD = 30.33 dB**, FBR = 4.11 dB.
  - **H-plane = mặt XZ (φ = 0°)**: Co-pol = RealizedGainPhi, Cross-pol = RealizedGainTheta, đồ thị rộng không thắt nút, **HPBW = 107.0°**, **XPD = 29.16 dB**, FBR = 4.08 dB.
- **Tại 5.80 GHz (mode bậc cao tải DGS bất đối xứng, xoay phân cực 90° sang trục X, E ∥ X):** Đỉnh 3D đạt **6.02 dBi tại (θ = 40°, φ = 190°)**.
  - **E-plane = mặt XZ (φ = 0°)**: Co-pol = RealizedGainTheta, búp sóng nghiêng góc θ = -40° đạt **5.84 dBi (HPBW = 52.0°, FBR = 9.82 dB, XPD = 36.18 dB)**.
  - **H-plane = mặt YZ (φ = 90°)**: Co-pol = RealizedGainPhi (XPD = 9.11 dB, FBR = 1.84 dB). *(Quy ước thống nhất cho cả 4 mặt cắt: FBR = GainTotal(θpeak) − GainTotal(θpeak ± 180°), trích trực tiếp từ Pattern_Low.csv và Pattern_High.csv.)* Hiện tượng nghiêng búp này nhất quán về vật lý với Table 2 bài báo gốc [1] (búp chính H-plane lệch sang 336°, SLL = -0.9 dB).

![Giản đồ bức xạ cực Co-pol và Cross-pol (Realized Gain, dBi) tại 2.44 GHz và 5.80 GHz (bản cải tiến)](figs/fig07_pattern_copol_xpol.png){width=14.4}

## Bảng so sánh chuẩn hóa kích thước điện (Patch & Ground) và FBW

Bảng 4.3 khắc phục lỗ hổng Table 4 bài báo gốc bằng cách bổ sung đồng thời **diện tích Patch (λ₀²)**, **diện tích tổng Ground (λ₀²)** và **băng thông tương đối FBW (%)**.

Table: So sánh chuẩn hóa kích thước điện theo λ₀ và FBW với các công trình trong Table 4 [1]
| Công trình | f₁ / f₂ (GHz) | f₂ / f₁ | λ₀ (mm) | Patch (λ₀²) | Ground (λ₀²) | FBW₁ / FBW₂ (%) | Gain đỉnh |
|---|---|---|---|---|---|---|---|
| Kumar & Bisht (2011) [7] | 3.42 / 3.73 | 1.09 | 87.7 | 0.0919 | — | — | D: 5.07 / 5.56 dBi |
| Ansal (2014) [4] | 3.40 / 5.50 | 1.62 | 88.2 | 0.0413 | — | — | 2.4 / 3.5 dBi |
| Eskandari (2017) [8] | 2.46 / 4.94 | 2.01 | 121.9 | 0.0085 | — | — | 2.31 / 3.9 dBi |
| Sofi (2014) [9] | 2.43 / 5.52 | 2.27 | 123.4 | 0.0207 | — | — | 2.05 / 4.52 dB |
| Ali & Chang (2015) [10] | 2.50 / 3.50 | 1.40 | 119.9 | 0.1305 | — | — | 6.7 / 5.1 dB |
| Walia (2014) [11] | 2.63 / 4.65 | 1.77 | 114.0 | 0.0315 | — | — | 2.4 / -2.2 dBi |
| Patel (2017) [12] | 2.40 / 5.50 | 2.29 | 124.9 | 0.0539 | — | — | 1.0 / 0.26 dBi |
| Rambe (2018) [13] | 1.80 / 2.40 | 1.33 | 166.6 | 0.0418 | — | — | 4.08 / 5.79 dBi |
| **Mabaso 2018 (CST)** | 2.365 / 5.881 | 2.49 | 126.8 | 0.0389 | 0.1555 | 3.51 / 2.76 | 4.3 / 7.4 dB |
| **Tái dựng gốc (V11) (HFSS)** | 2.370 / 5.510 | 2.32 | 126.5 | 0.0391 | 0.1562 | 3.70 / 2.97 | 3.57 / 5.16 dBi (RealG) |
| **Bản cải tiến (Đề xuất)** | **2.440 / 5.800** | **2.38** | **122.9** | **0.0366** | **0.1656** | **4.39 / 3.22** | **3.65 / 6.02 dBi (RealG)** |

Số liệu ở Bảng 4.3 cho thấy thiết kế cải tiến đạt diện tích patch nhỏ hơn so với bài báo gốc Mabaso 2018 (**0.0366 λ₀²** so với **0.0389 λ₀²**), trong khi giữ diện tích mặt đất tổng ở mức **0.1656 λ₀²** (phù hợp với thiết bị PCB nhỏ gọn) do tần số thiết kế băng thấp tăng từ 2.365 lên 2.440 GHz. Đáng chú ý, băng thông tương đối được cải thiện rõ rệt ở cả hai dải: FBW₁ tăng từ **3.51%** lên **4.39%** (+25.1% tương đối) và FBW₂ tăng từ **2.76%** lên **3.22%** (+16.7% tương đối). Đồng thời, độ lợi thực cực đại được báo cáo tường minh (**3.65 / 6.02 dBi**), vượt mức 3.57 / 5.16 dBi của bản tái dựng V11 và khắc phục việc bỏ sót tổn hao phản xạ trong nhiều công trình trước đó.

## Kiểm chứng dung sai εᵣ của FR-4 và đối chứng Rogers RO4003C

Hình 4.5 và Bảng 4.4 cung cấp bằng chứng HFSS chạy thực về độ nhạy vật liệu FR-4 và lợi ích nâng cấp sang đế cao tần Rogers RO4003C (εᵣ = 3.55, tan δ = 0.0027, h = 1.524 mm, Lp = Wp = 26.2 mm).

![Phân tích độ nhạy dung sai hằng số điện môi FR-4 (εᵣ ∈ {4.3, 4.4, 4.5}) và đối chứng nâng cấp Rogers RO4003C](figs/fig08_tolerance_er_va_RO4003C.png){width=14.2}

Table: Kiểm chứng dung sai εᵣ của FR-4 và đối chứng định lượng vật liệu Rogers RO4003C (HFSS 2020 R1)
| Cấu hình | Đế (εᵣ / tan δ / h) | f₁ / f₂ (GHz) | BW₁ / BW₂ (MHz) | Phủ BT / WLAN | ηrad f₁ / f₂ (%) | RealG f₁ / f₂ (dBi) |
|---|---|---|---|---|---|---|
| Tol. εᵣ = 4.3 | FR-4 (4.3 / 0.02 / 1.6) | 2.470 / 5.870 | 109.25 / 187.45 | 84.4% / 68.7% | — | — |
| **Đề xuất** | **FR-4 (4.4 / 0.02 / 1.6)** | **2.440 / 5.800** | **107.09 / 186.78** | **100.0% / 100.0%** | **69.36 / 64.79** | **3.65 / 6.02** |
| Tol. εᵣ = 4.5 | FR-4 (4.5 / 0.02 / 1.6) | 2.420 / 5.740 | 104.85 / 183.98 | 83.2% / 73.4% | — | — |
| **RO4003C (Lp = 26.2)** | **RO4003C (3.55 / 0.0027 / 1.524)** | **2.440 / 5.840** | **84.2 / 158.3** | Đối chứng hiệu suất | **92.43 / 95.69** | **5.03 / 7.68** |

Hai kết luận thực tiễn chính rút ra từ Bảng 4.4:
1. Khi εᵣ của FR-4 trôi **±0.1 (±2.3%)**, tần số dịch khoảng ±20–30 MHz ở băng 2.4 GHz và ±60–70 MHz ở băng 5.8 GHz, khiến độ phủ ISM giảm xuống **68.7–84.4%** (mức giảm đối xứng hai phía Bluetooth 84.4% và 83.2% nhờ biên dự phòng cân đối +11.78 / +11.82 MHz). Vì vậy, khi gia công hàng loạt cần đặt FR-4 kiểm soát εᵣ (TG150/TG170) hoặc chuyển sang vật liệu RF chuyên dụng.
2. Chuyển sang **Rogers RO4003C** (tan δ giảm 7.4 lần) nâng **ηrad** thêm **+23.07% tại 2.44 GHz (92.43%)** và **+30.90% tại 5.84 GHz (95.69%)**, đồng thời tăng **Peak Realized Gain** thêm **+1.38 dB (5.03 dBi)** và **+1.66 dB (7.68 dBi)**. Do tổn hao điện môi giảm mạnh nên hệ số Q tăng, làm băng thông RO4003C thu hẹp còn 84.2 / 158.3 MHz, minh họa rõ quy luật đánh đổi giữa hiệu suất/độ lợi và băng thông.

Tóm lại, Chương 4 đã kiểm chứng định lượng đầy đủ các chỉ tiêu điện từ, chuẩn hóa so sánh và đánh giá độ nhạy vật liệu. Chương tiếp theo tổng kết kết quả đạt được theo từng mục tiêu, nêu hạn chế và hướng phát triển.

# Tổng kết kết quả và hướng phát triển

## Kết quả đạt được

Dựa trên hơn **28 lần chạy mô phỏng điện từ toàn sóng** trên ANSYS HFSS 2020 R1, báo cáo đã hoàn thành đầy đủ năm mục tiêu đề ra ở mục 1.3:
1. **Mục tiêu 1 (Tái dựng bài báo gốc):** **Bản tái dựng gốc (V11)** giữ đúng 100% kích thước Table 1, hội tụ tại Pass 7/12 (ΔS = 0.01093), tái lập **f₁ = 2.370 GHz** (lệch 0.22% so với CST) và **f₂ = 5.510 GHz** (lệch 0.62% so với đỉnh đo VNA ≈ 5.476 GHz), đồng thời chỉ rõ nguyên nhân hụt băng thương mại của thiết kế gốc.
2. **Mục tiêu 2 (Chứng minh cơ chế vật lý DGS):** Đã thực hiện *Design Evolution* ba bước (Ant.1 → Ant.2 → Ant.3) và *Parametric Study* theo YB và Lp, xác nhận cặp khe Slot A + B dịch Δf₁ = -460 MHz và tham số YB điều khiển f₁ với độ nhạy ≈ 70 MHz/mm trong khi f₂ gần như cố định.
3. **Mục tiêu 3 (Thiết kế cải tiến phủ kín hai chuẩn ISM):** **Bản cải tiến (YB = -5.97 mm, Yf = 6.5 mm)** trên FR-4 dày 1.6 mm phủ kín **100.0%** Bluetooth (biên dư +11.78 / +11.82 MHz) và **100.0%** WLAN 5.8 GHz (biên dư +14.65 / +22.13 MHz), đạt BW₁ = 107.09 MHz, BW₂ = 186.78 MHz và không xuất hiện hài giả trong dải 2.6–5.6 GHz.
4. **Mục tiêu 4 (Kiểm chứng toàn diện chỉ tiêu chuẩn IEEE):** Đã hoàn chỉnh 8 đồ thị 300 DPI gồm S₁₁, biểu đồ Smith và Zin(f), Realized Gain (3.65 / 6.02 dBi), hiệu suất ηrad (69.36% / 64.79%), giản đồ cực Co-pol và Cross-pol (XPD = 30.33 / 36.18 dB trên E-plane), bảng chuẩn hóa λ₀² (Patch 0.0366 λ₀², Ground 0.1656 λ₀²) và giới hạn Chu-Harrington.
5. **Mục tiêu 5 (Đánh giá dung sai và vật liệu cao tần):** Đã định lượng độ trôi tần số khi εᵣ của FR-4 biến thiên ±0.1 và xác nhận mô hình đối chứng trên **Rogers RO4003C** đạt ηrad = **92.43% / 95.69%** (Realized Gain **5.03 / 7.68 dBi**).

## Hạn chế

Thiết kế hiện tại vẫn tồn tại ba hạn chế chính: (1) trên đế FR-4 giá thành thấp (tan δ = 0.02), hiệu suất bức xạ chỉ đạt khoảng 65–69%; (2) cấu trúc khe DGS bất đối xứng làm búp sóng chính tại 5.80 GHz bị nghiêng về góc (θ = 40°, φ = 190°); và (3) độ phủ băng tần nhạy với sai số hằng số điện môi của lô mạch FR-4 khi gia công hàng loạt, đồng thời chưa có phép đo thực nghiệm trực tiếp trên mẫu mạch chế tạo.

## Hướng phát triển

Ở giai đoạn tiếp theo, nghiên cứu có thể mở rộng theo ba hướng cụ thể: (1) phát triển phiên bản trên đế **Rogers RO4003C** kết hợp tăng độ dày đế lên 2.0 mm hoặc bổ sung khe ghép ký sinh nhằm duy trì ηrad > 92% và mở rộng BW₁ > 110 MHz; (2) thiết kế bộ khe DGS đối xứng qua trục Y để đưa búp chính băng 5.8 GHz về phương thẳng góc θ = 0°; và (3) gia công mẫu PCB thực tế, đo tham số S₁₁ và giản đồ bức xạ trong buồng không phản xạ sau hiệu chuẩn SOLT để đối chiếu thực nghiệm.

# Tài liệu tham khảo

[1] M. Mabaso and P. Kumar, “A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications,” *International Journal of Microwave and Optical Technology (IJMOT)*, vol. 13, no. 5, pp. 393–400, Sept. 2018.

[2] C. A. Balanis, *Antenna Theory: Analysis and Design*, 4th ed. Hoboken, NJ, USA: John Wiley & Sons, 2016.

[3] D. Guha and Y. M. M. Antar, *Microstrip and Printed Antennas: New Trends, Techniques and Applications*. John Wiley & Sons, Feb. 2011.

[4] K. A. Ansal and T. Shanmuganatham, “A CPW-fed planar dual band antenna with DGS and DMS for WiMAX and WLAN application,” *IJMOT*, vol. 9, no. 3, pp. 221–226, May 2014.

[5] L. H. Weng, Y. C. Guo, X. W. Shi, and X. Q. Chen, “An overview on defected ground structure,” *Progress In Electromagnetics Research B*, vol. 7, pp. 173–189, July 2008.

[6] R. Garg, P. Bhartia, I. Bahl, and A. Ittipiboon, *Microstrip Antenna Design Handbook*. Boston, MA, USA: Artech House, 2000.

[7] P. Kumar and N. Bisht, “Stacked coupled circular microstrip patch antenna for dual band applications,” in *Proc. PIERS*, China, Sept. 2011, pp. 629–632.

[8] H. Eskandari and H. R. Hasani, “Dual band antenna with combination of printed dipole and aperture coupled rectangular patch antenna,” *Microw. Opt. Technol. Lett.*, vol. 59, no. 1, pp. 186–188, Jan. 2017.

[9] M. A. Sofi, J. Saxena, and K. Muzaffar, “Design and simulation of a novel dual band microstrip patch antenna with defected ground structure for WLAN/WiMAX applications,” *Int. J. Electron. Electr. Eng.*, vol. 7, no. 10, pp. 1083–1090, Oct. 2014.

[10] I. Ali and R. Y. Chang, “Design of dual-band microstrip patch antenna with defected ground plane for modern wireless applications,” in *Proc. IEEE 82nd VTC*, Sept. 2015, pp. 1–5.

[11] R. Walia, S. Ghnimia, A. G. Handb, and T. Razban, “Analysis and design of a new dual band microstrip patch antenna based on slot matching Y-shaped,” *J. Eng. Res.*, vol. 11, no. 2, pp. 89–97, Dec. 2014.

[12] R. Patel and T. Upadhyaya, “Compact planar dual band antenna for WLAN application,” *Progress In Electromagnetics Research Letters*, vol. 70, pp. 89–97, Nov. 2017.

[13] A. H. Rambe and K. Abdillah, “A low profile rectangular patch microstrip antenna for dual band operation of wireless communication system,” in *Proc. IOP Conf. Ser.: Mater. Sci. Eng.*, vol. 309, pp. 1–5, Mar. 2018.
