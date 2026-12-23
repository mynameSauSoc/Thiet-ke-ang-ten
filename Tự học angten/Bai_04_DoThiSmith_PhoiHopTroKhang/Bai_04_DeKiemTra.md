# BÀI KIỂM TRA ĐÁNH GIÁ — BÀI 04: ĐỒ THỊ SMITH & PHỐI HỢP TRỞ KHÁNG THỰC CHIẾN
*(Thang điểm: **10.0 điểm** | Thời gian khuyến nghị: **45 phút** | Hình thức: Tự luận & tính toán kỹ sư)*

> **Hướng dẫn làm bài:**
> - Làm độc lập, **không tra giáo trình** khi kiểm tra.
> - Trình bày đầy đủ các bước biến đổi, công thức, và **ghi rõ đơn vị** ($\Omega$, nH, pF, S, mm, dB) ở từng dòng.
> - Cho hằng số tốc độ ánh sáng $c = 3 \times 10^8\text{ m/s}$, trở kháng chuẩn hệ thống $Z_0 = 50\ \Omega$.

---

### Câu 1 (1.5 điểm) — Đọc nhanh bản đồ Smith Chart ($Z_0 = 50\ \Omega$)
Hãy xác định tọa độ $(\Gamma,\ z)$, trở kháng thực $Z$ ($\Omega$) và ý nghĩa vật lý ngắn gọn của **4 điểm** sau trên đồ thị Smith Chart:
1. Tâm bản đồ.
2. Mép trái ngoài cùng trên đường xích đạo.
3. Mép phải ngoài cùng trên đường xích đạo.
4. Điểm $z = 1 + j1$: hãy tính cụ thể giá trị $Z$ ($\Omega$), hệ số phản xạ phức $\Gamma$, độ lớn $|\Gamma|$, và $|S_{11}|$ (dB).

---

### Câu 2 (2.0 điểm) — Bài thi "La bàn 4 hướng" *(Hay rớt nhất phỏng vấn RF Viettel!)*
Xuất phát từ một tải có trở kháng $Z_L = 50 + j50\ \Omega$ (tương ứng $z_L = 1 + j1$ trên đồ thị Smith trở kháng $Z_0 = 50\ \Omega$):
- **(a) [0.6đ]** Nếu mắc thêm một **tụ điện nối tiếp** vào tải, điểm biểu diễn trên đồ thị Smith trở kháng sẽ di chuyển theo họ vòng tròn nào (màu đỏ $r$ hay màu xanh $g$), theo chiều nào (lên/xuống, thuận hay ngược chiều kim đồng hồ)? Giải thích ngắn gọn vì sao.
- **(b) [0.6đ]** Nếu mắc thêm một **tụ điện song song** xuống đất (GND), điểm biểu diễn trên đồ thị Smith trở kháng ($Z$-Chart) sẽ di chuyển theo họ vòng tròn nào, theo chiều nào (lên/xuống, thuận hay ngược chiều kim đồng hồ)? Giải thích ngắn gọn dựa trên dẫn nạp $y = 1/z$.
- **(c) [0.8đ]** Nếu không lắp $L, C$ mà nối thêm một đoạn cáp đồng trục $Z_0 = 50\ \Omega$ dài đúng **$l = \lambda_g/4$** về phía nguồn, hỏi điểm biểu diễn xoay bao nhiêu độ theo chiều nào trên Smith Chart, và **trở kháng mới $Z_{\text{in}}$** tại đầu vào cáp bằng bao nhiêu $\Omega$? (Tính chính xác bằng công thức $Z_{\text{in}} = Z_0^2 / Z_L$.)

---

