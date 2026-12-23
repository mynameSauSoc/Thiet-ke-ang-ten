---
preset: hust
school: ĐẠI HỌC BÁCH KHOA HÀ NỘI
faculty: TRƯỜNG ĐIỆN - ĐIỆN TỬ
doc_type: ĐỒ ÁN TỐT NGHIỆP
title: THIẾT KẾ, MÔ PHỎNG VÀ ĐÁNH GIÁ CẢI TIẾN ĂNG-TEN BÙ PHÂN CỰC TRÒN BĂNG KÉP TRÊN ANSYS HFSS 2020 R1
authors: Họ và tên sinh viên: ................................   MSSV: ................
major: Chuyên ngành: ............................................
advisor: ............................................
department: Trường Điện - Điện tử
date: HÀ NỘI, ...... / 2026
---

# Đề tài tốt nghiệp

**Tên đề tài:** Thiết kế, mô phỏng và đánh giá cải tiến ăng-ten bù phân cực tròn băng kép (Dual-Band Circularly Polarized Complementary Antenna) trên phần mềm ANSYS HFSS 2020 R1.

**Sinh viên thực hiện:** ................................................   **MSSV:** ....................

**Lớp / Khóa:** ................................................................

**Giảng viên hướng dẫn:** ................................................

**Đơn vị:** Trường Điện - Điện tử, Đại học Bách khoa Hà Nội.

**Thời gian thực hiện:** Từ ngày .... / .... / 2026 đến ngày .... / .... / 2026.

**Mục tiêu chính của đồ án:**

- Phân tích cơ sở lý thuyết, cấu trúc hình học và cơ chế vật lý tạo phân cực tròn hai chiều, băng kép (RHCP ở băng thấp khoảng 2,4 GHz và LHCP ở băng cao khoảng 5,4 GHz theo hướng +z) của ăng-ten bù đề xuất bởi Liang và cộng sự.
- Tái lập chính xác mô hình mô phỏng 3D tham số hóa trên ANSYS HFSS 2020 R1 tối ưu cho máy tính cá nhân dung lượng bộ nhớ 8 GB RAM thông qua kịch bản tự động IronPython 2.7, sử dụng vật dẫn đồng hữu hạn độ dẫn (`copper`, σ = 5,8 × 10^7^ S/m) và lưới tích phân trường xa 5° × 5°.
- Thực hiện kiểm chứng đối chứng không mấu/khe (`FR4_NoStub_True`, cắt đúng mặt đất trái về y = 12 mm), khảo sát độ nhạy ba tham số hình học (`Wf`, `W1`, `L2`) và phản biện định lượng công trình gốc bằng bảng so sánh chuẩn hóa theo λ~0~.
- Đề xuất và kiểm chứng ngang hàng (apples-to-apples) phương án cải tiến sử dụng đế tổn hao thấp Rogers RO4003C (Design Dk = 3,55; tanδ = 0,0027; h = 0,813 mm).

# Lời cảm ơn

Để hoàn thành đồ án tốt nghiệp này, sinh viên xin gửi lời cảm ơn chân thành tới quý thầy cô thuộc Trường Điện - Điện tử, Đại học Bách khoa Hà Nội đã truyền đạt những kiến thức nền tảng và chuyên ngành quý báu trong suốt quá trình học tập.

Sinh viên xin bày tỏ lòng biết ơn sâu sắc tới giảng viên hướng dẫn đã tận tình định hướng đề tài, góp ý phương pháp nghiên cứu, quy trình mô phỏng điện từ trên ANSYS HFSS và hoàn thiện bố cục trình bày của báo cáo.

Cuối cùng, sinh viên xin gửi lời cảm ơn tới gia đình và bạn bè đã luôn động viên, hỗ trợ tinh thần trong suốt thời gian thực hiện đồ án. Do giới hạn về điều kiện đo kiểm thực nghiệm trong buồng tối không phản xạ, báo cáo khó tránh khỏi những thiếu sót; sinh viên kính mong nhận được ý kiến đóng góp từ hội đồng và quý thầy cô để nghiên cứu tiếp tục được hoàn thiện.

# Lời cam đoan

Sinh viên xin cam đoan rằng nội dung của đồ án tốt nghiệp *"Thiết kế, mô phỏng và đánh giá cải tiến ăng-ten bù phân cực tròn băng kép trên ANSYS HFSS 2020 R1"* là kết quả học tập, nghiên cứu, lập trình kịch bản mô phỏng và phân tích dữ liệu độc lập dưới sự hướng dẫn của giảng viên hướng dẫn.

Mọi số liệu tham chiếu từ công trình khoa học gốc và các tài liệu liên quan liệt kê ở phần Tài liệu tham khảo cuối báo cáo đều được trích dẫn minh bạch, đúng quy chuẩn IEEE. Toàn bộ kết quả mô phỏng của mô hình gốc FR-4, bộ đối chứng/tham số hóa và các phương án cải tiến Rogers RO4003C đều được xuất trực tiếp từ tệp dữ liệu `.csv` của phần mềm ANSYS HFSS 2020 R1, kèm nhật ký hội tụ phần tử hữu hạn kiểm chứng được.

Hà Nội, ngày .... tháng .... năm 2026

**Sinh viên thực hiện**

*(Ký và ghi rõ họ tên)*

# Tóm tắt nội dung đồ án

Đồ án phân tích, tái lập mô phỏng, phản biện định lượng và cải tiến một ăng-ten bù phân cực tròn băng kép cho WLAN 2,4/5 GHz theo Liang và cộng sự. Cấu trúc gồm đơn cực bán nguyệt mặt trên ghép khe bán nguyệt bù mặt dưới cùng các mấu/khe điều chỉnh tạo phân cực tròn hai chiều ngược dấu (RHCP băng thấp, LHCP băng cao theo hướng +z).

Mô hình tham số hóa được giải tự động bằng IronPython 2.7 trên ANSYS HFSS 2020 R1 với biên đồng hữu hạn (`copper`), bậc hàm trộn (`BasisOrder = −1`), `MaxDeltaS = 0,015`, hộp khí `42 mm` và lưới cầu `5° × 5°`, hội tụ ổn định trên máy 8 GB RAM (`46.340–47.351` tứ diện). Mô hình chuẩn `FR4_Copper_Ref` đạt ARBW băng thấp `68,2 MHz`, băng cao `704,1 MHz` và hiệu suất `83,28 % / 91,79 %` tại cực tiểu AR. Thí nghiệm cắt sạch mấu `FR4_NoStub_True` chứng minh băng thấp chuyển về phân cực tuyến tính (`20,36–20,57 dB`) và mất đỉnh phụ `3,81 GHz`, còn băng cao vẫn tự đạt `AR = 0,36 dB`.

Phương án `RO_v3` trên Rogers RO4003C (`Dk = 3,55; tanδ = 0,0027; h = 0,813 mm`) đạt hiệu suất dưới `100 %` (`95,25 %` băng thấp, `99,49 %` băng cao), `PeakRealizedGain` tăng `+0,50 dB` (`1,68` so với `1,18 dBi`), và ARBW băng thấp mở rộng lên `77,0 MHz` (`2,394–2,471 GHz`, `XPD = 26,17 dB`). Giao vùng hữu ích `IMBW ∩ ARBW` đạt `26,6 MHz` băng thấp và `347,1 MHz` băng cao.

# Mục lục

# Danh mục ký hiệu và chữ viết tắt

TableU: Danh mục các chữ viết tắt sử dụng trong đồ án

| Ký hiệu / Viết tắt | Tên đầy đủ tiếng Anh | Ý nghĩa tiếng Việt |
|---|---|---|
| AR | Axial Ratio | Tỷ số trục phân cực |
| ARBW | Axial Ratio Bandwidth | Băng thông phân cực tròn (AR ≤ 3 dB) |
| AWPL | Antennas and Wireless Propagation Letters | Tạp chí Thư ăng-ten và truyền sóng (IEEE) |
| CP | Circular Polarization | Phân cực tròn |
| CPW | Coplanar Waveguide | Ống dẫn sóng đồng phẳng |
| CW / CCW | Clockwise / Counterclockwise | Cùng chiều / ngược chiều kim đồng hồ |
| Dk / Df | Dielectric Constant / Dissipation Factor | Hằng số điện môi / Hệ số tổn hao điện môi |
| FBW | Fractional Bandwidth | Băng thông tương đối (%) |
| FEM | Finite Element Method | Phương pháp phần tử hữu hạn |
| FR-4 | Flame Retardant 4 | Vật liệu đế sợi thủy tinh epoxy |
| HFSS | High Frequency Structure Simulator | Phần mềm mô phỏng điện từ cao tần ANSYS |
| IEEE | Institute of Electrical and Electronics Engineers | Viện Kỹ sư Điện và Điện tử |
| IMBW | Impedance Bandwidth | Băng thông phối hợp trở kháng (S~11~ ≤ −10 dB) |
| LHCP | Left-Hand Circular Polarization | Phân cực tròn quay trái |
| LP | Linear Polarization | Phân cực tuyến tính |
| PEC | Perfect Electric Conductor | Vật dẫn điện lý tưởng (Perfect E) |
| QSC | Quasi-Self-Complementary | Cấu trúc tựa tự bù |
| RAM | Random Access Memory | Bộ nhớ truy cập ngẫu nhiên |
| RFID | Radio Frequency Identification | Nhận dạng bằng tần số vô tuyến |
| RHCP | Right-Hand Circular Polarization | Phân cực tròn quay phải |
| SMA | SubMiniature version A | Đầu nối đồng trục cao tần SMA |
| VSWR | Voltage Standing Wave Ratio | Tỷ số sóng đứng điện áp |
| WLAN | Wireless Local Area Network | Mạng cục bộ không dây (Wi-Fi) |
| XPD | Cross-Polarization Discrimination | Độ phân lập phân cực chéo (dB) |

TableU: Danh mục các ký hiệu vật lý và hình học chính

| Ký hiệu | Đơn vị | Ý nghĩa |
|---|---|---|
| c~0~ | m/s | Tốc độ ánh sáng trong chân không (2,99792458 × 10^8^ m/s) |
| f~0~, f~c~ | GHz | Tần số cộng hưởng, tần số trung tâm dải tần |
| ε~r~, ε~eff~ | — | Hằng số điện môi tương đối, hằng số điện môi hiệu dụng |
| tanδ | — | Góc tổn hao điện môi |
| λ~0~, λ~g~ | mm | Bước sóng không gian tự do, bước sóng dẫn hướng |
| Z~0~, Z~in~ | Ω | Trở kháng đặc tính (50 Ω), trở kháng vào ăng-ten |
| S~11~ | dB | Hệ số phản xạ tại cổng vào |
| η~rad~ | % | Hiệu suất bức xạ của ăng-ten |
| ka | rad | Kích thước điện tích theo giới hạn Chu–McLean |
| W~s~, L~s~, H~sub~ | mm | Chiều rộng, chiều dài, độ dày tấm đế điện môi |
| R~semi~ | mm | Bán kính đơn cực bán nguyệt và khe bán nguyệt bù |
| W~f~ | mm | Bề rộng đường tiếp điện vi dải 50 Ω |
| W~1~ | mm | Chiều dài nhánh ngang của khe chữ L trên mặt đất |
| L~2~, W~stub~ | mm | Bề rộng và chiều dài mấu/khe chữ nhật điều chỉnh |
| s~gap~ | mm | Bề rộng khe khoét hẹp trên mặt phẳng đất |

