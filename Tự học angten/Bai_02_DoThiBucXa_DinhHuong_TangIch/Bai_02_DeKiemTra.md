# 📝 ĐỀ KIỂM TRA BÀI 02: ĐỒ THỊ BỨC XẠ, 3 VÙNG TRƯỜNG, ĐỊNH HƯỚNG, TĂNG ÍCH & NGUYÊN LÝ NGHỊCH ĐẢO

> **Thời gian gợi ý:** 50–65 phút  
> **Thang điểm:** 10.0 điểm  
> **Quy định:** Tự làm hoàn toàn bằng tư duy, giấy nháp và máy tính cầm tay. Đề này **KHÔNG kèm đáp án**. Trình bày rõ từng bước tính, đơn vị chuẩn (m, cm, km, GHz, sr, W/m², W/sr, lần, dB, dBi) và giải thích ngắn gọn bản chất vật lý cho từng kết luận.

---

### Câu 1 (1.5 điểm — Dễ | Tư duy hình ảnh & Bản chất)
1. Hãy giải thích **bằng hình ảnh đời thường** (như đang giảng cho một người mới bắt đầu chưa học vật lý điện từ):
   - Sự khác nhau giữa **mật độ công suất bức xạ** $W_{rad}$ ($\text{W/m}^2$) và **cường độ bức xạ** $U(\theta,\varphi)$ ($\text{W/sr}$).
   - Tại sao khi đi ra càng xa anten (tăng khoảng cách $r$), $W_{rad}$ giảm rất nhanh còn $U(\theta,\varphi)$ lại **không đổi**?
2. Chứng minh ngắn gọn **tại sao khi vẽ đồ thị bức xạ trên thang dB**, đường cong biên độ điện trường chuẩn hóa và đường cong công suất chuẩn hóa lại **trùng khít hoàn toàn** lên nhau?

---

### Câu 2 (2.0 điểm — Cơ bản | Vùng trường xa Fraunhofer & Phòng đo câm)
Một phòng đo câm (Anechoic chamber) có chiều dài hiệu dụng giữa anten phát và anten đo là **$L = 6\text{ m}$**. Phòng đo được dùng để kiểm tra một anten chảo parabol có đường kính lớn nhất **$D = 0.8\text{ m}$** hoạt động tại tần số **$f = 10\text{ GHz}$** (giả sử tốc độ ánh sáng $c = 3 \times 10^8\text{ m/s}$).

- **(a)** Tính bước sóng $\lambda$ (ghi cả đơn vị m và cm) và khoảng cách bắt đầu vùng trường xa Fraunhofer $R_{far} = \dfrac{2D^2}{\lambda}$. *(Có thể kiểm tra thêm ranh giới $R_1 = 0.62\sqrt{D^3/\lambda}$ để biết đầu thu ở $6\text{ m}$ đang nằm trong vùng nào!)*
- **(b)** Phòng đo dài $6\text{ m}$ có đủ để đo đồ thị bức xạ trường xa cho chiếc anten parabol này ở $10\text{ GHz}$ không? Nếu **không đủ**, nêu 2 phương án kỹ thuật:
  1. Giữ nguyên $f = 10\text{ GHz}$ và $D = 0.8\text{ m}$ thì phòng đo phải dài tối thiểu bao nhiêu mét?
  2. Giữ nguyên chiều dài phòng $L = 6\text{ m}$ và $D = 0.8\text{ m}$ thì phải giảm tần số xuống dưới bao nhiêu GHz?

---

### Câu 3 (2.5 điểm — Trung bình / Khá | Tích phân chuẩn xác Dipol điện)
Một anten Dipol điện nguyên tố đặt dọc trục $z$ có hàm cường độ bức xạ (ở vùng trường xa):
$$U(\theta, \varphi) = B_0 \sin^2\theta \qquad (0 \le \theta \le \pi,\ \ 0 \le \varphi \le 2\pi)$$
trong đó $B_0 > 0$ là một hằng số ($\text{W/sr}$).

- **(a)** Xác định góc $(\theta, \varphi)$ nơi bức xạ đạt cực đại và giá trị $U_{max}$. Nêu các hướng anten hoàn toàn không bức xạ (null).
- **(b)** Dùng tích phân mặt cầu để tính chính xác tổng công suất bức xạ $P_{rad}$ (theo $B_0$), góc búp sóng đặc $\Omega_A$ (đơn vị **sr**), và hệ số định hướng cực đại $D_0$ (trình bày cả **số lần** và **dBi**).  
  *(Gợi ý toán học: $\displaystyle\int_0^\pi \sin^3\theta\,d\theta = \dfrac{4}{3}$.)*
