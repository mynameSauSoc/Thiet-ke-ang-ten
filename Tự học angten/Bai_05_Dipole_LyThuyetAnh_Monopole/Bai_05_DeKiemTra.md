# ĐỀ KIỂM TRA BÀI 05: ANTEN DIPOLE, LÝ THUYẾT ẢNH (PEC/PMC) & MONOPOLE

> **Thời gian gợi ý:** 45 phút  
> **Thang điểm:** 10.0 điểm  
> **Quy định:** Tự tư duy và trình bày đầy đủ từng bước tính toán (ghi rõ công thức, bước đổi đơn vị và đơn vị kết quả cuối cùng). Lấy tốc độ ánh sáng trong chân không $c = 3 \times 10^8\ \text{m/s}$.  
> *(Đề kiểm tra KHÔNG kèm đáp án hay gợi ý giải.)*

---

### Câu 1 (1.5 điểm) — Tư duy hình ảnh về phân bố dòng sóng đứng trên Dipole
**(a)** Bằng hình dung trực quan về **phân bố dòng điện sóng đứng** dọc theo thân dây anten, hãy giải thích tại sao anten Dipole chiều dài $L = 1.5\lambda$ lại có đồ thị bức xạ bị **chẽ ra nhiều búp sóng** (so với búp sóng tròn đẹp của Dipole $L = \lambda/2$)?  
**(b)** Tại sao anten Dipole toàn bước sóng ($L = \lambda$) lại cực kỳ khó cấp nguồn ở **chính giữa** sợi dây?

---

### Câu 2 (2.0 điểm) — Anten Dipole ngắn & Bài toán hiệu suất
Một anten Dipole ngắn hình trụ dài **$L = 3\text{ cm}$** làm bằng dây đồng có phân bố dòng **tam giác**, hoạt động ở tần số **$f = 500\text{ MHz}$**. Biết điện trở tổn hao dây dẫn là **$R_L = 1.5\ \Omega$**.  
**(a)** Tính bước sóng $\lambda$ và kiểm tra tỉ số $L/\lambda$ có thỏa mãn điều kiện dipole nhỏ ($L < \lambda/10$) hay không?  
**(b)** Tính điện trở bức xạ $R_{rad}$ ($\Omega$) và hiệu suất bức xạ $e_{cd}$ (%) của anten.  
**(c)** Nếu cắt ngắn sợi dây đi một nửa còn **$L' = 1.5\text{ cm}$** (vẫn giữ nguyên tần số $f = 500\text{ MHz}$, giả sử điện trở tổn hao giảm 2 lần còn $R_L' = 0.75\ \Omega$), thì điện trở bức xạ $R_{rad}'$ giảm đi mấy lần so với ban đầu và hiệu suất bức xạ mới $e_{cd}'$ tụt còn bao nhiêu %?

---

### Câu 3 (2.5 điểm) — Thiết kế & Đánh giá phối hợp trở kháng Monopole $\lambda/4$
Một anten **Monopole $\lambda/4$** lý tưởng dựng vuông góc trên một mặt phẳng đất kim loại vô hạn (PEC), hoạt động ở tần số **$f = 900\text{ MHz}$**.  
**(a)** Tính chiều dài dây lý thuyết ($L = \lambda/4$) và chiều dài cộng hưởng thực tế (rút ngắn khoảng 5%, tức $L_{\text{res}} = 0.2375\lambda$) ra đơn vị **cm**.  
**(b)** Cho biết với Dipole nửa bước sóng lý tưởng: $Z_{in,\text{dipole}}(\lambda/2) = 73 + j42.5\ \Omega$ và $D_{0,\text{dipole}} = 1.643$. Hãy tính:
- Trở kháng vào $Z_{in,\text{mono}}$ ($\Omega$) của Monopole $\lambda/4$;
- Hệ số phản xạ $|\Gamma|$ và tham số $S_{11}$ (dB) khi nối thẳng Monopole $\lambda/4$ này vào cáp đồng trục chuẩn $Z_0 = 50\ \Omega$;
- Độ định hướng $D_{0,\text{mono}}$ (tính theo cả **lần** và **dBi**).  
**(c)** Khi rút ngắn nhẹ dây anten về cộng hưởng thuần trở ($Z_{in,\text{mono}} \approx 36.5 + j0\ \Omega$), hãy tính lại $S_{11}$ (dB) khi ghép vào cáp $50\ \Omega$ và giải thích tại sao Monopole $\lambda/4$ đạt chuẩn $S_{11} \le -10\text{ dB}$ ngay mà không cần mạch phối hợp trở kháng phức tạp!

---

### Câu 4 (2.0 điểm) — Lý thuyết Ảnh PEC & Chiều cao lắp đặt Dipole ngang
Một kỹ sư đặt một anten Dipole nằm **ngang (song song)** phía trên một tấm tôn kim loại phẳng lớn (coi là mặt phẳng dẫn điện hoàn hảo PEC) ở tần số **$f = 2.4\text{ GHz}$**.  
**(a)** Dùng Lý thuyết Ảnh, hãy giải thích điều gì xảy ra với sóng bức xạ nếu kỹ sư dán sát anten cách mặt tôn chỉ **$h = 2\text{ mm}$**?  
**(b)** Để sóng bức xạ bắn thẳng vuông góc lên trên ($\theta = 0^\circ$) đạt cường độ mạnh nhất, kỹ sư cần đặt anten ở chiều cao tối ưu $h_{\text{opt}}$ bằng bao nhiêu **mm**? Hãy chứng minh bằng **tổng độ lệch pha** (gồm pha do phản xạ ảnh và pha do quãng đường đi-về $2h$).  
**(c)** Nếu kỹ sư nâng anten lên độ cao **$h = 125\text{ mm}$** ($h = \lambda$), hãy dựa vào biểu thức hệ số dãy $\sin(kh\cos\theta)$ cho biết tại hướng thẳng đứng ($\theta = 0^\circ$) cường độ sóng bằng bao nhiêu và ở nửa không gian phía trên xuất hiện mấy búp sóng chính ở mỗi bên?

---

### Câu 5 (2.0 điểm) — Câu hỏi phỏng vấn kỹ sư RF/Anten Viettel (mức lương 20 triệu)
Trong thực tế triển khai sản phẩm, khi gắn anten Monopole $\lambda/4$ lên một **bo mạch PCB nhỏ** (mặt mass GND hữu hạn, không phải vô hạn như lý thuyết) hoặc lên vỏ **UAV**:  
**(a)** Đồ thị bức xạ và hướng bức xạ cực đại của anten sẽ bị biến đổi như thế nào so với trường hợp mặt phẳng đất vô hạn?  
**(b)** Tại sao anten **Dipole** bắt buộc phải có bộ **Balun** khi nối với cáp đồng trục $50\ \Omega$, còn anten **Monopole** gắn trực tiếp trên mặt đất kim loại lại không bắt buộc phải có Balun?

---
*Chúc bạn hoàn thành bài kiểm tra thật tốt! Sau khi làm xong, hãy nộp bài cho Giáo sư chấm điểm.*
