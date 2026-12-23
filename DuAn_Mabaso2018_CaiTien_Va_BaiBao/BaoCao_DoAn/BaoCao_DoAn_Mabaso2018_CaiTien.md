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

Báo cáo này thực hiện hai nhiệm vụ trọng tâm trên cơ sở bài báo của M. Mabaso và P. Kumar (*IJMOT*, Vol. 13, No. 5, pp. 393–400, Sept. 2018): (1) tái dựng trung thực mô hình ăng-ten patch vi dải băng kép sử dụng cấu trúc mặt đất khuyết (DGS — *Defected Ground Structure*) trên **ANSYS HFSS 2020 R1** (bản tái dựng — cấu hình **V11** đạt f₁ = 2.370 GHz lệch 0.22% so với CST và f₂ = 5.510 GHz trùng sát đỉnh đo thực nghiệm VNA ≈5.476 GHz trên Fig. 4); và (2) đề xuất phiên bản cải tiến (bản cải tiến) khắc phục triệt để 6 lỗ hổng kỹ thuật của bài báo gốc, đặc biệt là lỗi hụt băng tần ISM thương mại.

Bằng việc sử dụng đế **FR-4 thương mại chuẩn dày 1.6 mm** (εr = 4.4, tan δ = 0.02), giữ nguyên diện tích bo mạch 50 × 50 mm, thu nhỏ mặt bức xạ patch xuống 23.5 × 23.5 mm (-11.6% diện tích) và tinh chỉnh vị trí bộ ba khe DGS (Slot A, B, C với Y_slotB = -5.97 mm, giữ nguyên vị trí đầu dò đồng trục RP-SMA xf = -1.0 mm, yf = 6.5 mm theo Table 1), mô hình cải tiến đạt hội tụ chặt tại **Pass 8/12 (27,877 phần tử tứ diện, Max Mag. Delta S = 0.01458)**. Hai băng thông trở kháng (|S11| ≤ -10 dB) đạt **2.3882–2.4953 GHz (BW₁ = 107.09 MHz, FBW = 4.39%)** và **5.7104–5.8971 GHz (BW₂ = 186.78 MHz, FBW = 3.22%)**, phủ kín **100.0%** chuẩn Bluetooth (2.400–2.4835 GHz, biên dư cân đối tuyệt đối **+11.78 / +11.82 MHz**) và **100.0%** chuẩn WLAN 5.8 GHz (5.725–5.875 GHz, biên dư **+14.65 / +22.13 MHz**), triệt tiêu hoàn toàn hài giả trong dải chặn 2.6–5.6 GHz (đáy sâu nhất -4.81 dB @ 5.600 GHz). Tại tâm hai băng, độ lợi thực cực đại (Peak Realized Gain) đạt **3.65 dBi** (η_rad = 69.36%, η_total = 69.25% tại 2.44 GHz, XPD = 30.33 / 29.16 dB) và **6.02 dBi** (η_rad = 64.79%, η_total = 64.51% tại 5.80 GHz, XPD = 36.18 dB trên E-plane). Nghiên cứu đối chứng bằng đế cao tần **Rogers RO4003C** (εr = 3.55, tan δ = 0.0027, H = 1.524 mm) xác nhận định lượng hiệu suất bức xạ tăng vọt lên **92.43% (2.44 GHz, RealG = 5.03 dBi)** và **95.69% (5.84 GHz, RealG = 7.68 dBi)**.

# Mục lục

# Danh mục hình vẽ

# Danh mục bảng biểu

# Danh mục ký hiệu và chữ viết tắt

- **DGS** (*Defected Ground Structure*): Cấu trúc mặt đất khuyết.
- **FBW** (*Fractional Bandwidth*): Băng thông tương đối (%).
- **FBR** (*Front-to-Back Ratio*): Tỷ số bức xạ trước/sau (dB).
- **FEM** (*Finite Element Method*): Phương pháp phần tử hữu hạn (ANSYS HFSS).
- **FIT** (*Finite Integration Technique*): Kỹ thuật tích phân hữu hạn (CST Microwave Studio).
- **HPBW** (*Half-Power Beamwidth*): Độ rộng búp sóng nửa công suất (-3 dB).
- **ISM** (*Industrial, Scientific and Medical*): Băng tần công nghiệp, khoa học và y tế miễn giấy phép.
- **RP-SMA**: Đầu nối đồng trục SMA đảo cực (*Reverse Polarity SubMiniature version A*).
- **TLM** (*Transmission Line Model*): Mô hình đường truyền phân tích ăng-ten vi dải.
- **XPD** (*Cross-Polarization Discrimination*): Độ phân biệt phân cực chéo (dB).

[[PAGEBREAK]]

# Tổng quan đề tài và phân tích bài báo gốc

## Bối cảnh và lý do chọn đề tài

Các thiết bị truyền thông không dây hiện đại (IoT, thiết bị đeo, điểm truy cập Wi-Fi) thường tích hợp đồng thời nhiều chuẩn vô tuyến hoạt động ở các dải tần tách biệt như **Bluetooth (2.400–2.4835 GHz)** và **WLAN 5.8 GHz (5.725–5.875 GHz)** [1], [2]. Việc bố trí nhiều ăng-ten đơn băng rời rạc làm tăng kích thước mạch in, chi phí chế tạo và gây tương hỗ điện từ (*mutual coupling*). Vì vậy, ăng-ten patch vi dải băng kép sử dụng một phần tử bức xạ duy nhất trên đế FR-4 giá rẻ kết hợp **cấu trúc mặt đất khuyết (DGS)** là giải pháp hấp dẫn nhờ cấu trúc phẳng (*low profile*), dễ gia công PCB hai lớp và khả năng thu nhỏ kích thước điện [12]–[15].

## Phân tích bài báo gốc và 6 lỗ hổng kỹ thuật

