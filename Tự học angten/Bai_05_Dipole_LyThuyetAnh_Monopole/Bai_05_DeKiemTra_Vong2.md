# ĐỀ KIỂM TRA BÀI 05 (VÒNG 2): NÂNG TẦM THỰC CHIẾN LAB VNA, GIẢI GÓC BÚP, AMC & FOLDED DIPOLE

> **Thời gian gợi ý:** 40 phút  
> **Thang điểm:** 10.0 điểm  
> **Quy định:** Tự tư duy và trình bày rõ ràng từng bước biến đổi, công thức, đổi đơn vị và làm tròn theo đúng yêu cầu. Lấy tốc độ ánh sáng trong chân không $c = 3 \times 10^8\ \text{m/s}$.  
> *(Đề kiểm tra KHÔNG kèm đáp án hay gợi ý giải.)*

---

### Câu 1 (2.5 điểm) — Giải chính xác góc búp & góc mù cho Dipole NGANG trên PEC
Một anten Dipole nằm **ngang (song song)** đặt ở độ cao **$h = 0.75\lambda$** phía trên mặt phẳng kim loại PEC phẳng vô hạn. Xét riêng hệ số ảnh $|AF(\theta)| = |2\sin(kh\cos\theta)|$ trong nửa không gian phía trên **$0^\circ \le \theta \le 90^\circ$** (với góc $\theta$ đo từ phương thẳng đứng $+z$).  
**(a)** Tại hướng thẳng đứng ($\theta = 0^\circ$), hãy tính giá trị $|AF(0^\circ)|$ và cho biết đó là hướng cực đại hay hướng mù (NULL)?  
**(b)** Hãy giải phương trình lượng giác để tìm **tất cả các góc cực đại $\theta_{\max}$** và **tất cả các góc mù (NULL) $\theta_{\text{null}}$** trong khoảng $0^\circ \le \theta \le 90^\circ$ (làm tròn đến **1 chữ số thập phân** theo đơn vị độ).

---

### Câu 2 (2.5 điểm) — Giải chính xác góc búp & góc mù cho Dipole ĐỨNG trên PEC
Bây giờ kỹ sư xoay anten Dipole sang phương **thẳng đứng (vuông góc mặt PEC)** và đặt tâm anten ở độ cao **$h = 0.5\lambda$** phía trên mặt phẳng kim loại PEC phẳng vô hạn. Xét riêng hệ số ảnh $|AF_{\text{đứng}}(\theta)| = |2\cos(kh\cos\theta)|$ *(chưa nhân với yếu tố phần tử $\sin\theta$ của Dipole)*.  
**(a)** Tính giá trị $|AF_{\text{đứng}}|$ tại phương ngang ($\theta = 90^\circ$) và tại phương thẳng đứng ($\theta = 0^\circ$).  
**(b)** Giải phương trình lượng giác để tìm góc **NULL** của riêng hệ số ảnh trong khoảng **$0^\circ < \theta < 90^\circ$** (tính chính xác theo độ).

---

### Câu 3 (2.5 điểm) — Bẫy thực chiến Lab VNA & Anten Dipole gập (Folded Dipole)
**(a)** Một sinh viên gắn anten Monopole $\lambda/4$ hoạt động ở **$f = 2.4\text{ GHz}$** lên một bo mạch PCB siêu nhỏ kích thước **$20 \times 15\ \text{mm}$**, rồi cắm trực tiếp cáp đồng trục máy VNA vào đo. Khi đo thì phát hiện cứ **đưa tay chạm vào sợi cáp đo là đường $S_{11}$ nhảy loạn xạ**! Hãy giải thích hiện tượng vật lý đang xảy ra và nêu **2 biện pháp phần cứng cụ thể tại phòng Lab** để đo đúng đặc tính thật của anten.  
**(b)** Sử dụng định luật công suất bức xạ $P_{rad} = \frac{1}{2} I^2 R_{rad}$, hãy giải thích rõ ràng tại sao **Dipole gập (Folded Dipole)** lại có trở kháng vào lớn gấp **4 lần** Dipole thường ($\sim 300\ \Omega$ so với $\sim 73\ \Omega$).

---

### Câu 4 (2.5 điểm) — Câu hỏi phỏng vấn kỹ sư RF/Anten Viettel (mức lương 20 triệu)
Sếp giao cho bạn thiết kế một anten **Dipole nằm ngang** hoạt động ở tần số **$f = 5\text{ GHz}$**, gắn trực tiếp phía trên vỏ kim loại của máy bay UAV, với yêu cầu bắt buộc **tổng độ dày không vượt quá $5\ \text{mm}$**.  
**(a)** Tính độ cao tối ưu chuẩn $h = \lambda/4$ (ra đơn vị **mm**) nếu dùng trực tiếp vỏ kim loại PEC làm mặt phẳng phản xạ. Phương án này có đạt yêu cầu độ dày $\le 5\ \text{mm}$ hay không?  
**(b)** Hãy đề xuất công nghệ bề mặt phản xạ nhân tạo (**AMC / EBG**) để giải quyết bài toán siêu mỏng $\le 5\ \text{mm}$ này, và giải thích rõ **nguyên lý pha phản xạ ảnh của AMC khác với mặt kim loại PEC ở điểm nào**?

---
*Chúc bạn đạt điểm tuyệt đối **10.0 / 10.0** trong Vòng 2!*
