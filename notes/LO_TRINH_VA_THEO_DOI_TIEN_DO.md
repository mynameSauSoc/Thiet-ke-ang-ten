# 🗺️ LỘ TRÌNH LÀM CHỦ ANTEN, TRUYỀN SÓNG & PCB RF (CHUẨN OFFER 20 TRIỆU)

> **Học viên:** Sinh viên năm 3 ĐTVT – ĐHBKHN  
> **Mốc 1 (Tuần 1–12 / 3 tháng):** Hoàn thiện nền tảng + 5 họ anten HFSS + Chế tạo & đo VNA mạch thật tại Lab + **CV & Portfolio gây sốc**.  
> **Mốc 2 (Tuần 13–24 / 6+ tháng):** Nâng cao (Mảng pha / MIMO / Dual-Band CP cải tiến) + Sản phẩm thực tế ngoài đời + Báo cáo/Bài báo IEEE + **Đồ án tốt nghiệp & Offer 20 triệu**.  
> **Ngân sách phần cứng:** ~1.000.000 VNĐ (tận dụng VNA & thiết bị đo tại Lab trường).

---

## 1. Phân bổ Ngân sách 1.000.000 VNĐ (Tối ưu hiệu quả cao nhất)

| Hạng mục | Dự toán (VNĐ) | Mẹo kỹ sư tối ưu chi phí |
| :--- | :---: | :--- |
| Gia công **1–2 Panel PCB FR-4** (ghép 3–4 anten lên 1 tấm 100×100 mm) | 350.000 – 450.000 | Ghép chung Patch 5.8 GHz + IFA 2.4 GHz + Quasi-Yagi/Liang lên cùng 1 panel 2 lớp 1.6 mm (hoặc 0.8 mm) để chỉ tốn 1 lần phí gia công & vận chuyển |
| Đầu nối **SMA cái cạnh mạch** (Edge-launch 50 Ω, 10 chiếc) + cáp SMA-SMA | 180.000 – 220.000 | Chọn đúng khe dày PCB (0.8 mm hoặc 1.6 mm), mạ vàng tốt |
| **Kit tụ & cuộn cảm RF SMD 0402/0603** (dải 0.5–22 pF, 1–22 nH) | 250.000 – 300.000 | Bắt buộc để thực hành hàn & tune mạng phối hợp $\Pi$ ngay trên VNA |
| Dự phòng (thiếc hàn tốt, dao cắt đồng/đầu nối phụ, hộp nhựa test vỏ) | 100.000 | Dùng đo ảnh hưởng vỏ nhựa / tay người lên tần số cộng hưởng |
| **Tổng cộng** | **~900.000 – 1.000.000** | **VNA / Phòng đo:** Xin phép thầy cô lên Lab Trường Điện – Điện tử ĐHBKHN |

---

## 2. Kế hoạch 2 Sprint Chi tiết

### 🚀 SPRINT 1 (Tuần 1–12): Mục tiêu NỘP CV GÂY SỐC (3 tháng)