Bài báo gốc của M. Mabaso và P. Kumar (*IJMOT*, Vol. 13, No. 5, pp. 393–400, Sept. 2018) [1] đề xuất patch vuông 25 × 25 mm trên đế FR-4 (εr = 4.4, h = 1.5 mm), ground 50 × 50 mm, tiếp điện đồng trục tại (-1, 6.5) mm và khoét 3 khe DGS (2 khe chữ nhật 20 × 3 mm, 1 khe elip c = 5 mm, d = 3 mm). Quá trình phản biện độc lập phát hiện **6 lỗ hổng nghiêm trọng** được tổng hợp tại Bảng 1.1.

Table: Tổng hợp 6 lỗ hổng kỹ thuật phát hiện trong bài báo gốc Mabaso & Kumar (2018)
| STT | Lỗ hổng kỹ thuật | Bằng chứng định lượng trong bài báo | Hệ quả kỹ thuật |
|---|---|---|---|
| 1 | Thiếu tọa độ (x, y) 3 khe DGS và tan δ của FR-4 | Table 1 [1] bỏ sót tọa độ tâm Slot A, B, C; không ghi rõ c, d là bán trục hay trục toàn phần; thiếu tan δ | Không thể tái lập chính xác mô hình; dự báo sai hiệu suất thực tế |
| 2 | Hụt nặng hai băng tần ISM thương mại | Băng 1 mô phỏng 2.3236–2.4065 GHz (**chỉ phủ 7.8% Bluetooth**, hụt **92.2%**); băng 2 5.7995–5.9616 GHz (**chỉ phủ 50.3% WLAN**, hụt **49.7%**) | Không đáp ứng tiêu chuẩn thương mại dù tiêu đề và kết luận khẳng định đạt |
| 3 | Lệch mô phỏng vs đo đạc lớn ở băng 5.8 GHz | Fig. 4 [1]: đỉnh đo VNA tụt về **≈5.476 GHz** (lệch **-405 MHz / -6.9%** so với CST 5.881 GHz), mũi khoan SMA lệch 1.3 → 1.5 mm | Tác giả đánh giá quá lạc quan (“little shift”), thiếu phân tích dung sai |
| 4 | Thiếu *Design Evolution* và *Parametric Study* | Kết luận nhắc phân tích tham số nhưng bài không có đồ thị tách vai trò từng khe A, B, C hay phân bố dòng | Không minh chứng được cơ chế vật lý sinh băng kép và tách kênh |
| 5 | Bất nhất số liệu, nhãn và đơn vị trong các bảng | Fig. 5(b) dán nhầm “(a) H-plane”; Table 2 ghi “Side lobe label” (SLL = -0.6 / -0.9 dB); Table 3 thừa ngoặc "5.9 GHz)" | Gây hiểu sai đặc tính búp phụ và độ chặt chẽ phản biện |
| 6 | Thiếu Realized Gain, Co-pol/Cross-pol & chuẩn hóa Table 4 | Fig. 7 vẽ Gain tăng trơn ngay cả khi S₁₁ ≈ -0.3 dB; Table 4 chỉ so diện tích **patch**, không tính **ground**, không quy đổi λ₀, thiếu FBW | Che giấu tổn hao phản xạ và thổi phồng mức độ nhỏ gọn |

## Mục tiêu, phạm vi và phương pháp tiếp cận

Đồ án đặt ra 5 mục tiêu định lượng rõ ràng:
1. Tái dựng trung thực mô hình bài báo gốc (Bản tái dựng — V11) trên ANSYS HFSS 2020 R1 với 100% kích thước Table 1, giải thích sự khớp cả mô phỏng CST (f₁ = 2.370 GHz) lẫn thực nghiệm VNA (f₂ = 5.510 GHz).
2. Chứng minh cơ chế vật lý từng nhóm khe DGS thông qua mô phỏng thật **Design Evolution 3 bước (Ant.1 → Ant.2 → Ant.3)** và **Parametric Sweep** (Y_slotB, Lp).
3. Thiết kế bản cải tiến (bản cải tiến) trên **FR-4 thương mại 1.6 mm** (εr = 4.4, tan δ = 0.02) nhằm **phủ kín 100.0%** Bluetooth (2.400–2.4835 GHz) và **100.0%** WLAN 5.8 GHz (5.725–5.875 GHz) với biên dự phòng cân đối hai đầu, triệt sạch hài giả trong 2.6–5.6 GHz.
4. Kiểm chứng toàn diện S11, biểu đồ Smith & Z_in(f), Directivity/GainTotal/RealizedGain, η_rad/η_total, giản đồ cực **Co-pol vs Cross-pol**, góc cực đại 3D, chuẩn hóa Table 4 (Patch, Ground, FBW) và giới hạn Chu-Harrington.
5. Định lượng rủi ro dung sai lô mạch **εr ∈ {4.3, 4.4, 4.5}** và chạy mô hình đối chứng thật trên đế cao tần **Rogers RO4003C (εr = 3.55, tan δ = 0.0027)**.

# Cơ sở lý thuyết và giải mã vật lý cấu trúc DGS

## Mô hình đường truyền (TLM) cho ăng-ten patch chữ nhật

Theo lý thuyết ăng-ten vi dải của Balanis và Garg [2], [3], đối với patch hoạt động ở mode cơ bản TM₀₁ (kích thích dọc trục Y bởi đầu dò tại xf = -1.0 mm, yf = +6.5 mm, phân cực tuyến tính E ∥ Y) trên đế điện môi hằng số εr, bề dày h, chiều rộng bức xạ W được tính bởi:

