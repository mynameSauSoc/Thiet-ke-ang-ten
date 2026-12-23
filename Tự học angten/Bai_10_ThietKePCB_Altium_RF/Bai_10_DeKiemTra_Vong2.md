# BÀI KIỂM TRA SỐ 10 — VÒNG 2 (CHUẨN KỸ SƯ PCB RF VIETTEL 20 TRIỆU)
### *(Thời gian làm bài: 40 phút | Thang điểm: 10.0 điểm | Tự làm độc lập không mở giáo trình)*

---

> **Quy định trình bày:**
> - Ghi rõ công thức áp dụng, từng bước đổi đơn vị và đơn vị của kết quả cuối cùng.
> - Giải thích mạch lạc **bản chất vật lý** và **thao tác cụ thể trên Altium Designer / đặt hàng xưởng**.

---

### Câu 1 (3.0 điểm) — Tính thực tế $\varepsilon_{reff}$ & Suy hao `dB/cm` từ Thru Line trên VNA
Bạn vừa nhận lô Panel `100 × 100 mm` từ xưởng và đo đoạn **Thru Line dài $L_{\text{line}} = 50\text{ mm}$** (có 2 đầu SMA đã de-embed) trên máy VNA. Quét từ $f_1 = 2.0\text{ GHz}$ đến $f_2 = 4.0\text{ GHz}$ ($\Delta f = 2.0\text{ GHz}$), bạn đo được độ trễ pha unwrapped của $S_{21}$ thay đổi đúng **$|\Delta\phi| = 216^\circ$**, và tại $4.0\text{ GHz}$ biên độ **$|S_{21}| = -1.25\text{ dB}$**. *(Cho $c = 3 \times 10^8\text{ m/s}$.)*
- **(a)** Tính hằng số điện môi hiệu dụng thực tế **$\varepsilon_{reff}$** của đường truyền này.
- **(b)** Tính suy hao đường truyền theo đơn vị **`dB/cm`** tại $4.0\text{ GHz}$.
- **(c)** Nếu mô phỏng HFSS trước đó giả sử $\varepsilon_{reff} = 3.20$ nhưng thực tế đo ra con số ở câu **(a)**, thì tần số cộng hưởng $f_0$ đo thật của chiếc Patch trên cùng tấm mạch này sẽ bị **dịch lên cao hơn hay tụt xuống thấp hơn** so với mô phỏng? Vì sao?

---

### Câu 2 (2.5 điểm) — Bẫy Lớp mạ bề mặt `ENIG` ở cao tần
Một bạn sinh viên đặt mạch anten mảng `5.8 GHz` và mảng `24 GHz` tại xưởng, chọn lớp mạ **`ENIG` (mạ Vàng – Niken)** với suy nghĩ *"vàng dẫn điện cực tốt nên mạch RF sẽ ít suy hao nhất!"*.
- Hãy bác bỏ ngộ nhận này bằng kiến thức **Skin Depth ($\delta \approx 0.87\ \mu\text{m}$ @ `5.8 GHz`)** và bản chất lớp **Niken** nằm dưới lớp vàng `0.05 µm`.
- Đề xuất **2 lớp mạ thay thế chuẩn RF cao tần** (giải thích ngắn gọn ưu điểm từng loại).

---

### Câu 3 (2.5 điểm) — Bẫy `Thermal Relief` & `Return Path Split` trên Altium
- **(a)** Giải thích tại sao trên Altium Designer, với các chân `GND` của đầu nối SMA, tụ/cuộn cảm song song mạng $\Pi$ `0402` và Via Stitching phải đổi từ **`Thermal Relief`** sang **`Direct Connect`** (chú ý tính thử cảm kháng $X_L = 2\pi f L$ của cảm ký sinh $L = 0.4\text{ nH}$ tại `5.8 GHz` để thấy mức độ nghiêm trọng!).
- **(b)** Trên bo 4 lớp, một đồng nghiệp lỡ đi 1 đường tín hiệu số `SPI` cắt ngang trên lớp **`L2 GND`** ngay bên dưới đường `50 Ω` dẫn ra anten. Điều gì xảy ra với dòng hồi tiếp RF và hiệu năng của mạch?

---

### Câu 4 (2.0 điểm) — Phỏng vấn Kỹ sư PCB RF Viettel (20 triệu)
Trước khi bấm nút gửi gói file **Gerber (`.zip`)** sang xưởng gia công mạch RF, bạn hãy liệt kê **4 hạng mục kiểm tra sống còn** trong Gerber Viewer & thông số đặt hàng xưởng (`Stackup`, `kích thước SMA`, `lớp sơn xanh`, `Drill/Clearance`) để tránh rủi ro mất trắng tiền in mạch!

---
*— Hết — Chúc bạn chinh phục 10/10 ở Vòng 2!*