| Tuần | Chủ đề chính | Nguồn slide & sách | Sản phẩm đầu ra (Deliverable) | Gate kiểm định | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | **Buổi 1–2:** Cơ chế bức xạ, $Z_A, \Gamma, VSWR, S_{11}, e_{cd}$, Đồ thị bức xạ, $D_0, G, G_{realized}$, Phân cực (AR, PLF) | Slide Ch.1, Ch.2 (tr.1–48) | Sổ tay Buổi 1–2 + Giải VinaSat-2 & bài băng thông Ka-band | Vượt 100% câu phản biện Gate 1.1 & 1.2 | 🔄 Đang học (Buổi 1) |
| **2** | **Buổi 3–4:** Chiều dài & Khẩu độ hiệu dụng, Friis, Radar, **Smith Chart & Phối hợp trở kháng** (L-network, Stub, $\lambda/4$) | Slide Ch.2 (tr.49–59) + Pozar Ch.2, 5 | Tự tay giải 10 bài Smith Chart + Script Python kiểm chéo | Đọc & phối hợp Smith Chart trong < 3 phút | ⬜ |
| **3** | **Buổi 5–6:** Phương trình Maxwell/Thế $\vec{A},\vec{F}$, Dipole ngắn/$\lambda/2$/bất kỳ, Lý thuyết ảnh (PEC/PMC), Monopole + Anten Mảng | Slide Ch.3, Ch.4 + File viết tay | Viết `rf_toolkit.py` vẽ 6 nguồn nguyên tố, dipole & mảng quét pha | Giải thích được Grating Lobe, Dolph-Chebyshev | ⬜ |
| **4** | **Buổi 7–8:** Truyền sóng vô tuyến, Fresnel, Vedenski (mặt đất phẳng/cong), Đối lưu, Điện ly, Vệ tinh + **Link Budget hệ thống** | Slide Ch.7, Ch.8 + `Tóm tắt lí thuyết.pdf` | Bảng tính Link Budget hoàn chỉnh (Wi-Fi/UAV/Vệ tinh) bằng Python | **GATE TỔNG LÝ THUYẾT:** Đề thi 25 câu + Vấn đáp 30p | ⬜ |
| **5** | **HFSS Họ 1 & 2:** Dipole $\lambda/2$ / Monopole GND hữu hạn + **Microstrip Patch 5.5 GHz RO4003** (BT Ch.5) | Slide Ch.3, Ch.5 (tr.37–38) | 3 bản Patch: Inset-feed, CP vát góc, U-slot băng rộng | Nắm chắc Lumped vs Wave Port, Mesh, `Jsurf` | ⬜ |
| **6** | **HFSS Họ 3:** **PCB IFA / Meandered Monopole 2.4 GHz** (IoT thực chiến) + Mô phỏng vỏ nhựa ABS | Tài liệu TI AN043 + Slide Ch.5 | Bản mô phỏng IFA 2.4 GHz hoàn chỉnh + phân tích dịch tần do vỏ | Tự chỉnh $f_0$ & $Z_{in}$ trong ≤ 2 lần chạy | ⬜ |
| **7** | **HFSS Họ 4 & 5:** **PCB Quasi-Yagi 2.4/5.8 GHz** (hoặc Helical) + **Pyramidal Horn 12–18 GHz** (sửa lỗi báo cáo mẫu) | Slide Ch.5 + `Báo cáo Horn Mẫu` | File HFSS + Báo cáo sửa lỗi công thức Horn mẫu | Giải thích được vai trò phần tử ký sinh & Waveguide mode | ⬜ |
| **8** | **HFSS Họ 6:** **Mảng 2×2 Patch 5.8 GHz** kèm mạng chia công suất Wilkinson / T-junction 50 Ω | Slide Ch.4, Ch.5 | Mô phỏng hoàn chỉnh mảng 2×2 ($S_{11}$, Gain, SLL, HPBW) | Dự đoán đúng ảnh hưởng của $d$ và mạng feed | ⬜ |
| **9** | **Thiết kế PCB RF trên Altium Designer:** Xuất DXF 1:1 từ HFSS → CPWG 50 Ω → Model SMA 3D → Via Stitching → Pad $\Pi$-network 0402 | Skill `pcb-step5` & `schematic-design` | Bộ Gerber Panel 100×100 mm gồm 3 anten thật (IFA 2.4G + Patch 5.8G + 1 mẫu chọn lọc) | Đặt gia công mạch + mua SMA & kit 0402 (trong 1 triệu) | ⬜ |
| **10** | **Chế tạo & Lên Lab đo VNA (Lần 1):** Hàn SMA, hiệu chuẩn SOLT, đo $S_{11}$ & Smith Chart thực tế | Kinh nghiệm Lab + VNA | Dữ liệu `.s1p` đo thật + Đồ thị so sánh **Sim vs Meas** | Giải thích được nguyên nhân lệch $\Delta f$ bằng con số | ⬜ |
| **11** | **Debug & Tune Phần cứng (Bước ăn tiền 20 triệu):** Hàn tụ/cuộn cảm 0402 vào mạng $\Pi$, đo lại VNA + Test thu phát thực tế (ESP32/Wi-Fi RSSI) | Smith Chart + Kit 0402 | Kéo $|S_{11}| < -15\text{ dB}$ đúng băng; số liệu đo RSSI ngoài trời vs Friis | Chụp đủ ảnh bo thật, màn hình VNA, biểu đồ trước/sau tune | ⬜ |
| **12** | **Đóng gói CV & Portfolio Nộp Thực tập / Tuyển dụng:** CV 1 trang + GitHub RF + PDF Portfolio 5 trang + Mock Interview | Toàn bộ kết quả Tuần 1–11 | **CV hoàn chỉnh + Portfolio in màu + 3 buổi phỏng vấn thử** | **GATE MỐC 3 THÁNG:** Sẵn sàng nộp CV! | ⬜ |