### Câu 3 (2.5 điểm) — Thiết kế mạng phối hợp chữ L (2 linh kiện $L, C$)
Một anten đơn cực có trở kháng vào $Z_A = 25 + j0\ \Omega$ tại tần số làm việc **$f = 2.4\text{ GHz}$**, cần phối hợp trở kháng hoàn hảo vào đường truyền **$Z_0 = 50\ \Omega$** theo dạng **mạng chữ L thông thấp (Low-pass)**.
- **(a) [0.6đ]** Vẽ sơ đồ nguyên lý 2 linh kiện nối giữa nguồn $50\ \Omega$ và anten $25\ \Omega$. Chỉ rõ linh kiện nào mắc **nối tiếp** ở phía nào, linh kiện nào mắc **song song** ở phía nào, và giải thích **tại sao** phải bố trí như vậy.
- **(b) [1.2đ]** Tính đầy đủ: hệ số phẩm chất $Q$, điện kháng nối tiếp $X_s$ ($\Omega$), dung nạp song song $B_p$ (mS) (hoặc điện kháng song song $X_p$), và tính ra chính xác giá trị **$L$ (nH)** và **$C$ (pF)**.
- **(c) [0.7đ]** Kiểm chứng ngược lại bằng cách tính trực tiếp trở kháng vào $Z_{\text{in}}$ của mạch phối hợp vừa thiết kế tại $f = 2.4\text{ GHz}$ để chứng minh mạch đạt đúng $50 + j0\ \Omega$.

---

### Câu 4 (2.0 điểm) — Thiết kế biến áp phần tư bước sóng ($\lambda_g/4$)
Một anten mạch in Patch có trở kháng cạnh mép thuần trở là **$R_{\text{in}} = 200\ \Omega$** tại tần số **$f_0 = 5.8\text{ GHz}$**, cần nối vào đường cấp nguồn microstrip **$Z_0 = 50\ \Omega$** trên đế điện môi có hằng số điện môi hiệu dụng **$\varepsilon_{reff} = 3.0$**.
- **(a) [0.6đ]** Tính trở kháng đặc tính $Z_q$ ($\Omega$) của đoạn đường truyền biến áp $\lambda_g/4$.
- **(b) [0.8đ]** Tính bước sóng trong chân không $\lambda_0$ (mm), bước sóng dẫn sóng $\lambda_g$ (mm), và chiều dài vật lý đoạn biến áp $l = \lambda_g/4$ (mm).
- **(c) [0.6đ]** Nêu **1 nhược điểm lớn nhất** về mặt băng thông của biến áp $\lambda_g/4$ đơn tầng, và đề xuất giải pháp kỹ thuật nếu bài toán thực tế yêu cầu băng thông rộng hơn.

---

### Câu 5 (2.0 điểm) — Câu hỏi tư duy phỏng vấn Kỹ sư RF Viettel
- **(a) [1.0đ]** Tại sao trên gần như **MỌI bo mạch PCB RF công nghiệp** (Wi-Fi, BLE, 5G, IoT), kỹ sư luôn chừa sẵn **3 pad 0402 tạo thành mạng chữ $\Pi$** ngay sát chân anten dù kết quả mô phỏng HFSS ban đầu đã đạt $|S_{11}| = -20\text{ dB}$? Nêu rõ ít nhất 3 nguyên nhân thực tế ngoài đời và các cấu hình linh hoạt mà footprint chữ $\Pi$ này mang lại khi đo tune trên máy VNA.
- **(b) [1.0đ]** Ở cấu hình bù 1 linh kiện nối tiếp tại Bài 01, với anten $Z_A = 45 + j25\ \Omega$, chỉ cần mắc 1 tụ nối tiếp là đã đạt phản xạ rất tốt. Tuy nhiên, với một anten khác có $Z_A = 15 + j25\ \Omega$, **dù chọn tụ điện hay cuộn cảm nối tiếp giá trị nào đi nữa cũng KHÔNG BAO GIỜ đạt được $|S_{11}| \le -10\text{ dB}$**. Hãy chứng minh điều này bằng **lập luận hình học trên vòng tròn $r$ của Smith Chart** VÀ **tính giá trị $|\Gamma|_{\min}$ (cùng $|S_{11}|$ tốt nhất có thể tính theo dB)**.

---
**Chúc bạn làm bài tốt!**