# Danh mục hình vẽ

# Danh mục bảng biểu

# Tổng quan đề tài

## Bối cảnh và lý do chọn đề tài

Sự phát triển mạnh mẽ của các hệ thống thông tin vô tuyến như mạng cục bộ không dây WLAN (băng 2,4 GHz và 5 GHz), hệ thống nhận dạng vô tuyến RFID và truyền thông trong môi trường kín (hầm mỏ, đường hầm, cầu, trạm gốc vi tế bào trong nhà) đặt ra yêu cầu cao về ăng-ten phẳng nhỏ gọn, giá thành thấp và ổn định [1]. Trong môi trường tán xạ đa đường mạnh hoặc khi góc định hướng giữa máy phát và máy thu thay đổi liên tục, ăng-ten phân cực tuyến tính (LP) dễ suy giảm công suất thu do sai lệch phân cực. Ngược lại, ăng-ten phân cực tròn (CP) bảo đảm thu phát ổn định bất kể góc xoay quanh trục truyền sóng và giảm nhiễu phản xạ bậc lẻ do sóng phản xạ bị đảo chiều xoay [1], [2].

Bên cạnh ưu thế phân cực, nhiều kịch bản ứng dụng cần vùng phủ sóng hai phía đối diện (+z và −z) từ một phần tử phẳng duy nhất. Cấu trúc ăng-ten bù (complementary antenna) kết hợp đơn cực in mặt trên với phần kim loại bù nối đất mặt dưới cho phép mở rộng băng thông, giữ kích thước gọn trên một lớp đế và bức xạ hai chiều đối xứng [1]. Do đó, nghiên cứu nguyên lý, tái lập mô phỏng chính xác trên ANSYS HFSS 2020 R1, phản biện định lượng công trình gốc và kiểm chứng cải tiến vật liệu đế mang ý nghĩa khoa học lẫn thực tiễn thiết thực.

## Tổng quan các công trình nghiên cứu liên quan

Nhiều kiến trúc ăng-ten phân cực tròn băng kép đã được công bố với các đánh đổi khác nhau về số lớp, độ phức tạp tiếp điện và băng thông hữu ích. Nayeri và cộng sự [3] cùng Ooi, Rahim và Koh [4] dùng kỹ thuật patch xếp chồng nhiều lớp (stacked patches) để đạt hai băng CP, song làm tăng độ dày cấu trúc và khó tích hợp trên mạch in mỏng. Chen và Yung [5] đề xuất ăng-ten khe tiếp điện ống dẫn sóng đồng phẳng (CPW) nạp hai khe xoắn ốc tạo hai băng phân cực tròn ngược chiều (RHCP và LHCP) trên một lớp đế.

Nasimuddin, Chen và Qing [6] thiết kế patch khoét khe chữ S cho tỷ số hai băng tần nhỏ (1,28) nhưng dùng cấu trúc nhiều lớp ghép khe kèm lớp xốp dày. Heidari, Heyrani và Nakhkash [7] nạp mấu và khe chữ thập cho ứng dụng GPS hai băng RHCP đạt độ lợi mô phỏng cao nhưng cần khoang khí dày 5 mm. Li và cộng sự [8] mở rộng sang phân cực tròn bốn chiều (quad-sense) băng rộng. Ở nhóm tựa tự bù (QSC), Guo và cộng sự [9] cùng Lin, Huang và Chen [10] đã chứng minh hiệu quả thu gọn kích thước trên một lớp đế, tuy nhiên chỉ hoạt động ở chế độ phân cực tuyến tính.

Công trình của Liang và cộng sự (*IEEE AWPL*, 2015) [1] kết hợp ăng-ten bù bán nguyệt một lớp với các mấu/khe chữ nhật và chữ L để chuyển đổi sang phân cực tròn hai chiều băng kép mà không cần mạch chia pha hay xếp chồng lớp. Tuy vậy, công trình gốc vẫn thiếu bảng so sánh định lượng chuẩn hóa theo λ~0~ với [3]–[10], không công bố hiệu suất bức xạ η~rad~, không ghi giá trị số đo 3-dB ARBW, thiếu một số kích thước tái lập (`Wf`, `L1`) và băng thông AR băng thấp còn hẹp (40 MHz mô phỏng, chưa phủ hết dải 83,5 MHz của Wi-Fi 2,4 GHz). Bảng 1.1 tổng hợp đối chiếu kỹ thuật định tính và định lượng (chỉ đưa vào các số liệu gốc đã xác minh từ nguồn sơ cấp; số liệu chưa truy cập được toàn văn do rào cản bản quyền được đánh dấu “—”).

Table: Đối chiếu các công trình tiêu biểu liên quan đến ăng-ten CP băng kép và ăng-ten bù (trích xuất từ nguồn đã xác minh)

| Công trình | Cấu trúc / Tiếp điện | Số lớp | Kích thước (λ~0~ tại f~thấp~) | IMBW B1 / B2 (%) | ARBW B1 / B2 (%) | Gain đỉnh |
|---|---|---|---|---|---|---|
| Nayeri [3] | Stacked patch khe U / đơn | Nhiều | — | — (f~2~/f~1~ = 1,66) | 1,0 / 3,1 | ≈ 4,0–4,5 dBi |
| Ooi [4] | Stacked patch rãnh bán nguyệt | Nhiều | — | Tâm 2,45 / 5,8 GHz | — | — |
| Chen [5] | Khe CPW nạp 2 khe xoắn | 1 | — | 8,7 / 23,0 | 8,4 / 19,24 | 3,82 / 3,95 dBi |
| Nasimuddin [6] | Patch khe chữ S + xốp | Nhiều | 0,46 × 0,46 × 0,086 | 16,0 / 12,5 | 6,9 / 0,6 | > 5,0 dBic |
| Heidari [7] | Patch nạp mấu + khe thập | Nhiều | 0,405 × 0,405 × 0,023* | > 20 MHz mỗi băng | — | 6,78 / 6,46 dBi |
| Li [8] | Phẳng, quad-sense CP | — | — | — | — | — |
| Lin [10] | QSC hình quạt tù (LP) | 1 | — | Tâm 2,45 / 5,5 GHz | LP (N/A) | — |
| Liang [1] | Bù bán nguyệt + stub/khe | 1 | 0,241 × 0,338 × 0,0064 | 16,00 / 34,48 | 1,66 / 11,90 | — |

> Ghi chú: Với [7], kích thước chỉ tính riêng tấm patch 99 × 99 mm chưa gồm mặt phẳng đất; hiệu suất mô phỏng báo khoảng 98 % trên đế ε~r~ = 2,2 kèm lớp không khí 5 mm. Bảng đối chiếu chi tiết giữa Liang [1], mô hình chuẩn `FR4_Copper_Ref` và cải tiến `RO_v3` được trình bày đầy đủ ở Bảng 4.4 (Chương 4).

## Mục tiêu của đồ án

Đồ án hướng tới bốn mục tiêu cụ thể:

1. Làm chủ cơ sở lý thuyết về thông số ăng-ten, giới hạn Chu–McLean, phân cực tròn theo chuẩn IEEE, công thức đường vi dải Hammerstad/Pozar và nguyên lý ăng-ten bù Babinet áp dụng cho cấu trúc của Liang và cộng sự [1].
2. Xây dựng kịch bản IronPython 2.7 tham số hóa chạy ổn định trên ANSYS HFSS 2020 R1 tối ưu cho laptop 8 GB RAM, giải hội tụ với biên đồng hữu hạn (`copper`), bậc hàm trộn (`BasisOrder = −1`), `MaxDeltaS = 0,015` và lưới cầu trường xa `5° × 5°`, bảo đảm kiểm chứng được định luật bảo toàn năng lượng (`η_rad < 100 %`).
3. Thực hiện phép thử đối chứng cắt sạch mấu thật (`FR4_NoStub_True`), khảo sát độ nhạy của `Wf`, `W1`, `L2` và phản biện khách quan công trình gốc [1] mà không mắc tiêu chuẩn kép.
4. Đề xuất và mô phỏng kiểm chứng ngang hàng (cùng điều kiện đồng thật, cầu `5° × 5°`) phương án cải tiến trên đế tổn hao thấp Rogers RO4003C.

## Phạm vi và giới hạn nghiên cứu

Đề tài tập trung vào mô phỏng điện từ toàn sóng (full-wave EM) theo phương pháp phần tử hữu hạn (FEM) trên ANSYS HFSS 2020 R1 trong dải 2,0–7,0 GHz. Các mô hình so sánh cuối cùng sử dụng vật dẫn đồng hữu hạn độ dẫn (`Finite Conductivity`, σ = 5,8 × 10^7^ S/m) và cổng tập trung (`Lumped Port` 50 Ω) nhằm bảo đảm cân bằng giữa độ chính xác vật lý và tài nguyên phần cứng (7,8 GB RAM khả dụng, 3 nhân xử lý). Đồ án chưa bao gồm gia công mạch in vật lý và đo kiểm trong buồng tối không phản xạ; đánh giá sai lệch thực nghiệm được thực hiện dựa trên dữ liệu đo công bố trong [1].

## Phương pháp nghiên cứu

Nghiên cứu triển khai theo quy trình bốn giai đoạn khép kín:

- **Giai đoạn 1 (Phân tích bài báo và tính toán lý thuyết):** Bóc tách toàn bộ kích thước, đối chiếu hệ trục tọa độ giữa bài báo gốc và HFSS, tính toán đường vi dải 50 Ω theo Hammerstad (1975) / Pozar, bước sóng λ~0~/λ~g~ với hằng số `c0 = 2,99792458 × 10^8 m/s` thống nhất, và hằng số Chu–McLean `ka`.
- **Giai đoạn 2 (Tự động hóa HFSS 2020 R1):** Viết kịch bản IronPython 2.7 gốc (không dùng `pyaedt`), tối ưu `AirBox` và lưới thích ứng, xuất tự động toàn bộ tệp `.csv` và nhật ký hội tụ (`*_profile.txt`, `*_conv.txt`, `*_mesh.txt`).
- **Giai đoạn 3 (Đối chứng và khảo sát tham số):** Giải cấu trúc đối chứng `FR4_NoStub_True` (gỡ sạch mấu 1 mm), khảo sát tham số `Wf`, `W1`, `L2` và vẽ đồ thị 300 DPI trực tiếp trên MATLAB R2021b (`plot_thesis_matlab.m`, lưu kèm tệp `.fig` gốc).
- **Giai đoạn 4 (Cải tiến Rogers RO4003C):** Chạy so sánh ngang hàng `FR4_Copper_Ref` vs `RO_v3` và `RO_v3b` với cùng điều kiện đồng thật, cầu tích phân `5° × 5°`, kiểm tra độc lập tỷ số `RadP / AccP = η_rad` đạt độ chính xác số học máy.

## Bố cục báo cáo

Ngoài phần mở đầu, phần Kết luận và hướng phát triển (không đánh số chương theo mẫu đồ án Đại học Bách khoa Hà Nội), Tài liệu tham khảo và Phụ lục, nội dung chính gồm bốn chương:

- **Chương 1. Tổng quan đề tài:** Bối cảnh, tổng quan các nghiên cứu liên quan kèm bảng đối chiếu đã xác minh, mục tiêu, phạm vi, phương pháp và bố cục.
- **Chương 2. Cơ sở lý thuyết:** Các thông số đặc trưng ăng-ten, giới hạn Chu–McLean cho LP/CP, phân cực tròn theo IEEE Std 145-2013, đường vi dải Hammerstad/Pozar, nguyên lý bù Babinet và phương pháp phần tử hữu hạn trong HFSS.
- **Chương 3. Phân tích cấu trúc và thiết kế mô phỏng:** Cấu trúc hai lớp, bảng ánh xạ hệ trục 90° giữa HFSS và Liang 2015, tính toán kiểm chứng, cơ chế xoay dòng 4 pha và quy trình tự động hóa IronPython 2.7 tối ưu 8 GB RAM.
- **Chương 4. Kết quả mô phỏng, phản biện và đề xuất cải tiến:** Kết quả tái lập mô hình gốc (cả `Perfect E` và `FR4_Copper_Ref`), đối chứng `FR4_NoStub_True`, khảo sát tham số `W1`, `L2`, `Wf`, phản biện định lượng công trình gốc, bảng so sánh SOTA chuẩn hóa và đánh giá cải tiến Rogers RO4003C (`RO_v1`, `RO_v2`, `RO_v3`, `RO_v3b`).

# Cơ sở lý thuyết

Chương này hệ thống hóa nền tảng lý thuyết điện từ và kỹ thuật ăng-ten phục vụ tính toán thiết kế, giải thích cơ chế vật lý và phản biện kết quả mô phỏng. Mục 2.1 trình bày các thông số cơ bản và giới hạn Chu–McLean; mục 2.2 trình bày lý thuyết phân cực tròn và tỷ số trục; mục 2.3 trình bày đường truyền vi dải và nguyên lý ăng-ten bù; mục 2.4 tóm tắt phương pháp phần tử hữu hạn trên ANSYS HFSS.

## Các thông số đặc trưng của ăng-ten

### Hệ số phản xạ và băng thông trở kháng

Hệ số phản xạ tại cổng vào đặc trưng cho mức độ phối hợp giữa trở kháng đường truyền Z~0~ (50 Ω) và trở kháng vào Z~in~ của ăng-ten [2]:

[[EQ:gamma]]

[[EQ:s11]]

trong đó Z~in~ = R~in~ + jX~in~ là trở kháng vào ăng-ten (Ω) và Z~0~ = 50 Ω. Ngưỡng phối hợp trở kháng tiêu chuẩn là **S~11~ ≤ −10 dB** (tương đương VSWR ≤ 1,9250), nghĩa là tối đa 10 % công suất bị phản xạ về nguồn và tối thiểu 90 % công suất được đưa vào ăng-ten. Băng thông tương đối FBW (%) tính từ tần số biên dưới f~L~, tần số biên trên f~H~ và tần số tâm f~c~ = (f~L~ + f~H~)/2:

[[EQ:fbw]]

### Độ lợi, độ định hướng và hiệu suất bức xạ

Độ định hướng D(θ, φ) biểu diễn khả năng tập trung công suất bức xạ theo hướng (θ, φ) so với nguồn đẳng hướng không tổn hao. Độ lợi G(θ, φ) và độ lợi thực tế (*Realized Gain*) tính đến hiệu suất bức xạ η~rad~ = P~rad~/P~acc~ và suy hao phản xạ cổng vào [2]:

[[EQ:gain]]

[[EQ:rgain]]

trong đó P~rad~ là tổng công suất bức xạ tích phân trên mặt cầu trường xa và P~acc~ là công suất thực chấp nhận vào cổng ăng-ten. Khi đánh giá phân cực tròn, độ lợi từng thành phần phân cực biểu thị theo đơn vị dBic (so với nguồn đẳng hướng phân cực tròn lý tưởng), khác với độ lợi tổng biểu thị theo dBi.

### Bước sóng dẫn hướng và giới hạn kích thước điện Chu–McLean

Trong môi trường điện môi hiệu dụng ε~eff~, bước sóng dẫn hướng λ~g~ ngắn hơn bước sóng không gian tự do λ~0~ = c~0~/f (lấy thống nhất c~0~ = 2,99792458 × 10^8^ m/s):

[[EQ:lamg]]

Để đánh giá khách quan độ nhỏ gọn của ăng-ten, tích số điện kích thước *ka* được xác định từ bán kính *a* của hình cầu nhỏ nhất ngoại tiếp toàn bộ phần tử bức xạ (bao gồm mặt phẳng đất hữu hạn) [2], [11]:

[[EQ:ka]]

Theo kết quả phân tích chặt chẽ của McLean (1996) trên cơ sở giới hạn Chu [11], hệ số phẩm chất cực tiểu Q~min~ của ăng-ten không tổn hao phân cực tuyến tính (LP, kích thích 1 mode) và phân cực tròn (CP, kích thích đồng thời 2 mode trực giao TM~10~/TE~10~) thỏa mãn:

[[EQ:q_chu]]

Một ăng-ten được xem là *nhỏ về mặt điện* (electrically small) khi *ka* ≤ 1. Khi *ka* > 1, ăng-ten thuộc nhóm *nhỏ gọn* (compact) và có dư địa vật lý rộng hơn để đạt băng thông rộng.

## Lý thuyết phân cực tròn và tỷ số trục

### Điều kiện tạo phân cực tròn

Theo tiêu chuẩn định nghĩa ăng-ten IEEE Std 145-2013 [12], trường điện từ xa đạt phân cực tròn (CP) khi hai thành phần trực giao E~x~ và E~y~ có cùng biên độ và lệch pha đúng ±90° theo hướng bức xạ đang xét:

[[EQ:cp_cond]]

Theo quy ước IEEE Std 145-2013 (ngón cái bàn tay phải chỉ theo chiều truyền sóng +z), nếu đầu mút vector điện trường quay **ngược chiều kim đồng hồ (CCW)** khi nhìn từ phía +z hướng về ăng-ten thì sóng bức xạ theo hướng +z có phân cực tròn quay phải (**RHCP**); ngược lại, quay **cùng chiều kim đồng hồ (CW)** là phân cực tròn quay trái (**LHCP**). Với ăng-ten phẳng bức xạ hai chiều, chiều phân cực theo hướng −z luôn ngược dấu với hướng +z.

### Tỷ số trục AR và độ phân lập phân cực chéo XPD

Trong thực tế, quỹ đạo đầu mút vector điện trường có dạng elip với tỷ số trục AR xác định từ trục lớn E~major~ và trục nhỏ E~minor~ [12]:

[[EQ:ar]]

Ngưỡng chấp nhận phân cực tròn thông dụng là AR ≤ 3 dB. Băng thông phân cực tròn thực sự dùng được của hệ thống là **phần giao** giữa băng thông phối hợp trở kháng và băng thông tỷ số trục 3 dB:

[[EQ:bw_cp]]

Độ phân lập phân cực chéo có dấu XPD thể hiện mức trội của thành phần phân cực mong muốn (*co-pol*) so với thành phần ngược dấu (*cross-pol*):

[[EQ:xpd]]

Tương ứng chính xác với AR = 3 dB, giá trị phân lập cực chéo tối thiểu xấp xỉ XPD = 15,34 dB (suy từ AR = (|E~co~| + |E~cross~|) / (|E~co~| − |E~cross~|)). Định nghĩa có dấu theo (2.12) giúp phát hiện ngay trường hợp bị đảo chiều xoay phân cực ngoài mong muốn.

## Đường tiếp điện vi dải 50 Ω và nguyên lý ăng-ten bù

### Công thức đường vi dải Hammerstad (1975) / Pozar

Đối với đường vi dải bề rộng W~f~ đặt trên đế điện môi ε~r~ dày H~sub~, công thức xấp xỉ đóng Hammerstad (1975) được trình bày lại trong giáo trình Pozar [13], [14] (sai số dưới 1 %) cho hằng số điện môi hiệu dụng ε~eff~ và trở kháng đặc tính Z~0~ như sau:

[[EQ:eps_eff]]

[[EQ:z0_ms]]

### Nguyên lý bù Babinet và ảnh hưởng của đế điện môi

Theo nguyên lý Babinet mở rộng cho điện từ trường (Booker / Mushiake), trở kháng vào của một lá kim loại phẳng Z~patch~ và phần khe bù hình học của nó Z~slot~ trên mặt phẳng dẫn vô hạn trong không gian tự do liên hệ qua [2]:

[[EQ:babinet]]

Trong không gian tự do, cấu trúc tự bù lý tưởng (Z~patch~ = Z~slot~) có trở kháng hằng số xấp xỉ 188,5 Ω. Khi đặt trên đế điện môi hiệu dụng ε~eff~, trở kháng xấp xỉ giảm còn Z~in~ ≈ η~0~ / (2√ε~eff~), giúp kéo trở kháng đầu vào của cấu trúc tựa tự bù gần hơn tới chuẩn 50 Ω và duy trì băng thông rộng trên một lớp đế duy nhất.

## Phương pháp phần tử hữu hạn trong ANSYS HFSS

ANSYS HFSS 2020 R1 giải hệ phương trình Maxwell miền tần số bằng phương pháp phần tử hữu hạn (FEM) trên lưới tứ diện. Việc lựa chọn bậc hàm cơ sở hỗn hợp (`BasisOrder = −1`, *Mixed Order*) cho phép xấp xỉ chính xác hơn phân bố trường tại biên bức xạ và khe hẹp so với bậc 1 thuần túy, đồng thời giảm sai số tích phân công suất bức xạ P~rad~ trên mặt cầu trường xa.

Đối với ăng-ten băng kép, `Solution Frequency` được đặt ở băng cao (5,8 GHz) để bảo đảm độ mịn lưới tại bước sóng ngắn nhất, trong khi `AirPad` tính theo λ~0~/4 tại tần số thấp nhất (2,0 GHz → 37,5 mm; thiết lập kiểm chứng chọn `42 mm` = 0,28 λ~0~). Để thu được hiệu suất bức xạ η~rad~ vật lý (chặt chẽ < 100 %) trên đế tổn hao thấp như Rogers RO4003C, cần đồng thời đáp ứng ba điều kiện: (i) gán vật liệu **đồng hữu hạn độ dẫn** (`AssignFiniteCond`, `copper`, σ = 5,8 × 10^7^ S/m), (ii) siết ngưỡng hội tụ `MaxDeltaS = 0,015` với `BasisOrder = −1`, và (iii) tích phân cầu trường xa `Sphere_3D` ở bước góc mịn `5° × 5°` (dày gấp 4 lần bước `10°` về số điểm góc khối).

# Phân tích cấu trúc và thiết kế mô phỏng

Chương này phân tích hình học hai lớp của mô hình gốc [1], ghi nhận rõ phép xoay hệ trục 90° giữa HFSS và bài báo, tính toán kiểm chứng các thông số với hằng số vật lý thống nhất và trình bày quy trình tự động hóa mô phỏng trên ANSYS HFSS 2020 R1 tối ưu cho bộ nhớ 8 GB RAM.

## Cấu trúc hình học hai lớp và quy ước hệ trục tọa độ

Mô hình gốc của Liang và cộng sự [1] sử dụng đế FR-4 kích thước W~s~ × L~s~ × H~sub~ = 30 × 42 × 0,8 mm^3^ (ε~r~ = 4,4; tanδ = 0,02). Hình 3.1 là ảnh mô hình 3D mặt trên và mặt dưới xuất trực tiếp từ ANSYS HFSS 2020 R1, thể hiện rõ cấu trúc âm–dương giữa hai lớp đồng và đế điện môi.

