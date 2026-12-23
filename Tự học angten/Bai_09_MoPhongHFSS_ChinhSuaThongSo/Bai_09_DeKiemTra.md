# BÀI KIỂM TRA SỐ 09: MÔ PHỎNG 3D EM ANSYS HFSS, BẮT BỆNH & TÙY CHỈNH THÔNG SỐ ANTEN

> **Thời gian làm bài gợi ý:** 45 phút | **Thang điểm:** 10.0 điểm | **Hình thức:** Tự luận thực chiến (tự tư duy 100%, ghi rõ từng bước tính toán và đơn vị).

---

### Câu 1 (2.0 điểm — Thiết lập chuẩn HFSS cho anten băng kép)
Một kỹ sư đang mô phỏng một anten băng kép hoạt động tại **2.4 GHz & 5.8 GHz**, cần quét tần số từ **$1.8\text{ GHz}$ đến $7.0\text{ GHz}$** trên ANSYS HFSS 2020 R1.
- **(a)** (0.75đ) Phải đặt **Solution Frequency ($f_{\text{sol}}$)** ở vùng tần số nào (`2.4 GHz` hay `5.8–6.0 GHz`)? Giải thích rõ lý do bằng bản chất của **lưới tứ diện FEM**!
- **(b)** (0.75đ) Tính khoảng đệm tối thiểu **`AirPad`** (đơn vị **mm**) từ mép anten tới vách hộp **`AirBox` (Radiation Boundary)**. Cho biết bạn phải tính `AirPad` dựa trên **tần số nào** trong dải $1.8\text{–}7.0\text{ GHz}$, và nêu hậu quả nếu đặt `AirBox` quá sát anten!
- **(c)** (0.50đ) Để vẽ đường cong **$S_{11}$ mịn** (bước `0.01 GHz`) và vẽ đồ thị **tỷ số trục $AR(f)$** theo tần số, mỗi loại phải chọn kiểu quét **`Interpolating`** hay **`Discrete`**? Giải thích ngắn gọn tại sao!

---

### Câu 2 (2.0 điểm — Lumped Port, Wave Port, Integration Line & De-embedding)
Một anten Microstrip Patch được cấp nguồn bằng đường vi dải $50\ \Omega$ có bề rộng **$W_f = 3.0\text{ mm}$** trên đế điện môi dày **$h = 1.6\text{ mm}$**. Chiều dài đoạn đường dẫn feed từ mép bo mạch (nơi đặt cổng) đi vào tới sát mép Patch là **$L_f = 15\text{ mm}$**.
- **(a)** (0.75đ) Nếu dùng **Wave Port**, hãy tính **khoảng kích thước chuẩn** ($W_{\text{port}} \times H_{\text{port}}$, đơn vị **mm**). Nêu hậu quả điện từ nếu vẽ Wave Port **quá nhỏ** hoặc **quá lớn**!
- **(b)** (0.75đ) Vì sao bắt buộc phải bật **De-embedding** một đoạn đúng bằng **`15 mm`** nếu kỹ sư muốn đọc trực tiếp trở kháng thực **$Z_{\text{patch}}$** của anten trên đồ thị Smith Chart?
- **(c)** (0.50đ) Khi ghép thành **mảng 2 phần tử** dùng 2 cổng `P1` và `P2`, điều gì sẽ xảy ra với pha và giản đồ bức xạ nếu ở `P1` vẽ **Integration Line** hướng **từ GND lên line**, còn ở `P2` lỡ vẽ ngược **từ line xuống GND**?

---

