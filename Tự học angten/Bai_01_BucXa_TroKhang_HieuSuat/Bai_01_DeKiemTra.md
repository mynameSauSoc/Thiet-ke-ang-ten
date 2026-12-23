# 📝 ĐỀ KIỂM TRA BÀI 01: CƠ CHẾ BỨC XẠ, TRỞ KHÁNG VÀO, PHỐI HỢP TRỞ KHÁNG & HIỆU SUẤT

> **Thời gian gợi ý:** 45–60 phút  
> **Thang điểm:** 10.0 điểm (yêu cầu đạt **10/10** để mở khóa Bài 02)  
> **Quy định:** Tự làm hoàn toàn bằng tư duy và giấy nháp/máy tính cầm tay. Đề này **không kèm đáp án**. Trình bày rõ từng bước, đơn vị và giải thích ngắn gọn bản chất vật lý cho từng kết quả.

---

### Câu 1 (1.5 điểm — Dễ | Tư duy hình ảnh)
1. Hãy giải thích **bằng hình ảnh đời thường** (như đang giảng cho một người chưa từng học điện):
   - Tại sao dòng điện một chiều (DC) chạy thẳng đều trên dây không bức xạ sóng?
   - Tại sao hai dây dẫn song hành khít nhau mang dòng xoay chiều RF ngược chiều không bức xạ sóng?
   - Tại sao khi mở loe hai nhánh dây ra $180^\circ$ thành anten Dipole thì sóng lại tách ra bay đi xa được?
2. Trong mô hình trở kháng vào $Z_A = R_{rad} + R_L + jX_A$, hãy phân biệt ngắn gọn vai trò vật lý và mục tiêu thiết kế của 3 thành phần **$R_{rad}$**, **$R_L$** và **$X_A$**.

---

### Câu 2 (2.0 điểm — Cơ bản | Đổi nhanh & Trực giác Skin Depth)
1. Một anten có $|S_{11}| = -10\text{ dB}$ trên máy đo VNA:
   - Tổn hao ngược (Return Loss $RL$) bằng bao nhiêu dB?
   - Có bao nhiêu % công suất sóng tới bị phản xạ ngược về nguồn? Bao nhiêu % công suất đi vào được bên trong anten?
   - Giá trị $VSWR$ tương ứng xấp xỉ bao nhiêu?
2. Xét cùng một thanh dây dẫn bằng đồng (chiều dài $L$ và bán kính $b$ giữ nguyên). Nếu tăng tần số hoạt động từ **$100\text{ MHz}$** lên **$10\text{ GHz}$** (tăng 100 lần):
   - Điện trở tổn hao cao tần $R_{RF}$ của thanh dây tăng lên mấy lần?
   - Giải thích nguyên nhân vật lý dựa vào hình ảnh mặt cắt dây đồng và **hiệu ứng bề mặt (Skin Depth)**.

---

### Câu 3 (3.0 điểm — Trung bình / Khá | Tính toán tổng hợp & Bảo toàn công suất)
Một anten hoạt động tại tần số **$f = 2.4\text{ GHz}$** có trở kháng vào đo được là:
$$Z_A = 45 + j25\ \Omega$$
Anten được nối với đường truyền chuẩn **$Z_0 = 50\ \Omega$**, biết điện trở tổn hao của anten là **$R_L = 5\ \Omega$** và công suất sóng tới từ máy phát là **$P_0 = 1\text{ W}$**.

Hãy tính chi tiết từng bước:
- **(a)** Điện trở bức xạ $R_{rad}$ ($\Omega$).
- **(b)** Độ lớn hệ số phản xạ $|\Gamma|$, hệ số $S_{11}$ (dB), Return Loss $RL$ (dB), và tỷ số sóng dừng $VSWR$.
- **(c)** Hiệu suất phối hợp $e_r$, hiệu suất bức xạ $e_{cd}$, và hiệu suất tổng $e_0$ (trình bày cả dạng thập phân và %).
- **(d)** Tách chính xác 3 thành phần công suất: công suất phản xạ $P_{ref}$, công suất tỏa nhiệt $P_L$, và công suất thực sự bức xạ ra không gian $P_{rad}$ (đơn vị W). Viết phép kiểm tra tổng $P_{ref} + P_L + P_{rad} = 1\text{ W}$.
- **(e)** Nếu muốn mắc **1 linh kiện nối tiếp** ngay đầu vào anten để triệt tiêu hoàn toàn phần ảo $+j25\ \Omega$ tại $2.4\text{ GHz}$, bạn chọn **tụ điện** hay **cuộn cảm**? Tính giá trị linh kiện (ghi rõ đơn vị **pF** hoặc **nH**).

---

### Câu 4 (1.5 điểm — Thực chiến | Đọc kết quả mô phỏng thật Liang 2015)
Tại tần số **$f = 2.41\text{ GHz}$**, kết quả mô phỏng 3D HFSS của một anten phân cực tròn băng kép (bài Liang 2015) cho trở kháng vào là:
$$Z_{in} = 54.9 - j38.8\ \Omega \qquad (\text{hệ } Z_0 = 50\ \Omega)$$

Không cần bấm máy tính phức tạp:
1. Nhìn trực tiếp vào hai con số $54.9$ và $-j38.8$, **thủ phạm chính** làm $S_{11}$ xấu (chưa sâu) là phần thực hay phần ảo? Giải thích lý do.
2. Tại $2.41\text{ GHz}$, anten đang mang **tính cảm** hay **tính dung**?
3. Nếu muốn triệt tiêu phần ảo ngay tại cổng vào bằng **1 linh kiện mắc nối tiếp**, bạn phải chọn **tụ điện** hay **cuộn cảm**?

---

### Câu 5 (2.0 điểm — Phỏng vấn Kỹ sư RF/Anten Tập đoàn Viettel mức lương 20 triệu)
- **(a)** Trong hệ thống thẻ RFID dùng **phối hợp liên hợp** ($Z_A = Z_g^*$), giả sử ta phối hợp hoàn hảo tuyệt đối và anten lý tưởng không hề có tổn hao ($R_L = 0$). Tại sao nguồn phát vẫn **chỉ truyền được tối đa 50%** công suất ra anten? Nửa công suất còn lại đã đi đâu?
- **(b)** Một ứng viên đến phỏng vấn tự hào khoe chiếc anten mini kích thước **$10 \times 10\text{ mm}$** hoạt động ở băng **$2.4\text{ GHz}$**, đo trên máy VNA cho $|S_{11}| = -22\text{ dB}$, băng thông $-10\text{ dB}$ rộng tới **$400\text{ MHz}$**, rồi khẳng định: *"Anten của em cực tốt!"*.  
  Đóng vai Trưởng nhóm RF Viettel, bạn **phản biện lại ứng viên thế nào** (chỉ rõ nghi vấn vật lý và hiện tượng tương tự cần liên hệ)? Bạn yêu cầu đo hoặc kiểm tra thêm **những thông số cụ thể nào** để xác minh sự thật?

---

> **Tổng điểm: 1.5 + 2.0 + 3.0 + 1.5 + 2.0 = 10.0 điểm.**  
> *Ghi chú tự kiểm tra:* Khi nộp bài, hãy tự rà lại toàn bộ đơn vị ($\Omega$, dB, W, Hz, pF/nH, %) và dấu âm/dương của $S_{11}$, $RL$, $X_A$!