![Ảnh mô hình 3D hai lớp xuất trực tiếp từ ANSYS HFSS 2020 R1 (a) Mặt trên tại z = 0,8 mm và (b) Mặt dưới tại z = 0 mm](D:/HFSS_Sim/matlab_figs/fig_geometry_2layer.png){width=14.0}

**Lưu ý quan trọng về phép xoay hệ trục tọa độ 90°:** Trong bài báo gốc [1, Fig. 1(b)–Fig. 3], trục +x hướng dọc theo đường tiếp điện và trục +y hướng ngang qua chiều rộng đế, còn +z hướng ra ngoài mặt giấy. Trong toàn bộ mô hình HFSS của đồ án, hệ trục được đặt thuận tiện theo phương đứng của mạch in (`x ∈ [−15; +15] mm` theo chiều rộng `Ws`, `y ∈ [0; 42] mm` dọc theo `Ls`, `+z` hướng ra ngoài), tương ứng phép xoay 90°:

- `x_HFSS = +y_Liang`, `y_HFSS = −x_Liang`, `z_HFSS = +z_Liang`.
- Phép xoay bảo toàn nguyên vẹn chiều phân cực `+z` (RHCP/LHCP), nhưng hai mặt phẳng cắt đồ thị bị đổi tên tương ứng: **`xoz` HFSS (φ = 0°) ≡ `yoz` của Liang**, và **`yoz` HFSS (φ = 90°) ≡ `xoz` của Liang**.

Mặt trên (z = 0,8 mm, Hình 3.1a) gồm lá đồng bán nguyệt bên trái (R~semi~ = 12 mm, tâm `(0; 26)` mm), đường tiếp điện vi dải 50 Ω rộng W~f~ = 1,53 mm tiếp giáp cạnh trái trục x = 0 và mấu chữ nhật (`Top_Stub_L2`) kích thước 3 × 1 mm. Mặt dưới (z = 0 mm, Hình 3.1b) gồm mặt phẳng đất đáy cao H~base~ = 14 mm nối nửa phải phía trên, khoét khe bán nguyệt bù (R~semi~ = 12 mm), khe chữ nhật 3 × 1 mm, khe ngang bên trái 12,85 × 1 mm tại H~gnd,L~ = 12 mm và khe chữ L bên phải có nhánh ngang W~1~ = 13,85 mm tại H~gnd,R~ = 13 mm (nhánh dọc hướng xuống dưới, s~gap~ = 1 mm). Toàn bộ kích thước khớp chính xác với [1, Fig. 1(a)] trong phạm vi sai số đọc hình < 0,1 mm (Bảng 3.1).

Table: Bảng ánh xạ thông số vật liệu và hình học của mô hình gốc FR-4 trên HFSS 2020 R1

| Thông số | Biến HFSS | Giá trị | Nguồn gốc | Ghi chú kỹ thuật |
|---|---|---|---|---|
| Đế điện môi | `FR4_Liang2015` | ε~r~ = 4,4; tanδ = 0,02 | [1, tr. 1] | Tổn hao điện môi cao |
| Kích thước đế | `Ws` × `Ls` | 30 × 42 mm | [1, tr. 1] | x ∈ [−15; 15], y ∈ [0; 42] |
| Độ dày đế | `H_sub` | 0,8 mm | [1, tr. 1] | Tránh biến 1 ký tự `h` |
| Bán kính bán nguyệt | `R_semi` | 12,0 mm | [1, Fig. 1(a)] | Tránh biến 1 ký tự `R` |
| Tâm bán nguyệt | `Yc` | 26,0 mm | Tính từ H~base~ + R~semi~ | H~base~ = 14 mm |
| Bề rộng feed 50 Ω | `Wf` | 1,53 mm | Hammerstad / Pozar | Bài gốc không ghi số |
| Chiều dài khe chữ L | `W1` | 13,85 mm | [1, Sec. III-A] | Tham số nhạy nhất |
| Mấu / khe chữ nhật | `W_stub` × `L2` | 3,0 × 1,0 mm | [1, Fig. 1(a), III-B] | Quét `L2` từ 0,5–3,0 mm |
| Khe ngang bên trái | `W_slot_L` × `s_gap` | 12,85 × 1,0 mm | [1, Fig. 1(a)] | Cách mép đáy 12 mm |
| Cao độ khe trái / phải | `H_gnd_L` / `H_gnd_R` | 12,0 / 13,0 mm | [1, Fig. 1(a)] | Khe dọc chữ L hướng xuống |
| Ranh giới kim loại | `Cond_Metals` | `copper` (5,8 × 10^7^ S/m) | Thực tế vật liệu | Bản kiểm chứng `FR4_Copper_Ref` |
| Đệm hộp không khí | `AirPad` | 42,0 mm | Tính (0,28 λ~0~ @ 2 GHz) | Bản đầu `38 mm`, bản chuẩn `42 mm` |

> Ghi chú lưới tại khe hẹp: Tại tọa độ `x = Ws/2 − W1 = +1,15 mm`, cạnh trên của khe chữ L (`y = 14,0 mm`) và cung tròn khe bán nguyệt bù (`y = 26 − √(144 − 1,15²) = 14,055 mm`) tạo thành dải đồng rất mảnh rộng 55 µm. Cần kiểm tra hội tụ thích ứng chặt chẽ (`MaxDeltaS = 0,015`) để tránh sai số số học do phần tử tứ diện tỷ lệ cạnh lớn tại vùng này.

## Tính toán thông số thiết kế kiểm chứng

Sử dụng thống nhất hằng số tốc độ ánh sáng c~0~ = 2,99792458 × 10^8^ m/s và công thức (2.13)–(2.14):

- **Đường vi dải 50 Ω trên FR-4 (ε~r~ = 4,4; H~sub~ = 0,8 mm):** Với W~f~ = 1,53 mm (W~f~/H~sub~ = 1,9125), thu được ε~eff~ = 3,3303 và trở kháng đặc tính **Z~0~ = 50,22 Ω** (giá trị chính xác cho 50,0 Ω là 1,54 mm).
- **Bước sóng tự do và dẫn hướng trên FR-4:** Tại f = 2,41 GHz, λ~0~ = 124,40 mm và λ~g~ = 68,17 mm. Tại f = 5,38 GHz, λ~0~ = 55,72 mm và λ~g~ = 30,54 mm.
- **Kích thước điện và hệ số Chu–McLean:** Tấm đế W~s~ × L~s~ × H~sub~ = 30 × 42 × 0,8 mm^3^ tương ứng **0,230 × 0,322 × 0,0061 λ~0~** tại 2,30 GHz (hoặc **0,241 × 0,338 × 0,0064 λ~0~** tại 2,41 GHz). Bán kính ngoại tiếp *a* = √(30^2^ + 42^2^)/2 = 25,81 mm, cho *ka* = 1,244 tại 2,30 GHz và *ka* = 1,293 tại 2,39 GHz. Do *ka* > 1, ăng-ten là cấu trúc *nhỏ gọn* (compact), không vi phạm giới hạn Chu–McLean.

## Cơ chế xoay dòng điện bề mặt tạo phân cực tròn hai chiều

Theo hệ trục HFSS đã ánh xạ ở mục 3.1 (dòng tiếp điện chính chạy theo trục y, khe ngang trái và khe chữ L tạo thành phần dòng vuông góc theo trục x):

- **Tại băng thấp (≈ 2,4 GHz):** Khe chữ L (`W1`) và khe ngang trái kéo dài đường dẫn dòng theo trục x, tạo hai thành phần dòng trực giao xấp xỉ bằng biên độ và lệch pha 90°. Khi pha tăng từ 0° → 90° → 180° → 270°, vector dòng tổng J~s~ quay **ngược chiều kim đồng hồ (CCW)** nhìn từ +z về nguồn, phát sóng **RHCP** theo hướng +z và **LHCP** theo hướng −z [1, Fig. 2].
- **Tại băng cao (≈ 5,4 GHz):** Do bước sóng ngắn hơn hơn hai lần, tương quan pha giữa dòng dọc và dòng ngang đảo dấu. Vector J~s~ quay **cùng chiều kim đồng hồ (CW)** nhìn từ +z về nguồn, phát sóng **LHCP** theo hướng +z và **RHCP** theo hướng −z [1, Fig. 3].

> Ghi chú phương pháp: Đồ án kiểm chứng trực tiếp hệ quả vật lý của cơ chế xoay dòng thông qua tỷ số trục AR, độ phân lập cực chéo XPD và giản đồ bức xạ phân cực tròn hai phía (+z/−z) thay vì xuất ảnh chụp overlay J~s~ trong chế độ chạy lô `-iconic` (nơi buffer ảnh offscreen của HFSS 2020 R1 bị lỗi DPI).

## Tự động hóa mô phỏng và nhật ký xử lý lỗi HFSS 2020 R1

Toàn bộ mô hình được sinh và giải tự động bằng kịch bản IronPython 2.7 gốc (không dùng `pyaedt`), chạy ở chế độ lô `-iconic -RunScriptAndExit` (tuyệt đối không ghép cờ `-ng` với `-RunScriptAndExit` trên HFSS 2020 R1). Bảng 3.2 ghi nhận các lỗi thực tế đặc thù của HFSS 2020 R1 đã được xử lý triệt để, bao gồm phát hiện quan trọng rằng mô-đun `BoundarySetup` của HFSS 2020 R1 dùng phương thức **`AssignFiniteCond`** (không phải `AssignFiniteConductivity`).

Table: Nhật ký các lỗi kỹ thuật đặc thù trên ANSYS HFSS 2020 R1 và biện pháp khắc phục