### Câu 3 (2.5 điểm — Ca lâm sàng Bắt bệnh & Tùy chỉnh Thông số)
Bạn mô phỏng một anten Microstrip Patch có mục tiêu cộng hưởng tại **$f_{\text{target}} = 2.45\text{ GHz}$** với kích thước ban đầu: **$W = 37.3\text{ mm}$**, **$L = 28.8\text{ mm}$**, độ sâu rãnh inset **$y_0 = 8.0\text{ mm}$**. Kết quả HFSS sau khi hội tụ ($\Delta S = 0.015$, đã De-embed) trả về:
- Đáy $|S_{11}|$ rơi tại **$f_{\text{sim}} = 2.56\text{ GHz}$** với độ sâu chỉ **$-8.1\text{ dB}$**.
- Đọc marker trên **Smith Chart** tại $2.56\text{ GHz}$ thấy **$Z_{in} = 115 + j3\ \Omega$**.

Hãy đóng vai kỹ sư RF bắt bệnh và kê đơn chỉnh sửa **chỉ trong 1 vòng chạy**:
- **(a)** (1.25đ) Tần số cộng hưởng mô phỏng đang **cao hơn hay thấp hơn** mục tiêu bao nhiêu **%**? Cần **tăng hay giảm** chiều dài **$L$** và ước tính giá trị **$L_{\text{mới}}$** (mm) theo quy luật tỷ lệ nghịch $L_{\text{mới}} \approx L \cdot (f_{\text{sim}} / f_{\text{target}})$?
- **(b)** (1.25đ) Tại sao $|S_{11}|$ chỉ đạt **$-8.1\text{ dB}$** dù phần ảo ($+j3\ \Omega$) đã gần bằng $0$? *(Kiểm chứng nhanh bằng công thức $|\Gamma|$ hoặc giải thích rõ bản chất vật lý!)* Cần **tăng hay giảm** độ sâu rãnh inset **$y_0$** để kéo điện trở từ $115\ \Omega$ về $50\ \Omega$?

---

### Câu 4 (1.5 điểm — Chẩn đoán & Tối ưu Anten Bù CP Liang 2015 trên HFSS)
Bạn chạy mô phỏng anten bù phân cực tròn (CP) băng kép trên laptop **8 GB RAM** bằng `ANSYS HFSS 2020 R1` và gặp **3 tình huống thực tế** sau. Hãy nêu rõ **nguyên nhân + cách khắc phục** cụ thể cho từng tình huống:
- **(a)** (0.50đ) Máy báo lỗi **`Out of Memory`** ngay ở Adaptive Pass 3 vì đã gán lệnh seed lưới **`0.4 mm`** lên toàn bộ mặt đồng trên và mặt đất.
- **(b)** (0.50đ) Chạy script IronPython 2.7 báo lỗi không tìm thấy / lỗi thực thi đường dẫn trong **`D:\Thiết kế ăng ten\...`** và báo lỗi `Can not create property named 'R'`.
- **(c)** (0.50đ) Tại **$2.41\text{ GHz}$**, độ phản xạ $|S_{11}| = -18\text{ dB}$ rất đẹp nhưng tỷ số trục **$AR = 7.5\text{ dB}$** (trượt chuẩn phân cực tròn!). Cần soi đồ thị/hoạt ảnh nào và chỉnh cấu trúc nào để đưa $AR$ xuống $\le 3\text{ dB}$?

---

### Câu 5 (2.0 điểm — Phỏng vấn Kỹ sư Mô phỏng EM Viettel lương 20 triệu)
Một đồng nghiệp mới chạy HFSS chỉ đến **Adaptive Pass 2** với sai số **$\Delta S = 0.09$**, thấy đường $S_{11}$ đã tụt đẹp xuống **$-16\text{ dB}$** liền dừng lại, xuất báo cáo và đề nghị gửi file **Gerber đi đặt gia công PCB thật ngay lập tức**!

Với vai trò Trưởng nhóm RF/Anten:
- **(a)** (1.0đ) Bạn phản biện thế nào về **tính hội tụ (Convergence)** và rủi ro thực tế nếu đặt mạch ngay lúc này?
- **(b)** (1.0đ) Bạn yêu cầu đồng nghiệp phải kiểm tra bổ sung **ít nhất 3 tiêu chí xác nhận độ tin cậy mô phỏng** nào trước khi bạn ký duyệt xuất Gerber?
