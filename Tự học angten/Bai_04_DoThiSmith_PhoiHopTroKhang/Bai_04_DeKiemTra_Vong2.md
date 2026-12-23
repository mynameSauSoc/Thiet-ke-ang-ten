# BÀI KIỂM TRA VÒNG 2 — BÀI 04: NÂNG TẦM THỰC CHIẾN PHỐI HỢP TRỞ KHÁNG RF
*(Thang điểm: **10.0 điểm** | Thời gian khuyến nghị: **45 phút** | Hình thức: Tự luận & tính toán kỹ sư)*

> **Hướng dẫn làm bài:**
> - Làm độc lập, **không tra giáo trình** khi kiểm tra.
> - Trình bày đầy đủ các bước biến đổi, công thức, và **ghi rõ đơn vị** ($\Omega$, nH, pF, mS, mm, rad) ở từng dòng.
> - Cho hằng số tốc độ ánh sáng $c = 3 \times 10^8\text{ m/s}$, trở kháng chuẩn hệ thống $Z_0 = 50\ \Omega$.

---

### Câu 1 (3.0 điểm) — Tải phức thực chiến & Kỹ thuật Hấp thụ (Absorption)
Một anten PCB đo trên máy VNA tại tần số **$f = 2.45\text{ GHz}$** cho trở kháng phức **$Z_A = 20 + j10\ \Omega$** (hệ chuẩn $Z_0 = 50\ \Omega$). Hãy thiết kế **mạng chữ L chỉ dùng ĐÚNG 2 linh kiện** (dạng Thông thấp — Low-pass: **$L$ nối tiếp phía anten**, **$C$ song song phía nguồn $50\ \Omega$**) bằng kỹ thuật **Hấp thụ (Absorption)** phần cảm kháng $+j10\ \Omega$ có sẵn của anten:
- **(a) [0.7đ]** Tính hệ số phẩm chất $Q$ và tổng cảm kháng nối tiếp yêu cầu $X_{s,\text{tổng}}$ ($\Omega$).
- **(b) [0.8đ]** Tính phần cảm kháng cần mắc thêm $X_{L,\text{thêm}} = X_{s,\text{tổng}} - 10\ \Omega$, từ đó tính ra chính xác giá trị cuộn cảm **$L$ (nH)**.
- **(c) [0.7đ]** Tính dung nạp song song $B_p$ (mS) phía nguồn $50\ \Omega$, từ đó tính ra chính xác giá trị tụ điện **$C$ (pF)**.
- **(d) [0.8đ]** **Kiểm chứng ngược lại** bằng đại số phức: tính lần lượt $Z_{\text{mid}}$, $Y_{\text{mid}}$, $Y_{\text{in}}$, và $Z_{\text{in}}$ tại $f = 2.45\text{ GHz}$ để chứng minh mạch đạt đúng $50 + j0\ \Omega$.

---

### Câu 2 (2.5 điểm) — Đảo cực bài toán $R_A > 50\ \Omega$ (Mạng Thông cao High-Pass)
Một anten có trở kháng thuần trở **$Z_A = 100 + j0\ \Omega$** cần phối hợp về hệ thống $Z_0 = 50\ \Omega$ tại tần số **$f = 1.0\text{ GHz}$** bằng mạng chữ L **Thông cao (High-pass: $L$ song song phía anten + $C$ nối tiếp phía nguồn)** nhằm đồng thời **chặn dòng DC và xả tĩnh điện ESD xuống GND**.
- **(a) [0.7đ]** Giải thích rõ tại sao nhánh **song song** phải đặt ở phía **anten ($100\ \Omega$)** chứ không được đặt ở phía nguồn ($50\ \Omega$).
- **(b) [1.2đ]** Tính hệ số $Q$, điện kháng song song $X_p$ ($\Omega$), điện kháng nối tiếp $X_s$ ($\Omega$), từ đó tính ra chính xác giá trị **$L$ (nH)** và **$C$ (pF)**.
- **(c) [0.6đ]** Kiểm chứng ngược lại bằng đại số phức để chứng minh $Z_{\text{in}} = 50 + j0\ \Omega$.

---

### Câu 3 (2.5 điểm) — Phối hợp Dây chêm mạch in (Single Shunt Open-Stub) băng X
Một anten radar băng X làm việc ở **$f = 10\text{ GHz}$** có trở kháng tải sau khi đi qua đoạn đường truyền microstrip dài $d$ vừa chạm đúng vòng dẫn nạp $g = 1$ trên đồ thị Smith với giá trị chuẩn hóa **$y_1 = 1 + j1.0$** ($Z_0 = 50\ \Omega \implies Y_0 = 0.02\text{ S}$). Để kéo về đúng tâm $50\ \Omega$ ($y = 1 + j0$) mà **không dùng linh kiện dán SMD**, ta nối song song một **dây chêm hở mạch (Open-circuited Shunt Stub)** có trở kháng đặc tính $Z_0 = 50\ \Omega$ trên đế điện môi có **$\varepsilon_{reff} = 2.25$**.
- **(a) [0.7đ]** Dây chêm hở mạch cần tạo ra dẫn nạp chuẩn hóa **$jb_{\text{stub}}$** bằng bao nhiêu? (Ghi rõ dấu $+$ hay $-$ và giải thích ngắn gọn.)
- **(b) [1.8đ]** Cho công thức dẫn nạp đầu vào chuẩn hóa của dây chêm hở mạch không tổn hao là $y_{\text{open}} = j\tan(\beta l_s)$ với $\beta = \dfrac{2\pi}{\lambda_g}$. Hãy tính bước sóng chân không $\lambda_0$ (mm), bước sóng dẫn sóng $\lambda_g$ (mm), và **chiều dài vật lý dương nhỏ nhất $l_s$ (mm)** của dây chêm đó. *(Lưu ý lượng giác: chiều dài $l_s$ luôn phải dương; hàm $\tan(\theta)$ tuần hoàn với chu kỳ $\pi$ rad.)*

---

### Câu 4 (2.0 điểm) — Câu hỏi tư duy phỏng vấn Kỹ sư RF Viettel
- **(a) [1.0đ]** Tại sao ở tần số cao (ví dụ $10\text{ GHz}$), kỹ sư RF phải tránh dùng tụ điện và cuộn cảm dán 0402 thông thường để phối hợp trở kháng? Hãy giải thích rõ khái niệm **SRF (Self-Resonant Frequency)** của tụ điện thực và sự suy giảm **hệ số phẩm chất $Q$** của cuộn cảm thực.
- **(b) [1.0đ]** Anten A có trở kháng $R_A = 25\ \Omega$ ($Q = 1.0$) và Anten B có trở kháng $R_A = 5\ \Omega$ ($Q = 3.0$) đều được phối hợp hoàn hảo về $50\ \Omega$ tại $2.4\text{ GHz}$ bằng mạng chữ L. Hỏi anten nào sẽ có **băng thông phối hợp trở kháng rộng hơn**, và tại sao? *(Kèm giải thích ảnh hưởng thực tế khi lắp anten vào vỏ nhựa/cầm tay.)*

---
**Chúc bạn bứt phá đạt 10/10 ở Vòng 2!**