| Hiện tượng lỗi | Nguyên nhân gốc rễ | Biện pháp xử lý triệt để |
|---|---|---|
| `Error executing script in D:\Th?t k?...` | IronPython 2.7 lỗi đường dẫn có dấu tiếng Việt | Đặt toàn bộ `.py`, `.aedt` tại `D:\HFSS_Sim\` |
| `Can not create property named 'R'` | Biến 1 ký tự trùng biến nội bộ HFSS | Đổi tên `R` → `R_semi`, `h` → `H_sub` |
| `A block func...` / `Length of port lines = 0` | `AssignLumpedPort` yêu cầu `["NAME:Modes", ...]` và số thực | Dùng mảng chuẩn và truyền `"-0.765mm"`, `"0.8mm"` |
| `Out of memory` tại Pass 2 (216k tets) | Lưới `0,5 mm` phủ toàn bề mặt gây tràn 7,8 GB RAM | Nới `MaxLength = 1,4 mm` → hội tụ `45–47k` tets |
| Ảnh `ExportImageToFile` bị cắt sai | Chế độ `-iconic` hỏng tỷ lệ DPI buffer ảnh | Xuất `.csv` gốc từ HFSS và vẽ đồ thị 300 DPI trên MATLAB R2021b |
| `η_rad = 101,7–102,8 %` ở `RO_v1/v2` | `Perfect E` + bậc 1 + `ΔS=0,025` + cầu `10°` | Đổi sang `AssignFiniteCond` (`copper`), `BasisOrder = −1`, `ΔS = 0,015`, cầu `5°` |

# Kết quả mô phỏng, phản biện và đề xuất cải tiến

Chương này trình bày toàn bộ kết quả mô phỏng trích xuất trực tiếp từ tệp `.csv` gốc của ANSYS HFSS 2020 R1. Mục 4.1 phân tích mô hình FR-4 tái lập (đối chiếu cả bản `Perfect E` ban đầu và bản chuẩn `FR4_Copper_Ref` đồng thật). Mục 4.2 trình bày thí nghiệm đối chứng cắt sạch mấu `FR4_NoStub_True`. Mục 4.3 khảo sát độ nhạy `W1`, `L2`, `Wf`. Mục 4.4 phản biện định lượng công trình gốc kèm bảng so sánh chuẩn hóa theo λ~0~. Mục 4.5 đánh giá thực chất và trung thực các phương án cải tiến Rogers RO4003C (`RO_v1`, `RO_v2`, `RO_v3`, `RO_v3b`).

## Kết quả tái lập mô hình gốc FR-4

### Đặc tuyến hệ số phản xạ S11 và biểu đồ Smith

Đặc tuyến S~11~ và quỹ đạo trở kháng vào trên biểu đồ Smith của mô hình FR-4 gốc (`Liang2015_DualBand_CP_Solved.aedt`) được trình bày trên Hình 4.1 (đánh dấu mờ hai dải Wi-Fi 2,4 GHz và 5 GHz).

![Đặc tuyến (a) Hệ số phản xạ S11 và (b) Biểu đồ Smith trở kháng vào Z_in của mô hình FR-4 gốc](D:/HFSS_Sim/matlab_figs/fig_s11_smith.png){width=14.0}

Tại ngưỡng S~11~ ≤ −10 dB, mô hình gốc `Perfect E` xuất hiện ba dải cộng hưởng: băng thấp **2,429–2,724 GHz** (`294,2 MHz`, min `−13,28 dB @ 2,54 GHz`), cộng hưởng phụ **3,712–4,219 GHz** (`507,0 MHz`, min `−29,65 dB @ 3,80 GHz`) và băng cao **4,969–6,531 GHz** (`1.562,0 MHz`, min `−15,47 dB @ 5,78 GHz`). Khi nâng cấp lên điều kiện vật lý chuẩn đồng hữu hạn (`FR4_Copper_Ref`, `BasisOrder = −1`, `MaxDeltaS = 0,015`, `AirPad = 42 mm`), băng thấp mở nhẹ thành **2,416–2,724 GHz** (`308,4 MHz`, min `−13,28 dB @ 2,53 GHz`), cộng hưởng phụ ở `3,721–4,247 GHz` (`−31,74 dB @ 3,81 GHz`) và băng cao **4,915–6,569 GHz** (`1.653,9 MHz`, min `−15,41 dB @ 5,80 GHz`).

Trên biểu đồ Smith (Hình 4.1b), tại 2,41 GHz, trở kháng vào là Z~in~ = 54,9 − j38,8 Ω (S~11~ = −9,12 dB), mang thành phần dung kháng khiến điểm này nằm ngay ngoài vòng VSWR = 1,925. Ở băng cao, Z~in~ = 76,2 − j10,2 Ω (5,40 GHz) phối hợp tốt với 50 Ω.

### Tỷ số trục AR, độ lợi và hiệu suất bức xạ

Hình 4.2 thể hiện đồng thời đặc tuyến AR tại hướng chính (θ = 0°), độ lợi phân cực tròn *Realized Gain* (RHCP/LHCP) và hiệu suất bức xạ η~rad~ của mô hình FR-4 tái lập.

![Đặc tuyến (a) Tỷ số trục AR, (b) Độ lợi CP hướng chính và (c) Hiệu suất bức xạ của mô hình FR-4 gốc](D:/HFSS_Sim/matlab_figs/fig_ar_gain_eff.png){width=14.2}

Trên bản `Perfect E`, băng thấp đạt AR ≤ 3 dB tại **2,391–2,449 GHz** (`58,5 MHz`; min `1,73 dB @ 2,42 GHz`; RHCP `+0,52 dBic`; XPD = `20,04 dB`; η~rad~ = `87,3 %`), băng cao tại **4,996–5,674 GHz** (`677,6 MHz`; min `0,96 dB @ 5,30 GHz`; LHCP `+2,64 dBic`; XPD = `25,19 dB`; η~rad~ = `93,9 %`).

Khi chuyển sang mô hình chuẩn có tổn hao đồng **`FR4_Copper_Ref`** (cầu tích phân `5° × 5°`), sai lệch thực tế do tổn hao dẫn được lượng hóa rõ ràng: hiệu suất bức xạ băng thấp giảm từ `87,3 %` xuống **`83,28 %`** tại cực tiểu AR `2,40 GHz` (dải `81,02–92,02 %`), và băng cao giảm từ `93,9 %` xuống **`91,79 %`** tại cực tiểu AR `5,30 GHz` (dải `91,17–91,80 %`). Điều này chứng minh `Perfect E` đã ước lượng cao hơn thực tế khoảng `2–4 %` tổn hao dẫn. Trên `FR4_Copper_Ref`, ARBW đạt **`68,2 MHz`** (`2,378–2,446 GHz`, min `1,34 dB`, XPD = `22,26 dB`) và **`704,1 MHz`** (`4,994–5,698 GHz`, min `0,81 dB`, XPD = `26,59 dB`), cho giao vùng hữu ích **`IMBW ∩ ARBW`** là **`30,7 MHz`** (`2,416–2,446 GHz`) ở băng thấp và **`704,1 MHz`** ở băng cao.

### Giản đồ bức xạ 2D chuẩn hóa và phân bố 3D toàn cầu

Hình 4.3 trình bày giản đồ bức xạ 2D chuẩn hóa về `0 dB` tại hai tần số tiêu biểu 2,40 GHz và 5,40 GHz (ghi chú rõ tương ứng `xoz/yoz` sau phép xoay trục 90° so với Liang 2015).

![Giản đồ bức xạ 2D chuẩn hóa (0 dB) của mô hình FR-4 tại 2,40 GHz và 5,40 GHz trên hai mặt phẳng chính](D:/HFSS_Sim/matlab_figs/fig_patterns_2d_full.png){width=13.4}

Kết quả khẳng định đặc tính bức xạ hai chiều đảo cực đúng lý thuyết: tại `2,40 GHz`, hướng `+z` là RHCP (`+0,16 dBic` trội hơn LHCP `−17,55 dBic`, XPD = `17,71 dB`) và hướng `−z` đảo sang LHCP (`−0,19 dBic` trội hơn RHCP `−15,43 dBic`, XPD = `15,24 dB`). Tại `5,40 GHz`, hướng `+z` là LHCP (`+2,84 dBic`, XPD = `22,64 dB`) và hướng `−z` đảo sang RHCP (`+2,51 dBic`, XPD = `18,04 dB`).

Phân bố 3D toàn cầu `RealizedGainTotal` kèm hệ trục `(x, y, +z)` (Hình 4.4) cho thấy búp sóng chính nghiêng nhẹ khỏi trục `z` do hình học bán nguyệt và khe mặt đất bất đối xứng: tại `2,42 GHz`, `PeakRealizedGain` = **`1,66 dBi`** ở `(φ = 150°, θ = 60°)` (trên `FR4_Copper_Ref` tại cực tiểu AR `2,40 GHz` là `1,18 dBi`); tại `5,30 GHz`, `PeakRealizedGain` = **`3,79 dBi`** ở `(φ = 130°, θ = 160°)` (trên `FR4_Copper_Ref` là `3,59 dBi`).

![Phân bố bức xạ 3D toàn cầu Realized Gain của mô hình FR-4 gốc tại (a) 2,42 GHz và (b) 5,30 GHz](D:/HFSS_Sim/matlab_figs/fig_gain_3d.png){width=14.0}

## Kiểm chứng đối chứng không mấu/khe (FR4_NoStub_True)

Trong lần chạy đối chứng sơ bộ trước đây, việc chỉ bỏ lệnh trừ khe mà vẫn giữ mặt đất đặc lên tới `H_base = 14 mm` thực chất đã lấp đồng lên vị trí khe thay vì gỡ bỏ mấu `1 mm` bên trái. Để loại bỏ hoàn toàn sai sót hình học này, mô hình **`FR4_NoStub_True`** đã được dựng lại chính xác: cắt thẳng cạnh trên mặt đất trái xuống **`y = 12 mm`** (`[−15; 0] × [0; 12]`), xóa toàn bộ mấu `Top_Stub_L2`, khe chữ nhật, khe ngang trái và khe chữ L, mô phỏng cùng biên đồng hữu hạn `copper` và lưới cầu `5° × 5°` (hội tụ 4 pass, `45.839` tứ diện, `MaxMagDeltaS = 0,001096`). Hình 4.5 đối chiếu trực diện `FR4_Copper_Ref` và `FR4_NoStub_True`.

![So sánh đối chứng giữa cấu trúc đầy đủ (FR4_Copper_Ref) và cấu trúc cắt sạch mấu/khe thật (FR4_NoStub_True) về (a) S11 và (b) AR](D:/HFSS_Sim/matlab_figs/fig_nostub_comparison.png){width=14.0}

Thí nghiệm `FR4_NoStub_True` chốt lại ba kết luận không thể phản bác:

1. **Khung bù bán nguyệt tự tạo hai băng trở kháng rộng:** Khi cắt bỏ sạch mấu/khe, S~11~ ≤ −10 dB vẫn trải rộng ở `2,371–3,005 GHz` (`634,3 MHz`, min `−16,47 dB`) và `5,012–5,973 GHz` (`961,4 MHz`, min `−14,40 dB`).
2. **Nguồn gốc cộng hưởng phụ 3,81 GHz:** Đỉnh sâu `−31,74 dB` tại `3,81 GHz` biến mất hoàn toàn khi gỡ khe, chứng minh dứt khoát cộng hưởng phụ này phát sinh từ cặp khe dưới mặt phẳng đất.
3. **Bản chất phân cực tròn băng thấp và băng cao:** Ở băng thấp, AR tăng vọt lên **`20,36–20,57 dB`** (thuần tuyến tính LP), khẳng định mấu/khe là *bắt buộc* để tạo RHCP quanh 2,4 GHz. Tuy nhiên, ngay cả khi đã sửa triệt để lỗi hình học `H_base = 14 → 12 mm`, ở **băng cao** mô hình `FR4_NoStub_True` vẫn tự đạt **AR = `0,36 dB` tại `5,10 GHz`** (dải AR ≤ 3 dB: `4,800–5,531 GHz`, giao `IMBW ∩ ARBW` = **`519,1 MHz`**, `XPD` cực đại `33,68 dB`). Sự khác biệt so với đường cong nét đứt của Liang [1, Fig. 5] (AR ≥ 4,7 dB) có thể bắt nguồn từ ba nguyên nhân: bề rộng/độ lệch tâm đường cấp `Wf` khác nhau, sự khác biệt giữa cổng `Lumped Port` lý tưởng và đầu nối SMA thực tế, hoặc phương pháp giải/định nghĩa cấu trúc không stub cụ thể của tác giả (như hạ toàn bộ cả cạnh phải xuống 12 mm).

## Khảo sát độ nhạy tham số hình học (W1, L2, Wf)

Hình 4.6 trình bày ảnh hưởng của chiều dài khe chữ L (`W1` = 12,00; 13,00; 13,85; 14,50 mm) lên đặc tuyến S~11~, AR băng thấp và AR băng cao.

![Ảnh hưởng của chiều dài khe chữ L (W1) tới (a) S11, (b) AR băng thấp và (c) AR băng cao](D:/HFSS_Sim/matlab_figs/fig_param_w1.png){width=14.2}

Khi tăng `W1`, đường dẫn dòng theo khe chữ L dài hơn làm cả tâm S~11~ và cực tiểu AR băng thấp dịch xuống tần số thấp (`2,64 → 2,52 → 2,42 → 2,34 GHz`). Với `W1 = 12,00` và `13,00 mm`, S~11~ băng thấp chưa chạm −10 dB (`−7,20` và `−9,60 dB`). Với `W1 = 14,50 mm`, IMBW đạt `401 MHz` (`−20,06 dB`) nhưng điểm lấy mẫu cực tiểu AR nhảy lên `3,96 dB`. Do đó `W1 = 13,85 mm` là điểm cân bằng hợp lý nhất trên FR-4, trong khi AR băng cao hầu như không nhạy với `W1` (`667–686 MHz`).

Hình 4.7 thể hiện ảnh hưởng của bề rộng mấu/khe chữ nhật (`L2`) và bề rộng đường tiếp điện (`Wf`).

![Ảnh hưởng của (a) L2 tới S11, (b) L2 tới AR băng thấp và (c) Wf tới S11 trên mô hình FR-4](D:/HFSS_Sim/matlab_figs/fig_param_l2_wf.png){width=14.2}

Bảng 4.1 tổng hợp đầy đủ các chỉ số định lượng (ghi rõ độ phân giải bước quét rời rạc: các lần quét tham số phụ dùng bước thô `60 MHz` ở băng thấp và `200 MHz` ở băng cao nên giá trị cực tiểu AR có thể bị bỏ qua nhẹ nếu rãnh hẹp hơn bước quét; riêng mô hình gốc và bộ `Goal Verification Suite` dùng bước mịn `20 MHz` / `50 MHz`).

Table: Tổng hợp định lượng kết quả đối chứng và khảo sát tham số trên FR-4

| Cấu hình | IMBW B1 (GHz / MHz) | Min S~11~ B1 (dB @ GHz) | ARBW B1 (GHz / MHz) | Min AR B1 (dB @ GHz) | ARBW B2 (GHz / MHz) |
|---|---|---|---|---|---|
| Gốc `Perfect E` (`13,85; 1,0; 1,53`) | 2,429–2,724 (294,2) | −13,28 @ 2,54 | 2,391–2,449 (58,5) | 1,73 @ 2,42 | 4,996–5,674 (677,6) |
| `FR4_Copper_Ref` (đồng thật) | 2,416–2,724 (308,4) | −13,28 @ 2,53 | 2,378–2,446 (68,2) | 1,34 @ 2,40 | 4,994–5,698 (704,1) |
| `FR4_NoStub_True` (gỡ mấu) | 2,371–3,005 (634,3) | −16,47 @ 2,63 | Không đạt (LP) | 20,36 @ 2,20 | 4,800–5,531 (730,7) |
| `W1 = 12,00 mm` | Không chạm −10 dB | −7,20 @ 2,74 | 2,603–2,640 (37,0) | 0,75 @ 2,64 | 4,981–5,654 (673,0) |
| `W1 = 13,00 mm` | Không chạm −10 dB | −9,60 @ 2,66 | 2,497–2,582 (84,0) | 1,27 @ 2,52 | 5,004–5,672 (667,0) |
| `W1 = 14,50 mm` | 2,311–2,711 (401,0) | −20,06 @ 2,44 | Không đạt (bước 60 MHz) | 3,96 @ 2,34 | 4,973–5,659 (686,0) |
| `L2 = 0,50 mm` | 2,323–2,735 (411,0) | −17,38 @ 2,50 | Không đạt (bước 60 MHz) | 4,56 @ 2,34 | 4,917–5,687 (770,0) |
| `L2 = 1,50 mm` | 2,478–2,723 (245,0) | −12,13 @ 2,58 | 2,437–2,500 (63,0) | 0,51 @ 2,46 | 5,092–5,653 (561,0) |
| `L2 = 3,00 mm` | 2,586–2,706 (120,0) | −10,46 @ 2,64 | Không đạt | 3,49 @ 2,58 | 5,263–5,637 (374,0) |
| `Wf = 1,85 mm` | 2,455–2,592 (137,0) | −10,58 @ 2,52 | *(chỉ quét S11)* | — | — |
| `Wf = 2,15 mm` | Không chạm −10 dB | −9,42 @ 2,34 | *(chỉ quét S11)* | — | — |
| `Wf = 2,45 mm` | 2,265–2,343 (77,0) | −11,19 @ 2,30 | *(chỉ quét S11)* | — | — |

## Đối chiếu và phản biện định lượng công trình gốc

Bảng 4.2 đặt cạnh nhau các thông số của bài báo gốc [1] và kết quả tái lập chuẩn `FR4_Copper_Ref` (đồng nhất đại lượng độ lợi hướng chính θ = 0° để tránh so sánh khập khiễng giữa *broadside* và *3D peak*).

Table: Đối chiếu định lượng giữa công trình Liang [1] và mô hình tái lập chuẩn FR4_Copper_Ref

| Chỉ tiêu hiệu năng | Liang [1] (Sim) | Liang [1] (Meas) | `FR4_Copper_Ref` (HFSS) | Nhận xét / Sai lệch |
|---|---|---|---|---|
| IMBW B1 (GHz / MHz) | 2,30–2,70 (400,0) | 2,375–2,585 (210,0) | 2,416–2,724 (308,4) | Tâm +2,8 %; hẹp −22,9 % |
| IMBW B2 (GHz / MHz) | 4,80–6,80 (2.000,0) | 4,185–6,815 (2.630,0) | 4,915–6,569 (1.653,9) | Tâm −1,0 % |
| ARBW B1 (GHz / MHz) | 2,39–2,43 (40,0) | *(Không ghi số)* | 2,378–2,446 (68,2) | Tâm +0,1 %; rộng hơn |
| ARBW B2 (GHz / MHz) | 5,06–5,70 (640,0) | *(Không ghi số)* | 4,994–5,698 (704,1) | Tâm −0,6 % |
| Cộng hưởng phụ (≈ 3,8 GHz) | Chỉ nêu ngắn (AR kém) | *(Thấy trên Fig. 10)* | −31,74 dB @ 3,81 GHz | Sinh ra bởi khe mặt đất |
| Độ lợi *broadside* B1 / B2 | ≈ 1,5 / ≈ 4,5 dBic | < 2 / 1,3–4,5 dBic | +0,18 / +2,57 dBic @ ARmin | PeakRG 3D: 1,18 / 3,59 dBi |
| Hiệu suất η~rad~ B1 / B2 | *(Không công bố)* | *(Không công bố)* | 83,28 % / 91,79 % | Bổ sung mới (đồng thật) |
| Giao `IMBW ∩ ARBW` B1 | 40,0 MHz (1,66 %) | *(Không xác định)* | 30,7 MHz (1,26 %) | Chưa phủ trọn 83,5 MHz Wi-Fi |

Phản biện khách quan ghi nhận ưu điểm lớn của [1] là kiến trúc bù 1 lớp rất gọn (0,230 × 0,322 × 0,0061 λ~0~ @ 2,30 GHz; *ka* = 1,244), dễ chế tạo mạch in không via. Bốn thiếu sót có bằng chứng rõ ràng gồm: (i) băng thông đo băng thấp tụt −47,5 % (400 → 210 MHz) và tâm băng cao dịch −5,17 % (5,8 → 5,5 GHz), nhưng bài lại kết luận chung *“measured results agree well”* và viết nhầm hướng dịch (*“shifts to high frequency at upper band”* [1, tr. 4]); (ii) không công bố η~rad~, số đo 3-dB ARBW, `Wf`, `L1`, độ dày đồng, tên phần mềm và thiếu bảng so sánh định lượng chuẩn hóa; (iii) ARBW băng thấp mô phỏng chỉ 40 MHz (chưa tới nửa băng Wi-Fi 2,4 GHz); và (iv) thiếu danh từ *“bandwidth”* ngay ở câu kết luận (*“The simulated impedance is 400 MHz…”* [1, tr. 4]).

## Đề xuất và kết quả mô phỏng phương án cải tiến Rogers RO4003C

### Lựa chọn vật liệu Rogers RO4003C và lộ trình tinh chỉnh từ RO_v1 đến RO_v3

Để giảm suy hao điện môi và ổn định dung sai so với FR-4, đồ án đề xuất nâng cấp sang vật liệu cao tần **Rogers RO4003C** (h = 0,813 mm) [15]. Theo datasheet chính thức của Rogers Corporation, cần phân biệt rõ hai thông số hằng số điện môi: **Process Dk = 3,38 ± 0,05** (kiểm soát chất lượng lô theo chuẩn IPC-TM-650 2.5.5.5 tại 10 GHz) và **Design Dk = 3,55** (khuyến nghị cho mô phỏng điện từ mạch vi dải băng rộng). Kịch bản HFSS sử dụng đúng **Design Dk = 3,55** và giá trị **tanδ = 0,0027** (thông số 10 GHz — bảo thủ hơn so với `0,0021` tại 2,5 GHz). Bề rộng đường vi dải 50 Ω tính theo (2.13)–(2.14) đạt **W~f~ = 1,82 mm** (ε~eff~ = 2,7806; **Z~0~ = 50,23 Ω**; λ~g~ = 74,60 mm @ 2,41 GHz).

Quá trình tối ưu trải qua hai vòng mô phỏng thật (ghi nhận minh bạch cả cấu hình chưa đạt lẫn cấu hình đạt):

- **Vòng 1 (RO_v1, RO_v2 — tỷ lệ nhân đồng đều 1,094× theo λg vi dải):** Do ăng-ten đơn cực bù bức xạ phần lớn năng lượng ra không khí chứ không giam trường hoàn toàn trong đế, việc nhân `1,094×` gây *phóng dư ≈ 5,5 %*, kéo ARBW băng thấp của `RO_v1` tụt xuống `2,277–2,344 GHz` (giao `IMBW ∩ ARBW` chỉ `14 MHz` ngoài Wi-Fi), còn `RO_v2` (`Wf = 2,25 mm`) mất phối hợp trở kháng băng thấp (`−8,79 dB`). Đồng thời cấu hình cũ dùng `Perfect E` + `BasisOrder = 1` + cầu `10°` gây sai số tích phân `η_rad = 101,7–102,8 %` ở băng cao.
- **Vòng 2 (`RO_v3`, `RO_v3b` — hiệu chỉnh tỷ lệ thực nghiệm `0,945×`, đồng thật `copper`, cầu `5° × 5°`):** Khắc phục đồng thời cả độ dịch tần lẫn độ chính xác năng lượng bằng `AssignFiniteCond` (`copper`), `BasisOrder = −1` (Mixed Order), `MaxDeltaS = 0,015`, `AirPad = 42 mm` và `Sphere_3D = 5° × 5°`. Kết quả kiểm tra chéo độc lập đạt sai số `max |RadP/AccP − η_rad| ≤ 4,66 × 10⁻¹⁵` trên toàn bộ 8 tệp CSV hiệu suất!

### So sánh ngang hàng FR4_Copper_Ref và RO_v3 / RO_v3b

Hình 4.8 so sánh trực diện giữa mô hình chuẩn đồng thật `FR4_Copper_Ref` và hai thiết kế Rogers RO4003C đã hiệu chỉnh (`RO_v3`, `RO_v3b`).

![So sánh ngang hàng (đồng thật, cầu 5°) giữa FR4_Copper_Ref và Rogers RO4003C (RO_v3, RO_v3b) về (a) S11, (b) AR băng thấp, (c) AR băng cao và (d) hiệu suất bức xạ](D:/HFSS_Sim/matlab_figs/fig_fr4_vs_ro4003c.png){width=14.2}

Bảng 4.3 tổng hợp chi tiết kết quả đối chiếu định lượng giữa `FR4_Copper_Ref`, `RO_v3` và `RO_v3b` (báo cáo trung thực cả hàng `IMBW ∩ ARBW` và giới hạn của từng phương án).

Table: So sánh ngang hàng hiệu năng mô phỏng (đồng thật copper, cầu 5° × 5°, BasisOrder = −1)

| Chỉ tiêu hiệu năng | `FR4_Copper_Ref` | **`RO_v3` (đề xuất)** | `RO_v3b` (`W1=14,20`) | Cải thiện (`RO_v3` vs FR-4) |
|---|---|---|---|---|
| Đế (`Dk` / `tanδ` / `h`) | 4,4 / 0,02 / 0,8 | 3,55 / 0,0027 / 0,813 | 3,55 / 0,0027 / 0,813 | Tổn hao giảm 7,4× |
| Kích thước `Ws × Ls` (mm) | 30,0 × 42,0 | 31,2 × 43,5 | 31,2 × 43,5 | Hiệu chỉnh `k = 0,945×` |
| IMBW B1 (GHz / MHz) | 2,416–2,724 (308,4) | 2,445–2,681 (236,5) | 2,531–2,634 (102,9) | Min `−11,71 dB @ 2,54` |
| ARBW B1 (GHz / MHz) | 2,378–2,446 (68,2) | **2,394–2,471 (77,0)** | 2,440–2,525 (85,0) | **+12,9 %** (+92,5 % vs [1]) |
| Min AR / Max XPD B1 | 1,34 dB / 22,26 dB | **0,86 dB / 26,17 dB** | 0,28 dB / 36,00 dB | **XPD +3,91 dB** |
| **`IMBW ∩ ARBW` B1** | **30,7 MHz** (2,416–2,446) | **26,6 MHz** (2,445–2,471) | Không giao (0 MHz) | 100 % trong Wi-Fi 2,4 GHz* |
| IMBW B2 (GHz / MHz) | 4,915–6,569 (1.653,9) | 5,281–6,387 (1.105,9) | 5,267–6,391 (1.123,7) | Min `−12,85 dB @ 5,87` |
| ARBW B2 (GHz / MHz) | 4,994–5,698 (704,1) | 4,985–5,628 (643,1) | 4,961–5,611 (650,1) | Min `1,34 dB @ 5,25` |
| **`IMBW ∩ ARBW` B2** | **704,1 MHz** | **347,1 MHz** (5,281–5,628) | 343,9 MHz | Phủ UNII-1/2A & 2C |
| **η~rad~ B1 @ ARmin** | 83,28 % (81,0–92,0) | **95,25 % (94,3–98,2)** | 96,29 % (95,2–98,1) | **+11,97 đpt** (< 100 %) |
| **η~rad~ B2 @ ARmin** | 91,79 % (91,2–91,8) | **99,49 % (99,1–99,9)** | 100,05 %† | **+7,70 đpt** (< 100 %) |
| `PeakRG` B1 / B2 @ ARmin | 1,18 / 3,59 dBi | **1,68 / 3,77 dBi** | 1,73 / 3,74 dBi | **+0,50 / +0,18 dB** |

> Ghi chú phân tích đánh đổi: Trên RO_v3, S~11~ đạt −8,39 dB tại 2,40 GHz, −9,12 dB tại 2,42 GHz và −9,84 dB tại 2,44 GHz (chỉ thiếu 0,16–0,88 dB để chạm ngưỡng −10 dB). Do đó vùng giao IMBW ∩ ARBW băng thấp là 26,6 MHz (hơi hẹp hơn 30,7 MHz của FR4_Copper_Ref), mặc dù bản thân ARBW băng thấp rộng tới 77,0 MHz phủ gần trọn Wi-Fi 2,4 GHz. Ở băng cao, RO_v3b dừng sớm ở Pass 3 (MaxMagDeltaS = 0,00556) nên dư +0,05 % đến +0,55 % tích phân, trong khi RO_v3 hội tụ sâu hơn (Pass 4, MaxMagDeltaS = 0,00175) bảo đảm chặt chẽ < 100 % ở mọi tần số.

### Giản đồ bức xạ 2D chuẩn hóa của phương án RO_v3

Hình 4.9 trình bày giản đồ bức xạ 2D chuẩn hóa (`0 dB`) của `RO_v3` tại đúng tần số làm việc trong vùng AR ≤ 3 dB: `2,42 GHz` (cực tiểu AR = `0,86 dB`, XPD = `26,17 dB`) và `5,30 GHz` (nằm trong cả `IMBW` và `ARBW`).

![Giản đồ bức xạ 2D chuẩn hóa (0 dB) của phương án RO_v3 tại 2,42 GHz và 5,30 GHz trên hai mặt phẳng chính HFSS](D:/HFSS_Sim/matlab_figs/fig_ro_patterns.png){width=13.4}

Tại `2,42 GHz`, hướng `+z` phát **RHCP** (`+0,88 dBic`) áp đảo LHCP (`−25,28 dBic`, **XPD = `26,17 dB`**); hướng `−z` đảo cực sang **LHCP** (`+0,63 dBic`, **XPD = `21,14 dB`**). Tại `5,30 GHz`, hướng `+z` phát **LHCP** (`+2,74 dBic`, **XPD = `22,04 dB`**); hướng `−z` đảo cực sang **RHCP** (`+2,63 dBic`, **XPD = `20,92 dB`**).

### Bảng so sánh tổng hợp chuẩn hóa với các công trình công bố

Để hoàn thiện lập luận khoa học không mắc tiêu chuẩn kép, Bảng 4.4 đặt chung các công trình trước đã xác minh số liệu gốc cùng `FR4_Copper_Ref` và `RO_v3` trên cùng hệ quy chiếu kích thước điện λ~0~ và băng thông tương đối.

Table: Bảng so sánh định lượng chuẩn hóa theo λ0 giữa các công trình trước, mô hình tái lập và RO_v3

| Mô hình / Công trình | Lớp / Đế | Kích thước (λ~0~ @ f~thấp~) | IMBW B1 / B2 (%) | ARBW B1 / B2 (%) | Giao B1 | Peak Gain / η~rad~ |
|---|---|---|---|---|---|---|
| Chen & Yung [5] | 1 / CPW | — | 8,7 / 23,0 | 8,4 / 19,24 | — | 3,82 / 3,95 dBi / — |
| Nasimuddin [6] | Nhiều / RO4003+xốp | 0,46 × 0,46 × 0,086 | 16,0 / 12,5 | 6,9 / 0,6 | — | > 5,0 dBic / — |
| Heidari [7] | Nhiều / ε~r~=2,2+khí | 0,405 × 0,405 × 0,023* | > 20 MHz | — | — | 6,78 / 6,46 dBi / ≈ 98 % |
| Liang [1] (Sim) | 1 / FR-4 | 0,241 × 0,338 × 0,0064 | 16,00 / 34,48 | 1,66 / 11,90 | 40,0 MHz | — / — |
| `FR4_Copper_Ref` | 1 / FR-4 (`Cu`) | 0,241 × 0,338 × 0,0064 | 12,00 / 28,80 | 2,83 / 13,17 | 30,7 MHz | 1,18 / 3,59 dBi / 83,3–91,8 % |
| **`RO_v3` (đề xuất)** | **1 / RO4003C (`Cu`)** | **0,252 × 0,351 × 0,0066** | **9,23 / 18,96** | **3,16 / 12,12** | **26,6 MHz** | **1,68 / 3,77 dBi / 95,3–99,5 %** |

> Ghi chú: Với [7], kích thước chỉ tính riêng tấm patch chưa gồm mặt đất; với `FR4_Copper_Ref` và `RO_v3`, kích thước điện chuẩn hóa tại `2,41 GHz` (`2,42 GHz` với `RO_v3`), cột `Peak Gain` là `PeakRealizedGain` tại cực tiểu AR tương ứng từng băng. Các ô “—” phản ánh số liệu không công bố trong phần tóm tắt/tài liệu mở.

# Kết luận và hướng phát triển

**1. Kết quả đạt được**

Đồ án đã hoàn thành đầy đủ bốn mục tiêu đặt ra với dữ liệu mô phỏng thực tế đã kiểm chứng chặt chẽ trên ANSYS HFSS 2020 R1.

Về mặt lý thuyết, đồ án hệ thống hóa nhất quán các thông số đặc trưng ăng-ten, giới hạn Chu–McLean phân biệt rõ chế độ phân cực tuyến tính và phân cực tròn, quy ước IEEE Std 145-2013, công thức vi dải Hammerstad/Pozar, nguyên lý bù Babinet trên đế điện môi và ánh xạ chính xác phép xoay hệ trục 90° giữa mô hình HFSS và bài báo gốc Liang 2015. Mọi phép tính với hằng số tốc độ ánh sáng thống nhất đều khớp nhau.

Về mặt mô phỏng và tự động hóa, kịch bản IronPython 2.7 gốc vận hành ổn định trên máy tính 8 GB RAM với sáu cải tiến khắc phục lỗi đặc thù của HFSS 2020 R1, đặc biệt chuyển sang mô hình đồng hữu hạn (`AssignFiniteCond`, `copper`), bậc hàm trộn (`BasisOrder = −1`), ngưỡng hội tụ `MaxDeltaS = 0,015`, hộp khí `42 mm` và lưới cầu trường xa `5° × 5°`. Kết quả kiểm tra chéo độc lập bảo toàn năng lượng đạt sai số số học máy và hiệu suất bức xạ của cả `FR4_Copper_Ref` lẫn `RO_v3` đều chặt chẽ dưới 100 %.

Về mặt đối chứng và phản biện, thí nghiệm `FR4_NoStub_True` sau khi cắt sạch mấu đồng mặt đất trái xuống `y = 12 mm` đã chứng minh chắc chắn hai điểm cốt lõi: cộng hưởng phụ `3,81 GHz` bắt nguồn từ các khe dưới mặt đất và mấu/khe là điều kiện bắt buộc để tạo phân cực tròn ở băng thấp; trong khi ngay cả khi không còn mấu/khe, bản thân cấu trúc bù bán nguyệt bất đối xứng vẫn tự duy trì được phân cực tròn băng cao với cực tiểu rất sâu `0,36 dB` tại `5,10 GHz`. Báo cáo cũng lập bảng so sánh chuẩn hóa định lượng với các công trình đã xác minh số liệu gốc.

Về mặt cải tiến thiết kế, phương án `RO_v3` trên đế Rogers RO4003C (Design Dk = 3,55; tanδ = 0,0027; h = 0,813 mm) vượt trội rõ rệt so với `FR4_Copper_Ref` khi so sánh ngang hàng: hiệu suất bức xạ tăng `+11,97` điểm phần trăm ở băng thấp (`83,28 %` lên `95,25 %`) và `+7,70` điểm phần trăm ở băng cao (`91,79 %` lên `99,49 %`), độ lợi thực tế đỉnh tăng `+0,50 dB` ở băng thấp và `+0,18 dB` ở băng cao, băng thông tỷ số trục 3 dB băng thấp mở rộng lên `77,0 MHz` (tăng `+12,9 %` so với FR-4 và `+92,5 %` so với con số `40 MHz` công bố trong bài gốc), đạt độ phân lập cực chéo `26,17 dB` tại `2,42 GHz` và `22,04 dB` tại `5,30 GHz`.

**2. Hạn chế của đồ án**

Đồ án còn ba hạn chế khách quan. Thứ nhất, mô hình dùng cổng kích thích tập trung thay vì đầu nối đồng trục SMA vật lý kèm cáp đo, nên chưa mô phỏng ký sinh bức xạ và tổn hao chuyển tiếp từ đầu nối. Thứ hai, trên `RO_v3`, đường `S11` trong khoảng `2,40–2,44 GHz` còn nằm sát trên ngưỡng `−10 dB` (`−8,39` đến `−9,84 dB`) khiến giao vùng hữu ích `IMBW ∩ ARBW` băng thấp chỉ đạt `26,6 MHz` (hơi hẹp hơn `30,7 MHz` của `FR4_Copper_Ref`) dù bản thân dải `ARBW` rất rộng `77,0 MHz`; đồng thời giao vùng băng cao co lại từ `704,1 MHz` còn `347,1 MHz`. Thứ ba, do giới hạn điều kiện thực hành, đề tài chưa gia công mẫu mạch in và đo kiểm trong buồng tối không phản xạ.

**3. Hướng phát triển tiếp theo**

Từ kết quả `RO_v3` và `RO_v3b`, hướng phát triển trực tiếp là giữ nguyên khung kích thước và độ rộng khe của `RO_v3` đồng thời thực hiện tinh chỉnh phối hợp trở kháng đường tiếp điện (thử nghiệm bậc biến trở vi dải hoặc `stub` phối hợp ngắn tại cổng vào) nhằm kéo sâu `S11` xuống dưới `−12 dB` trong toàn bộ dải `2,39–2,48 GHz`, qua đó khai thác trọn vẹn `77–85 MHz` băng thông phân cực tròn sẵn có để phủ toàn bộ chuẩn Wi-Fi 2,4 GHz. Bước tiếp theo là bổ sung mô hình 3D đầu nối SMA, gia công mạch in mẫu trên Rogers RO4003C và đo kiểm thông số tán xạ cùng giản đồ bức xạ trong buồng tối để hoàn thiện bộ dữ liệu đối chiếu thực nghiệm.

# Tài liệu tham khảo

[1] W. Liang, Y.-C. Jiao, Y. Luan, and C. Tian, “A dual-band circularly polarized complementary antenna,” *IEEE Antennas Wireless Propag. Lett.*, vol. 14, pp. 1153–1156, 2015, doi: 10.1109/LAWP.2015.2392787.

[2] C. A. Balanis, *Antenna Theory: Analysis and Design*, 4th ed. Hoboken, NJ, USA: John Wiley & Sons, 2016.

[3] P. Nayeri, K.-F. Lee, A. Z. Elsherbeni, and F. Yang, “Dual-band circularly polarized antennas using stacked patches with asymmetric U-slots,” *IEEE Antennas Wireless Propag. Lett.*, vol. 10, pp. 492–495, 2011, doi: 10.1109/LAWP.2011.2153820.

[4] T. S. Ooi, S. K. A. Rahim, and B. P. Koh, “2.45 GHz and 5.8 GHz compact dual-band circularly polarized patch antenna,” *J. Electromagn. Waves Appl.*, vol. 24, no. 11–12, pp. 1473–1482, 2010, doi: 10.1163/156939310792149713.

[5] C. Chen and E. K. N. Yung, “Dual-band dual-sense circularly-polarized CPW-fed slot antenna with two spiral slots loaded,” *IEEE Trans. Antennas Propag.*, vol. 57, no. 6, pp. 1829–1833, Jun. 2009, doi: 10.1109/TAP.2009.2019990.

[6] Nasimuddin, Z. N. Chen, and X. Qing, “Dual-band circularly polarized S-shaped slotted patch antenna with a small frequency-ratio,” *IEEE Trans. Antennas Propag.*, vol. 58, no. 6, pp. 2112–2115, Jun. 2010, doi: 10.1109/TAP.2010.2046851.

[7] A. A. Heidari, M. Heyrani, and M. Nakhkash, “A dual-band circularly polarized stub loaded microstrip patch antenna for GPS applications,” *Prog. Electromagn. Res.*, vol. 92, pp. 195–208, 2009, doi: 10.2528/PIER09032401.

[8] G. Li, H. Zhai, T. Li, L. Li, and C. Liang, “A compact antenna with broad bandwidth and quad-sense circular polarization,” *IEEE Antennas Wireless Propag. Lett.*, vol. 11, pp. 791–794, Jul. 2012, doi: 10.1109/LAWP.2012.2207874.

[9] L. Guo, S. Wang, X. Chen, and C. Parini, “A small printed quasi-self-complementary antenna for ultra-wide-band systems,” *IEEE Antennas Wireless Propag. Lett.*, vol. 8, pp. 554–557, 2009.

[10] C.-C. Lin, C.-Y. Huang, and G.-H. Chen, “Obtuse pie-shaped quasi-self-complementary antenna for WLAN applications,” *IEEE Antennas Wireless Propag. Lett.*, vol. 12, pp. 353–355, 2013, doi: 10.1109/LAWP.2013.2251092.

[11] J. S. McLean, “A re-examination of the fundamental limits on the radiation *Q* of electrically small antennas,” *IEEE Trans. Antennas Propag.*, vol. 44, no. 5, pp. 672–676, May 1996, doi: 10.1109/8.496253.

[12] *IEEE Standard for Definitions of Terms for Antennas*, IEEE Std 145-2013 (Revision of IEEE Std 145-1993), doi: 10.1109/IEEESTD.2014.6758443.

[13] E. O. Hammerstad, “Equations for microstrip circuit design,” in *Proc. 5th Eur. Microw. Conf. (EuMC)*, Hamburg, Germany, Sept. 1975, pp. 268–272.

[14] D. M. Pozar, *Microwave Engineering*, 4th ed. Hoboken, NJ, USA: John Wiley & Sons, 2012.

[15] Rogers Corporation, *RO4000 Series High Frequency Circuit Materials — Data Sheet (RO4003C)*, Process Dk = 3.38 ± 0.05 (10 GHz), Design Dk = 3.55, Df = 0.0027 (10 GHz) / 0.0021 (2.5 GHz).

# Phụ lục

## Phụ lục A. Tổng hợp kích thước hình học và nhật ký hội tụ

Bảng PL.1 liệt kê đầy đủ tham số hình học của toàn bộ các biến thể đã mô phỏng thật trong dự án để bảo đảm tính tái lập hoàn toàn.

Table: Bảng tham số hình học đầy đủ (mm) của các thiết kế FR-4 và Rogers RO4003C

| Biến HFSS | FR-4 gốc | `RO_v1` | `RO_v2` | **`RO_v3`** | `RO_v3b` |
|---|---|---|---|---|---|
| `Ws × Ls` | 30,0 × 42,0 | 33,0 × 46,0 | 33,0 × 46,0 | **31,2 × 43,5** | 31,2 × 43,5 |
| `H_sub` | 0,800 | 0,813 | 0,813 | **0,813** | 0,813 |
| `R_semi` | 12,0 | 13,0 | 13,0 | **12,3** | 12,3 |
| `H_gnd_L` | 12,0 | 13,1 | 13,1 | **12,4** | 12,4 |
| `H_gnd_R` | 13,0 | 14,2 | 14,2 | **13,4** | 13,4 |
| `s_gap` | 1,0 | 1,1 | 1,2 | **1,0** | 1,0 |
| `Wf` | 1,53 | 1,82 | 2,25 | **1,82** | 1,82 |
| `W_stub` | 3,0 | 3,5 | 3,5 | **3,3** | 3,3 |
| `L2` | 1,0 | 1,1 | 1,2 | **1,15** | 1,25 |
| `W_slot_L` | 12,85 | 14,0 | 14,0 | **13,2** | 13,2 |
| `W1` | 13,85 | 15,1 | 15,1 | **14,45** | 14,20 |

Bảng PL.2 ghi nhận chi tiết thống kê lưới phần tử hữu hạn, độ hội tụ và bộ nhớ RAM đỉnh của bốn mô hình kiểm chứng trong `D:\HFSS_Sim\Goal_Verification_Suite.aedt`.

Table: Nhật ký hội tụ, số phần tử tứ diện và bộ nhớ RAM đỉnh (ANSYS HFSS 2020 R1)

| Thiết kế | Bậc hàm | Pass | Số tứ diện (Sub / Air) | `MaxMagDeltaS` | RAM đỉnh | Thời gian |
|---|---|---|---|---|---|---|
| `RO_v3` | Mixed (`1,026`) | 4 | 47.351 (16.381 / 30.970) | 0,001745 (≤ 0,015) | 2,53 GB | 33p 08s |
| `FR4_NoStub_True` | Bậc 1 (`1,000`) | 4 | 45.839 (15.895 / 29.944) | 0,001096 (≤ 0,020) | 2,43 GB | 40p 32s |
| `FR4_Copper_Ref` | Mixed (`1,024`) | 4 | 46.340 (16.585 / 29.755) | 0,002219 (≤ 0,015) | 1,70 GB | 35p 08s |
| `RO_v3b` | Mixed (`1,021`) | 3 | 40.153 (13.859 / 26.294) | 0,005563 (≤ 0,015) | 1,64 GB | 35p 06s |

## Phụ lục B. Trích đoạn kịch bản IronPython 2.7 (HFSS 2020 R1)

Đoạn mã cốt lõi thiết lập biên đồng hữu hạn (`AssignFiniteCond`), cổng tập trung (`AssignLumpedPort`) và lưới thích ứng bậc hỗn hợp (`BasisOrder = -1`) trích từ `D:\HFSS_Sim\run_goal_verification_suite.py`:

```python
# 1. Bien dong huu han (HFSS 2020 R1 dung AssignFiniteCond)
oBoundary.AssignFiniteCond([
    "NAME:Cond_Metals",
    "Objects:=", ["Top_Patch", "Ground"],
    "UseMaterial:=", True, "Material:=", "copper",
    "UseThickness:=", False, "Roughness:=", "0um",
    "InfGroundPlane:=", False, "IsTwoSided:=", False, "IsInternal:=", True
])