- **(c)** Xác định độ rộng búp sóng nửa công suất HPBW ($\theta_{1d}, \theta_{2d}$ theo độ) trong mặt phẳng chứa trục $z$ và mặt phẳng xích đạo $xy$ (với hướng nào bức xạ đều $360^\circ$ thì có thể xem $\theta_{2d} = 360^\circ$), hoặc thử thay vào công thức gần đúng $D_0 \approx \dfrac{41253}{\theta_{1d} \cdot \theta_{2d}}$. So sánh kết quả xấp xỉ với kết quả tích phân chính xác ở câu (b) và giải thích **tại sao** công thức $41253/(\theta_{1d}\theta_{2d})$ chỉ đáng tin cậy với **búp sóng hẹp**!

---

### Câu 4 (2.0 điểm — Thực chiến | Bài tập BTVN Slide ET3280 Ch.2 tr.36: Vệ tinh VinaSat-2)
Vệ tinh địa tĩnh **VinaSat-2** bay ở độ cao **$H = 35{,}800\text{ km}$** so với mặt đất. Anten phát trên vệ tinh tạo ra một vùng phủ sóng có dạng **hình elip** trên mặt đất phẳng với:
- Trục lớn: **$2a = 2{,}500\text{ km}$**
- Trục nhỏ: **$2b = 1{,}500\text{ km}$**

Giả sử năng lượng bức xạ của anten tập trung hoàn toàn và phân bố **đều** bên trong hình elip vùng phủ này (bên ngoài bằng $0$), và mặt đất trong vùng phủ đủ nhỏ so với khoảng cách $H$ để coi gần đúng là phẳng (cũng như bỏ qua độ nghiêng xiên).

- **(a)** Tính diện tích vùng phủ $A$ ($\text{km}^2$), góc búp sóng đặc $\Omega_A$ ($\text{sr}$), và hệ số định hướng $D_0$ (cả **số lần** và **dBi**) của anten trên VinaSat-2.
- **(b)** Kiểm chéo bằng cách tính hai góc nhìn nón $\theta_1, \theta_2$ (theo **độ**) tương ứng với trục lớn và trục nhỏ của elip, rồi áp dụng công thức $D_{0,\text{ước lượng}} = \dfrac{41253}{\theta_1 \cdot \theta_2}$. So sánh hai giá trị $D_0$ thu được (lấy tỷ số giữa hai cách tính) và giải thích nguyên nhân hình học tạo ra hệ số sai lệch đó!

---

### Câu 5 (2.0 điểm — Phỏng vấn Kỹ sư RF/Anten Tập đoàn Viettel mức lương 20 triệu)
Một anten mảng phục vụ trạm phát sóng có các thông số kỹ thuật sau tại tần số làm việc:
- Hệ số định hướng cực đại: **$D_0 = 15\text{ dBi}$**
- Hiệu suất bức xạ (do dẫn điện & điện môi): **$e_{cd} = 75\%$**
- Hệ số phản xạ đo trên máy VNA: **$|S_{11}| = -6\text{ dB}$**

- **(a)** Tính hiệu suất phối hợp $e_r$, hiệu suất tổng $e_0$, hệ số tăng ích IEEE **$G_0$** và độ lợi thực tế **$G_{realized}$**. Trình bày song song **cả cách nhân theo số lần** và **cách cộng/trừ theo dB** để tự kiểm chéo kết quả!
- **(b)** Trong buổi phỏng vấn, một sinh viên khẳng định:  
  > *"Vì anten mảng này có độ định hướng rất mạnh ($15\text{ dBi}$), nên tổng công suất sóng $P_{rad}$ nó bức xạ ra không gian sẽ lớn hơn công suất $P_0$ mà máy phát cấp vào!"*  
  Hãy đóng vai Kỹ sư trưởng RF Viettel để **phản biện lại lỗi tư duy này** bằng hình ảnh **chiếc đèn pin** và **định luật bảo toàn năng lượng**.

---

> **Tổng điểm: 1.5 + 2.0 + 2.5 + 2.0 + 2.0 = 10.0 điểm.**  
> *Lưu ý tự rà bài:* Kiểm tra kỹ đơn vị **km vs m**, **lần vs dB/dBi**, **radian vs độ**, **sr**, và dấu âm/dương của $S_{11}$ cũng như các hệ số suy hao $10\log_{10}(e)$!