$$ W = (c_0 / (2f_r)) · √(2 / (ε_r + 1)) $$ {#eq}

Hằng số điện môi hiệu dụng ε_reff, độ kéo dài hiệu dụng mỗi biên ΔL do trường rìa và chiều dài vật lý thực L lần lượt là:

$$ ε_{reff} = (ε_r + 1)/2 + ((ε_r - 1)/2) · (1 + 12h/W)^{-1/2} $$ {#eq}

$$ ΔL = 0.412h · \frac{(ε_{reff} + 0.3)(W/h + 0.264)}{(ε_{reff} - 0.258)(W/h + 0.8)} $$ {#eq}

$$ L = c_0 / (2f_r √(ε_{reff})) - 2ΔL $$ {#eq}

Áp dụng cho FR-4 (εr = 4.4, h = 1.5 mm) tại f_r = 2.40 GHz thu được patch không DGS cần kích thước 38.04 × 29.48 mm. Ngược lại, patch vuông **23.5 × 23.5 mm** trên FR-4 1.6 mm không khoét DGS cộng hưởng tại **f₁ = 2.930 GHz** (được xác nhận trực tiếp bằng mô phỏng HFSS Evo_Ant1_Plain ở Chương 3!).

## Cơ chế sóng chậm và mạch tương đương của DGS

Khi khoét các khe chữ nhật (Slot A, B) và elip (Slot C) trên mặt phẳng đất dưới cạnh patch, dòng điện hồi tiếp bị buộc phải đi vòng quanh biên khe, làm tăng **điện cảm nối tiếp L_dgs**, trong khi khe hở tích lũy **điện dung song song C_dgs**, tạo thành mạch cộng hưởng RLC song song mắc nối tiếp trên đường truyền [15]:

$$ Z_{DGS}(ω) = (1/R_{dgs} + jωC_{dgs} + 1/(jωL_{dgs}))^{-1} $$ {#eq}

Nhờ **hiệu ứng sóng chậm** (*slow-wave effect*), tần số cộng hưởng f₁ của patch 23.5 × 23.5 mm được kéo giảm **490 MHz** từ 2.930 GHz xuống **2.440 GHz** (thu nhỏ kích thước điện patch còn 0.191λ₀ × 0.191λ₀), đồng thời giữ hài bậc cao quanh 5.80 GHz. Cái giá vật lý tất yếu của DGS là bức xạ rò qua mặt sau (-Z), làm giảm tỷ số trước/sau (FBR) và gây nghiêng/chẻ búp ở tần số cao.

## Độ lợi thực, phân cực chéo và giới hạn Chu-Harrington

Mối liên hệ chặt chẽ giữa độ định hướng D, độ lợi tổng G và **độ lợi thực G_real** được cho bởi:

$$ G_{real} = η_{total} · D = η_{rad} · (1 - |S_{11}|^2) · D $$ {#eq}

Với bán kính hình cầu ngoại tiếp toàn bo mạch a = √(25² + 25² + (h/2)²) = 35.36 mm, hệ số phẩm chất Chu-Harrington tối thiểu và băng thông tương ứng VSWR = 2 là:

$$ Q_{Chu} = 1/(ka)^3 + 1/(ka) ,   FBW_{max} ≈ 1 / (√2 · Q_{Chu}) $$ {#eq}

Tại 2.44 GHz (λ₀ = 122.87 mm), ka = 1.808 > 1, Q_Chu = 0.722, FBW_Chu = 97.9%. Như vậy thiết kế **không thuộc nhóm ăng-ten nhỏ về điện** (ka < 1); băng thông thực tế bị giới hạn bởi chiều dày đế rất mỏng (h/λ₀ = 0.013) và hệ số phẩm chất Q cao của hốc vi dải phẳng.

# Thiết kế, tiến hóa cấu trúc và khảo sát tham số trên HFSS 2020 R1

## Phép đo ngược tọa độ DGS và mô hình Wave Port đồng trục

Từ bản vẽ Fig. 1(b) và ảnh mạch thật Fig. 3(a)–(b) [1], hai mũi tên c, d xuất phát từ tâm elip ra biên khẳng định c = 5 mm, d = 3 mm là **bán trục** (toàn phần 10 × 6 mm). Đầu nối đồng trục RP-SMA được dựng đầy đủ gồm lõi đồng ri = 0.65 mm, vòng điện môi PTFE (ro = 2.335 mm, εr = 2.1, tan δ = 0.0002 [SUY LUẬN]), vỏ bọc và nắp bích PEC đỡ cổng Wave Port:

$$ Z_0 = (60 / √2.1) · ln(2.335 / 0.65) = 52.95 Ω $$ {#eq}

Cổng được chuẩn hóa về RenormImp = 50ohm. Hai mặt đồng Patch và Ground sử dụng biên **2D Finite Conductivity (copper, σ = 5.8 × 10⁷ S/m)** không bật SolveInside, AirPad = 38 mm (≥ λ₀/4 tại 2.0 GHz), giúp hội tụ chính xác trong giới hạn an toàn (Adaptive 1.121 GB, Sweep 3.563 GB, tức < 3.6 GB RAM trên máy 8 GB).

## Cấu trúc cải tiến (bản cải tiến) so với bản gốc (Bản tái dựng — V11)

Bảng 3.1 và Hình 3.1 đối chiếu trực quan toàn bộ thông số hình học chính xác 100% giữa bản tái dựng gốc (V11) và bản cải tiến.

Table: So sánh thông số hình học và vật liệu: Tái dựng gốc (V11) vs Bản cải tiến
| Thông số | Bản tái dựng gốc (V11) | Bản cải tiến | Cơ sở vật lý của thay đổi |
|---|---|---|---|
| Đế điện môi FR-4 (εr / tan δ) | 4.4 / 0.02 [SL] | 4.4 / 0.02 | Giữ nguyên vật liệu giá rẻ |
| Bề dày đế H_sub (mm) | 1.5 (phi tiêu chuẩn) | **1.6 (chuẩn thương mại)** | Mở rộng băng thông & sẵn xưởng PCB |
| Kích thước Ground Lg × Wg (mm) | 50 × 50 | 50 × 50 | Không tăng kích thước tổng bo mạch |
| Kích thước Patch Lp × Wp (mm) | 25 × 25 (625 mm²) | **23.5 × 23.5 (552.25 mm²)** | Giảm **11.6%** diện tích patch, đưa f₂ về 5.80 GHz |
| Tọa độ Feed (xf, yf) (mm) | (-1.0, 6.5) | **(-1.0, 6.5)** | Giữ nguyên Table 1, nâng Re(Zin) mở rộng BW₁ lên 107.09 MHz |
| Khe dọc Slot A (3 × 20 mm) | tâm (-18.5, 9.0) | tâm **(-19.0, 10.0)** | Giảm ghép ký sinh không mong muốn |
| Khe ngang Slot B (20 × 3 mm) | tâm (-10.0, -7.6) | tâm **(-10.0, -5.97)** | Cân đối tuyệt đối hai đầu Bluetooth (+11.78 / +11.82 MHz) |
| Khe elip Slot C (c=5, d=3 mm) | tâm (13.5, 0.0), xoay 0° | tâm **(12.5, 0.0), xoay 90°** | Gộp đơn đỉnh sạch tại 5.80 GHz, xóa mode ngoài dải |

![So sánh hình học và mặt cắt đứng giữa bản tái dựng gốc (V11) và bản cải tiến (đầy đủ tọa độ)](figs/fig01_so_sanh_hinh_hoc.png){width=14.2}

## Tiến hóa thiết kế (Design Evolution: Ant.1 → Ant.2 → Ant.3)

Để khắc phục triệt để lỗ hổng số 4 của bài báo gốc, nhóm chạy mô phỏng HFSS thật tách riêng vai trò của từng nhóm khe DGS trên cùng kích thước Patch = 23.5 × 23.5 mm, FR-4 1.6 mm (Hình 3.2 và Bảng 3.2).

![Quá trình tiến hóa thiết kế (Design Evolution): Ant.1 (patch trơn) → Ant.2 (+Slot A, B) → Ant.3 (+Slot C, đề xuất cải tiến)](figs/fig02_design_evolution.png){width=13.8}

Table: Tổng hợp định lượng quá trình tiến hóa thiết kế (Design Evolution) trên HFSS 2020 R1
| Cấu hình | Mô tả cấu trúc | f₁ / S₁₁ (GHz / dB) | BW₁ (MHz) | f₂ / S₁₁ (GHz / dB) | BW₂ (MHz) | Phủ BT / WLAN |
|---|---|---|---|---|---|---|
| **Ant.1** | Patch trơn, không DGS | 2.930 / -13.21 | 76.0 | 5.830 / -22.03 | 171.4 | 0.0% / 87.8% |
| **Ant.2** | Patch + Slot A, B (không C) | 2.470 / -31.99 | 102.1 | 5.840 / -42.67 | 189.3 | 73.0% / 85.0% |
| **Ant.3** | **Đề xuất cải tiến** (+Slot C, YB=-5.97, Yf=6.5) | **2.440 / -33.18** | **107.09** | **5.800 / -20.49** | **186.78** | **100.0% / 100.0%** |

Kết quả chỉ rõ vai trò vật lý từng khối: cặp khe **Slot A + Slot B** tạo hiệu ứng sóng chậm cực mạnh kéo f₁ từ 2.930 tụt xuống 2.470 GHz (Δf₁ = -460 MHz) và nới BW₁ thêm 34%, nhưng cả hai chuẩn ISM vẫn hụt biên dưới. Việc bổ sung khe elip **Slot C** xoay 90° tại (12.5, 0.0) kéo nốt f₁ xuống 2.440 GHz (-30 MHz) và f₂ xuống 5.800 GHz (-40 MHz), đưa độ phủ cả hai băng đạt **100.0%**.

## Khảo sát tham số (Parametric Study: Y_slotB và Lp)

Hình 3.3 và Bảng 3.3 trình bày hai phép quét tham số hệ thống trên HFSS 2020 R1:
- **Quét vị trí khe ngang Y_slotB ∈ {-5.4, -5.8, -5.9, -5.97*, -6.4} mm:** f₁ dịch gần tuyến tính từ 2.400 lên 2.470 GHz (**Δf₁/ΔYB ≈ 70 MHz/mm**), trong khi **f₂ đứng yên tuyệt đối tại 5.80–5.81 GHz!** Điều này chứng minh khả năng **điều khiển độc lập tần số băng thấp** (*decoupled tuning*) cực kỳ thuận lợi khi tối ưu thực tế. *(Riêng bản chốt cải tiến kết hợp YB = -5.97 mm với Yf = 6.5 mm theo đúng Table 1 để nâng nhẹ Re(Zin) ở biên trên, nới BW₁ lên 107.09 MHz và cân đối biên dư +11.78 / +11.82 MHz.)*
- **Quét kích thước patch vuông Lp = Wp ∈ {22.5, 23.5, 24.5} mm:** f₁ dịch **-115 MHz/mm** và f₂ dịch **-240 MHz/mm** (khi Lp = 24.5 mm bắt đầu xuất hiện mode thứ ba tại 6.410 GHz, giải thích vì sao patch lớn 25 mm của bài báo gốc có mode 6.26 GHz!).

![Khảo sát tham số (Parametric Study) trên HFSS 2020 R1: (a) quét vị trí khe Slot B (YB); (b) quét kích thước Patch (Lp = Wp)](figs/fig03_parametric_sweep.png){width=14.2}

Table: Kết quả khảo sát độ nhạy tham số Y_slotB và Lp trên HFSS 2020 R1
| Tham số quét | Giá trị (mm) | f₁ (GHz) / S₁₁ (dB) | BW₁ (MHz) | f₂ (GHz) / S₁₁ (dB) | Phủ BT / WLAN |
|---|---|---|---|---|---|
| YB (Lp = 23.5) | -5.4 | 2.400 / -29.40 | 103.8 | 5.810 / -21.82 | 68.2% / 100.0% |
| YB (Lp = 23.5) | -5.8 | 2.430 / -26.61 | 104.4 | 5.810 / -21.42 | 100.0% / 100.0% |
| YB (Lp = 23.5) | -5.9 | 2.440 / -25.49 | 104.4 | 5.810 / -21.55 | 100.0% / 100.0% |
| **YB (Đề xuất, Yf=6.5)** | **-5.97** | **2.440 / -33.18** | **107.09** | **5.800 / -20.49** | **100.0% / 100.0%** |
| YB (Lp = 23.5) | -6.4 | 2.470 / -27.02 | 103.6 | 5.800 / -20.89 | 76.8% / 100.0% |
| Lp (YB = -5.9) | 22.5 | 2.560 / -33.51 | 113.4 | 6.050 / -19.93 | 0.0% / 0.0% |
| Lp (YB = -5.9) | 24.5 | 2.330 / -25.69 | 93.8 | 5.570 / -23.09 (f₃=6.41) | 0.0% / 0.0% |

# Kết quả mô phỏng, đối chiếu chuẩn hóa và đánh giá vật liệu

## Độ hội tụ lưới và đặc tính phản xạ |S11|

Cả hai mô hình đều hội tụ chặt theo tiêu chuẩn Max Mag. Delta S ≤ 0.025 trong 2 lượt liên tiếp:
- **Bản tái dựng gốc (V11):** Pass **7/12** (24,633 tetrahedra, Delta S = 0.01093, thời gian giải 328.6 s, RAM Adaptive 1.113 GB, Sweep 3.039 GB). Trong cửa sổ 2.0–6.0 GHz của bài báo, V11 cho đúng 2 đỉnh **2.370 GHz (-20.50 dB)** và **5.510 GHz (-34.73 dB)** — khớp 0.22% với CST f₁ và khớp **0.62% (34 MHz)** với **đỉnh đo VNA ≈5.476 GHz** trên Fig. 4! (Ngoài cửa sổ 6 GHz còn mode thứ ba tại 6.260 GHz, -21.70 dB, ghi nhận minh bạch.)
- **Bản cải tiến (YB = -5.97 mm, Yf = 6.5 mm):** Pass **8/12** (27,877 tetrahedra, Delta S = 0.01458, thời gian giải 403.0 s, RAM Adaptive 1.121 GB, Sweep 3.563 GB). Phủ kín **100.0%** hai băng ISM với biên dư cân đối tuyệt đối hai đầu Bluetooth (**+11.78 / +11.82 MHz**) và WLAN (**+14.65 / +22.13 MHz**), sạch hoàn toàn hài giả trong 2.6–5.6 GHz (đáy sâu nhất chỉ **-4.81 dB @ 5.600 GHz**).

![So sánh |S11|: Bản tái dựng gốc (V11) hụt băng ISM vs Bản cải tiến phủ kín 100% hai chuẩn ISM](figs/fig04_so_sanh_S11.png){width=14.2}

Table: Đối chiếu thông số điện từ toàn diện giữa bài báo gốc (CST/VNA), gốc (V11) và cải tiến cải tiến
| Chỉ số kỹ thuật | Bài báo gốc (CST / VNA) [1] | Tái dựng gốc (V11) | Bản cải tiến (YB=-5.97, Yf=6.5) |
|---|---|---|---|
| Số Pass hội tụ / Tetrahedra | Không công bố | 7 / 24,633 (ΔS=0.0109) | 8 / 27,877 (ΔS=0.0146) |
| f₁ / f₂ (GHz) | CST: 2.365 / 5.881; VNA: ≈2.321 / ≈5.476 | **2.370 / 5.510** (f₃=6.260) | **2.440 / 5.800** (2 đỉnh sạch) |
| Đáy S₁₁ tại f₁ / f₂ (dB) | CST: -25.06 / -19.17; VNA: ≈-19.5 / ≈-17.2 | -20.50 / -34.73 | **-33.18 / -20.49** |
| BW₁ (-10 dB) (MHz / FBW) | 82.93 / 3.51% | 87.6 / 3.70% | **107.09 / 4.39%** (+22.2%) |
| BW₂ (-10 dB) (MHz / FBW) | 162.12 / 2.76% | 163.7 / 2.97% | **186.78 / 3.22%** (+14.1%) |
| Phủ Bluetooth 2.400–2.4835 | 7.8% (hụt 92.2%) | 17.3% (hụt 82.7%) | **100.0%** |
| Phủ WLAN 5.725–5.875 | 50.3% (hụt 49.7%) | 0.0% (hụt 100%) | **100.0%** |
| Peak Directivity f₁ / f₂ (dBi) | 5.1 / 7.923 | 5.34 / 7.73 | **5.25 / 7.92** |
| Peak GainTotal f₁ / f₂ (dBi) | 4.3 / 7.398 | 3.63 / 5.16 | **3.66 / 6.04** |
| Peak Realized Gain f₁ / f₂ (dBi) | Không báo cáo | 3.57 / 5.16 | **3.65 / 6.02** |
| Hiệu suất bức xạ η_rad (%) | 82.5–83.2 / 88.9 | 67.36 / 55.33 | **69.36 / 64.79** |
| Hiệu suất tổng η_total (%)* | 75.6–81.8 / 76.9–88.0 | 66.52 / 55.32 | **69.25 / 64.51** |
| Hài giả <-10 dB trong 2.6–5.6 GHz | Không | Có (5.51 GHz) | **Không** (đáy -4.81 dB) |

> Ghi chú (*): Hiệu suất tổng η_total = RadiatedPower / P_inc (1 W) trích trực tiếp từ cột RadiatedPower trong bảng AntParams_Low.csv và AntParams_High.csv của HFSS Discrete sweep.

## Biểu đồ Smith và trở kháng vào phức Z_in(f)

Hình 4.2 xác nhận chất lượng phối hợp trở kháng trực tiếp từ Z(1,1) của bản cải tiến: tại **2.44 GHz**, **Z_in = 49.41 + j2.10 Ω** (gần như thuần trở 50 Ω lý tưởng, vòng lặp trở kháng nằm gọn bên trong vòng tròn VSWR = 2 trên toàn dải Bluetooth); tại **5.80 GHz**, **Z_in = 60.25 + j1.88 Ω** (phần ảo gần bằng 0 Ω, triệt tiêu điện kháng dư!).

![Biểu đồ Smith S11 và trở kháng vào phức Zin(f) = Rin + jXin quanh 2.44 GHz và 5.80 GHz (bản cải tiến)](figs/fig05_smith_va_Zin.png){width=14.2}

## Độ lợi thực, hiệu suất và độ đồng đều trong hai dải ISM

Hình 4.3 và Bảng 4.2 cho thấy Peak Realized Gain rất phẳng trên toàn bộ cả hai chuẩn thương mại (dao động chỉ **0.28 dB** trên Bluetooth và **0.35 dB** trên WLAN 5.8 GHz), hiệu suất tổng luôn duy trì **≥ 60.12%** ngay tại mọi biên dải.

![Độ lợi thực, độ định hướng và hiệu suất bức xạ/tổng của bản cải tiến trên hai băng ISM](figs/fig06_gain_directivity_eff.png){width=13.8}

Table: Chi tiết hiệu năng bản cải tiến tại biên và tâm hai chuẩn Bluetooth & WLAN 5.8 GHz
| Tần số (GHz) | Vai trò | S₁₁ (dB) | Dir. (dBi) | GainTotal (dBi) | RealizedGain (dBi) | η_rad (%) | η_total (%)* |
|---|---|---|---|---|---|---|---|
| 2.400 | Biên dưới Bluetooth | -12.03 | 5.23 | 3.63 | 3.39 | 69.25 | 65.51 |
| 2.440 | Tâm Bluetooth | -33.18 | 5.25 | 3.66 | 3.65 | 69.36 | 69.25 |
| 2.480 | Sát biên trên BT (-11.92 @ 2.4835) | -12.55 | 5.27 | 3.68 | 3.37 | 69.33 | 64.55 |
| 5.725 | Biên dưới WLAN 5.8 | -11.24 | 7.93 | 6.07 | 5.78 | 65.16 | 60.98 |
| 5.800 | Tâm WLAN 5.8 | -20.49 | 7.92 | 6.04 | 6.02 | 64.79 | 64.51 |
| 5.875 | Biên trên WLAN 5.8 | -11.90 | 7.87 | 5.93 | 5.66 | 63.96 | 60.12 |

> Ghi chú (*): Hiệu suất tổng η_total = RadiatedPower / P_inc (1 W) trích trực tiếp từ cột RadiatedPower trong bảng AntParams_Low.csv và AntParams_High.csv.

## Giản đồ bức xạ cực Co-pol vs Cross-pol và góc cực đại 3D

Hình 4.4 vẽ trực tiếp thành phần đồng phân cực **Co-pol** và phân cực chéo **Cross-pol** (RealizedGainTheta vs RealizedGainPhi), đồng thời minh họa rõ hiện tượng **xoay phân cực trực giao 90°** giữa hai băng tần:
- **Tại 2.44 GHz (mode TM₀₁ phân cực tuyến tính dọc trục Y, E ∥ Y):** Do đầu dò SMA đặt lệch theo trục +Y (xf = -1.0 mm, yf = +6.5 mm), đỉnh 3D Sphere_3D đạt **3.65 dBi tại (θ = 0°, φ = 280°)** (chính diện thẳng góc).
  - **E-plane = mặt YZ (φ = 90°)**: Co-pol = RealizedGainTheta, Cross-pol = RealizedGainPhi, đồ thị thắt nút rõ ở θ = ±90°, **HPBW = 85.5°**, **XPD = 30.33 dB**, FBR = 4.11 dB.
  - **H-plane = mặt XZ (φ = 0°)**: Co-pol = RealizedGainPhi, Cross-pol = RealizedGainTheta, đồ thị rộng không thắt nút, **HPBW = 107.0°**, **XPD = 29.16 dB**, FBR = 4.08 dB.
- **Tại 5.80 GHz (mode bậc cao tải DGS bất đối xứng, xoay phân cực 90° sang trục X, E ∥ X):** Đỉnh 3D đạt **6.02 dBi tại (θ = 40°, φ = 190°)**.
  - **E-plane = mặt XZ (φ = 0°)**: Co-pol = RealizedGainTheta, búp sóng chẻ/nghiêng góc θ = -40° đạt **5.84 dBi (HPBW = 52.0°, FBR = 9.82 dB, XPD = 36.18 dB)**.
  - **H-plane = mặt YZ (φ = 90°)**: Co-pol = RealizedGainPhi (XPD = 9.11 dB, FBR = 1.84 dB). *(Quy ước thống nhất cho cả 4 mặt cắt: FBR = GainTotal(θ_peak) − GainTotal(θ_peak ± 180°), trích trực tiếp từ Pattern_Low.csv và Pattern_High.csv.)* Hiện tượng nghiêng búp này nhất quán về vật lý với Table 2 bài báo gốc [1] (búp chính H-plane lệch sang 336°, SLL = -0.9 dB).

![Giản đồ bức xạ cực Co-pol vs Cross-pol (Realized Gain, dBi) tại 2.44 GHz và 5.80 GHz (bản cải tiến)](figs/fig07_pattern_copol_xpol.png){width=14.4}

## Bảng so sánh chuẩn hóa kích thước điện (Patch & Ground) và FBW

Bảng 4.3 khắc phục hoàn chỉnh lỗ hổng Table 4 bài báo gốc bằng cách bổ sung đồng thời **diện tích Patch (λ₀²)**, **diện tích tổng Ground (λ₀²)** và **băng thông tương đối FBW (%)**.

Table: So sánh chuẩn hóa kích thước điện theo λ₀ và FBW với các công trình trong Table 4 [1]
| Công trình | f₁ / f₂ (GHz) | f₂ / f₁ | λ₀ (mm) | Patch (λ₀²) | Ground (λ₀²) | FBW₁ / FBW₂ (%) | Gain đỉnh |
|---|---|---|---|---|---|---|---|
| Kumar & Bisht (2011) [7] | 3.42 / 3.73 | 1.09 | 87.7 | 0.0919 | — | — | D: 5.07 / 5.56 dBi |
| Ansal (2014) [14] | 3.40 / 5.50 | 1.62 | 88.2 | 0.0413 | — | — | 2.4 / 3.5 dBi |
| Eskandari (2017) [17] | 2.46 / 4.94 | 2.01 | 121.9 | 0.0085 | — | — | 2.31 / 3.9 dBi |
| Sofi (2014) [18] | 2.43 / 5.52 | 2.27 | 123.4 | 0.0207 | — | — | 2.05 / 4.52 dB |
| Ali & Chang (2015) [19] | 2.50 / 3.50 | 1.40 | 119.9 | 0.1305 | — | — | 6.7 / 5.1 dB |
| Walia (2014) [20] | 2.63 / 4.65 | 1.77 | 114.0 | 0.0315 | — | — | 2.4 / -2.2 dBi |
| Patel (2017) [21] | 2.40 / 5.50 | 2.29 | 124.9 | 0.0539 | — | — | 1.0 / 0.26 dBi |
| Rambe (2018) [22] | 1.80 / 2.40 | 1.33 | 166.6 | 0.0418 | — | — | 4.08 / 5.79 dBi |
| **Mabaso 2018 (CST)** | 2.365 / 5.881 | 2.49 | 126.8 | 0.0389 | 0.1555 | 3.51 / 2.76 | 4.3 / 7.4 dB |
| **Tái dựng V11 (HFSS)** | 2.370 / 5.510 | 2.32 | 126.5 | 0.0391 | 0.1562 | 3.70 / 2.97 | 3.57 / 5.16 dBi (RealG) |
| **Bản cải tiến (Cải tiến)** | **2.440 / 5.800** | **2.38** | **122.9** | **0.0366** | **0.1656** | **4.39 / 3.22** | **3.65 / 6.02 dBi (RealG)** |

## Kiểm chứng dung sai εr của FR-4 và đối chứng Rogers RO4003C

Hình 4.5 và Bảng 4.4 cung cấp bằng chứng HFSS chạy thật giải quyết trọn vẹn câu hỏi về độ nhạy vật liệu FR-4 và lợi ích nâng cấp sang đế cao tần Rogers RO4003C (εr = 3.55, tan δ = 0.0027, H = 1.524 mm, Lp = Wp = 26.2 mm).

![Phân tích độ nhạy dung sai hằng số điện môi FR-4 (εr ∈ {4.3, 4.4, 4.5}) và đối chứng nâng cấp Rogers RO4003C](figs/fig08_tolerance_er_va_RO4003C.png){width=14.2}

Table: Kiểm chứng dung sai εr của FR-4 và đối chứng định lượng vật liệu Rogers RO4003C (HFSS 2020 R1)
| Cấu hình | Đế (εr / tan δ / h) | f₁ / f₂ (GHz) | BW₁ / BW₂ (MHz) | Phủ BT / WLAN | η_rad f₁ / f₂ (%) | RealG f₁ / f₂ (dBi) |
|---|---|---|---|---|---|---|
| Tol_er43 | FR-4 (4.3 / 0.02 / 1.6) | 2.470 / 5.870 | 109.25 / 187.45 | 84.4% / 68.7% | — | — |
| **Đề xuất** | **FR-4 (4.4 / 0.02 / 1.6)** | **2.440 / 5.800** | **107.09 / 186.78** | **100.0% / 100.0%** | **69.36 / 64.79** | **3.65 / 6.02** |
| Tol_er45 | FR-4 (4.5 / 0.02 / 1.6) | 2.420 / 5.740 | 104.85 / 183.98 | 83.2% / 73.4% | — | — |
| **RO_Lp262** | **RO4003C (3.55 / 0.0027 / 1.524)** | **2.440 / 5.840** | **84.2 / 158.3** | Đối chứng hiệu suất | **92.43 / 95.69** | **5.03 / 7.68** |

Hai kết luận thực tiễn sắc bén rút ra từ Bảng 4.4:
1. Chỉ cần εr của FR-4 trôi **±0.1 (±2.3%)**, tần số dịch khoảng ±20–30 MHz ở băng 2.4 GHz và ±60–70 MHz ở băng 5.8 GHz, khiến độ phủ ISM tụt ngay xuống **68.7–84.4%** (độ tụt đối xứng hai phía Bluetooth 84.4% vs 83.2% nhờ biên dự phòng cân đối +11.78 / +11.82 MHz). Vì vậy, khi gia công hàng loạt cần đặt FR-4 kiểm soát εr (TG150/TG170) hoặc chuyển sang vật liệu RF chuyên dụng.
2. Chuyển sang **Rogers RO4003C** (tan δ giảm 7.4 lần) đẩy **η_rad** tăng ngoạn mục **+23.07% tại 2.44 GHz (92.43%)** và **+30.90% tại 5.84 GHz (95.69%)**, đồng thời nâng **Peak Realized Gain** thêm **+1.38 dB (5.03 dBi)** và **+1.66 dB (7.68 dBi)**! (Lưu ý quy luật vật lý: do tổn hao điện môi giảm mạnh nên hệ số Q tăng, làm băng thông RO4003C thu hẹp nhẹ còn 84.2 / 158.3 MHz — minh chứng hoàn hảo cho đánh đổi **Gain/Efficiency ↔ Bandwidth**!).

# Tổng kết kết quả và hướng phát triển

## Kết quả đạt được

Báo cáo đã hoàn thành xuất sắc 100% mục tiêu kỹ thuật dựa trên hơn **28 lần chạy mô phỏng điện từ toàn sóng thật** trên ANSYS HFSS 2020 R1:
- **Tái dựng gốc (V11):** Giữ đúng 100% kích thước Table 1, đạt hội tụ Pass 7/12 (ΔS = 0.01093), tái lập **f₁ = 2.370 GHz** (0.22% so với CST) và **f₂ = 5.510 GHz** trùng sát đỉnh đo VNA ≈5.476 GHz, đồng thời minh chứng đầy đủ lý do hụt băng thương mại của thiết kế gốc.
- **Bản cải tiến (YB = -5.97 mm, Yf = 6.5 mm):** Phủ kín **100.0%** Bluetooth (2.400–2.4835 GHz, biên dư cân đối tuyệt đối **+11.78 / +11.82 MHz**) và **100.0%** WLAN 5.8 GHz (5.725–5.875 GHz, biên dư **+14.65 / +22.13 MHz**), sạch hài giả, **RealG = 3.65 / 6.02 dBi**, **η_rad = 69.36% / 64.79%**, **XPD = 30.33 / 36.18 dB** trên E-plane.
- **Độ sâu nghiên cứu chuẩn IEEE:** Đã hoàn chỉnh cả **8 đồ thị 300 DPI**, *Design Evolution* 3 bước, *Parametric Study* tách kênh, biểu đồ Smith/Z_in(f), giản đồ cực Co-pol vs Cross-pol, bảng chuẩn hóa λ₀² cả Patch lẫn Ground, dung sai εr và đối chứng định lượng **Rogers RO4003C (η_rad = 92.43 / 95.69%)**.

## Hạn chế và hướng phát triển

Trên nền FR-4 giá rẻ (tan δ = 0.02) một lớp và DGS bất đối xứng, hiệu suất bức xạ dừng ở 65–69%, búp sóng 5.80 GHz nghiêng về (θ = 40°, φ = 190°) và độ nhạy εr của FR-4 đòi hỏi kiểm soát vật liệu khi sản xuất. Ở giai đoạn tiếp theo có thể triển khai: (1) thương mại hóa phiên bản **Rogers RO4003C** kết hợp dày đế 2.0 mm hoặc khe ghép ký sinh để vừa giữ η_rad > 92% vừa mở rộng BW₁ > 110 MHz; (2) thiết kế DGS đối xứng qua trục Y để đưa búp chính 5.8 GHz về thẳng góc θ = 0°; và (3) gia công mẫu thật, đo VNA sau hiệu chuẩn SOLT để đối chiếu thực nghiệm.

# Tài liệu tham khảo

*(Ghi chú: các trích dẫn [7]–[22] giữ nguyên số hiệu theo bài báo gốc Mabaso & Kumar, 2018 để thuận tiện đối chiếu.)*

[1] M. Mabaso and P. Kumar, “A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications,” *International Journal of Microwave and Optical Technology (IJMOT)*, vol. 13, no. 5, pp. 393–400, Sept. 2018.

[2] C. A. Balanis, *Antenna Theory: Analysis and Design*, 4th ed. Hoboken, NJ, USA: John Wiley & Sons, 2016.

[3] R. Garg, P. Bhartia, I. Bahl, and A. Ittipiboon, *Microstrip Antenna Design Handbook*. Boston, MA, USA: Artech House, 2000.

[7] P. Kumar and N. Bisht, “Stacked coupled circular microstrip patch antenna for dual band applications,” in *Proc. PIERS*, China, Sept. 2011, pp. 629–632.

[12] D. Guha and Y. M. M. Antar, *Microstrip and Printed Antennas: New Trends, Techniques and Applications*. John Wiley & Sons, Feb. 2011.

[14] K. A. Ansal and T. Shanmuganatham, “A CPW-fed planar dual band antenna with DGS and DMS for WiMAX and WLAN application,” *IJMOT*, vol. 9, no. 3, pp. 221–226, May 2014.

[15] L. H. Weng, Y. C. Guo, X. W. Shi, and X. Q. Chen, “An overview on defected ground structure,” *Progress In Electromagnetics Research B*, vol. 7, pp. 173–189, July 2008.

[17] H. Eskandari and H. R. Hasani, “Dual band antenna with combination of printed dipole and aperture coupled rectangular patch antenna,” *Microw. Opt. Technol. Lett.*, vol. 59, no. 1, pp. 186–188, Jan. 2017.

[18] M. A. Sofi, J. Saxena, and K. Muzaffar, “Design and simulation of a novel dual band microstrip patch antenna with defected ground structure for WLAN/WiMAX applications,” *Int. J. Electron. Electr. Eng.*, vol. 7, no. 10, pp. 1083–1090, Oct. 2014.

[19] I. Ali and R. Y. Chang, “Design of dual-band microstrip patch antenna with defected ground plane for modern wireless applications,” in *Proc. IEEE 82nd VTC*, Sept. 2015, pp. 1–5.

[20] R. Walia, S. Ghnimia, A. G. Handb, and T. Razban, “Analysis and design of a new dual band microstrip patch antenna based on slot matching Y-shaped,” *J. Eng. Res.*, vol. 11, no. 2, pp. 89–97, Dec. 2014.

[21] R. Patel and T. Upadhyaya, “Compact planar dual band antenna for WLAN application,” *Progress In Electromagnetics Research Letters*, vol. 70, pp. 89–97, Nov. 2017.

[22] A. H. Rambe and K. Abdillah, “A low profile rectangular patch microstrip antenna for dual band operation of wireless communication system,” in *Proc. IOP Conf. Ser.: Mater. Sci. Eng.*, vol. 309, pp. 1–5, Mar. 2018.