# 2. Cong tap trung 50 Ohm voi toa do so thuc cho IntLine
oBoundary.AssignLumpedPort([
    "NAME:P1", "Objects:=", ["PortSheet"],
    "DoDeembed:=", False, "RenormalizeAllTerminals:=", True,
    ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
     ["NAME:IntLine", "Coordinate System:=", "Global",
      "Start:=", ["-0.91mm", "0mm", "0mm"],
      "End:=", ["-0.91mm", "0mm", "0.813mm"]],
     "AlignmentGroup:=", 0, "CharImp:=", "Zpi", "RenormImp:=", "50ohm"]],
    "Impedance:=", "50ohm"
])

# 3. Thiet lap luoi thich ung & mat cau tich phan truong xa 5 deg
oAnalysis.InsertSetup("HfssDriven", [
    "NAME:Setup1", "Frequency:=", "5.8GHz",
    "MaxDeltaS:=", 0.015, "MaximumPasses:=", 14,
    "PercentRefinement:=", 25, "BasisOrder:=", -1,
    "DoLambdaRefine:=", True, "DoMaterialLambda:=", True
])
oRad.InsertFarFieldSphereSetup([
    "NAME:Sphere_3D", "CSDefinition:=", "Theta-Phi",
    "ThetaStart:=", "0deg", "ThetaStop:=", "180deg", "ThetaStep:=", "5deg",
    "PhiStart:=", "0deg", "PhiStop:=", "360deg", "PhiStep:=", "5deg"
])
```