---

### 🏆 SPRINT 2 (Tuần 13–24): Mục tiêu ĐỒ ÁN TỐT NGHIỆP & OFFER 20 TRIỆU

| Tuần | Chủ đề nâng cao & Đồ án | Sản phẩm đầu ra | Trạng thái |
| :---: | :--- | :--- | :---: |
| **13–15** | **Nâng cấp Flagship (Đồ án / Bài báo):** Cải tiến **Liang 2015 Dual-Band CP** (mở rộng 3-dB ARBW băng 2.4 GHz > 85 MHz trên RO4003C/FR4) **HOẶC** **Mảng 2×2 / MIMO 2 cổng** (tính ECC, DG, tương hỗ $S_{21}$) | Thiết kế tối ưu vượt trội so với bài báo gốc + bảng so sánh chuẩn hóa theo $\lambda_0$ | ⬜ |
| **16–18** | **Chế tạo & Đo đạc sản phẩm Flagship:** Gia công thật + Đo VNA + Đo đồ thị bức xạ/Gain tại Lab (nếu có) + Tích hợp ứng dụng thực tế hoàn chỉnh (Drone FPV / Router / Hệ thống IoT tầm xa) | Sản phẩm chạy thật 100%, video demo, dữ liệu Sim vs Meas đầy đủ | ⬜ |
| **19–21** | **Viết Báo cáo Đồ án & Bài báo khoa học tiếng Anh (chuẩn IEEE/TWP):** Nâng cấp file `A_Dual-Band_CP_Complementary_Antenna_Polished_TWP.docx` có đủ kết quả đo thật | Bản thảo hoàn chỉnh sẵn sàng nộp hội nghị/bảo vệ xuất sắc | ⬜ |
| **22–24** | **Sát hạch Phỏng vấn 20 Triệu:** Luyện 30 câu hỏi kỹ thuật RF/Anten/PCB/Truyền sóng sâu + Đàm phán lương & nộp hồ sơ đợt chính thức (VHT, VTX, Qualcomm, VNPT Tech, FDI...) | Chốt Offer mục tiêu ≥ 20 triệu VNĐ | ⬜ |

---

## 3. Nhật ký "Dự đoán sai → Não tiến hóa" (Cập nhật liên tục)

> *Mỗi lần làm bài tập hoặc chạy HFSS mà dự đoán bị sai, ghi ngay 1 dòng vào đây. Đây là kho báu giá trị nhất của cuốn sổ.*

| Ngày | Chủ đề | Tôi đã nghĩ gì? | Sự thật vật lý / kết quả là gì? | Bài học khắc cốt |
| :--- | :--- | :--- | :--- | :--- |
| *(Trống — bắt đầu ghi từ Buổi 1)* | | | | |
