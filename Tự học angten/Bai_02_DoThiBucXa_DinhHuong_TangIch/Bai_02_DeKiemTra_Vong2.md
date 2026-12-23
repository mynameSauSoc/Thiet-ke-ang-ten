# 📝 ĐỀ KIỂM TRA BÀI 02 — VÒNG 2 (CHUẨN KỸ SƯ RF/ANTEN VIETTEL 10/10)

> **Thời gian gợi ý:** 45–55 phút  
> **Thang điểm:** 10.0 điểm (yêu cầu đạt **10/10** để mở khóa Bài 03)  
> **Quy định:** Tự làm hoàn toàn bằng tư duy, giấy nháp và máy tính cầm tay. Đề này **KHÔNG kèm đáp án**. Trình bày rõ từng bước tính, đơn vị chuẩn (m, cm, km, GHz, sr, lần, dB, dBi, dBd) và giải thích ngắn gọn bản chất vật lý cho từng kết luận.

---

### Câu 1 (2.5 điểm — Thực chiến phòng Lab Viettel | Đo trường xa anten lớn)
Một hệ thống **radar băng X** của Viettel sử dụng anten mảng phẳng có kích thước đường chéo lớn nhất **$D = 1.2\text{ m}$**, làm việc tại tần số **$f = 9.5\text{ GHz}$** ($c = 3 \times 10^8\text{ m/s}$).

- **(a)** Tính bước sóng $\lambda$ (ghi cả đơn vị **m** và **cm**) và khoảng cách bắt đầu vùng trường xa Fraunhofer $R_{far} = \dfrac{2D^2}{\lambda}$.
- **(b)** Giả sử phòng đo của bạn chỉ dài **$8\text{ m}$** (không được phép giảm tần số làm việc của radar!). Hãy nêu tên và giải thích ngắn gọn nguyên lý hoạt động của **2 kỹ thuật đo công nghiệp** giúp vẫn đo được chính xác đồ thị bức xạ trường xa ở đúng tần số $9.5\text{ GHz}$ ngay trong phòng $8\text{ m}$.

---

### Câu 2 (2.5 điểm — Thực chiến Liang 2015 | Tăng ích, `dBd` & Quy tắc gom 1 chiều)
Một anten phân cực tròn phát **2 chiều** (bi-directional, tương tự cấu trúc trong bài báo Liang 2015) có các thông số tại tần số hoạt động:
- Hệ số định hướng cực đại: **$D_0 = 2.5\text{ dBi}$**
- Hiệu suất bức xạ: **$e_{cd} = 60\%$** (tổn hao đáng kể vì dùng đế FR-4)
- Hệ số phản xạ tại cổng vào: **$|S_{11}| = -10\text{ dB}$**

- **(a)** Tính hệ số tăng ích IEEE **$G_0$** (đơn vị **dBi**), độ lợi thực tế **$G_{\text{realized}}$** (đơn vị **dBi**), và quy đổi **$G_0$** sang đơn vị **`dBd`**. *(Ghi rõ bước đổi $e_{cd}, e_r$ sang dB!)*
- **(b)** Nếu bạn đặt thêm **1 mặt phản xạ kim loại tối ưu** phía sau anten để chặn và hắt ngược toàn bộ sóng phía sau về phía trước, biến anten thành phát **1 chiều** (giả sử $e_{cd}$ và $|S_{11}|$ không đổi):
  - $D_0$ và $G_{\text{realized}}$ sẽ tăng thêm xấp xỉ bao nhiêu **dB**, và đạt giá trị mới là bao nhiêu **dBi**?
  - Giải thích bản chất bằng **góc búp sóng đặc $\Omega_A$**.

---

### Câu 3 (2.5 điểm — Ứng dụng vệ tinh LEO | Búp đỉnh phẳng vs Búp thật mảng phẳng)
Một vệ tinh quỹ đạo thấp **LEO** (tương tự Starlink) bay ở độ cao **$H = 550\text{ km}$** so với mặt đất, chiếu thẳng đứng xuống tạo một **vùng phủ hình tròn** đường kính **$d = 80\text{ km}$** (coi mặt đất trong vùng phủ đủ nhỏ để xem là phẳng).

- **(a)** Tính diện tích vùng phủ $A$ ($\text{km}^2$), góc búp sóng đặc $\Omega_A$ ($\text{sr}$), và hệ số định hướng **$D_0$** (cả **số lần** và **dBi**) theo **mô hình lý tưởng đỉnh phẳng (Flat-top)** (giả sử $100\%$ năng lượng phân bố đều trong đường tròn $80\text{ km}$, ngoài bằng $0$).
- **(b)** Thực tế, đường tròn đường kính $80\text{ km}$ là đường đồng mức **$-3\text{ dB}$** của một anten **mảng phẳng thật** (có phần tràn rìa và các búp phụ). Hãy tính góc nhìn nón $\theta_1 = \theta_2$ (theo **độ**), ước lượng **$D_0$ thực tế** bằng công thức mảng phẳng $\dfrac{32{,}400}{\theta_1 \cdot \theta_2}$ (cả **số lần** và **dBi**), và giải thích rõ **tại sao** kết quả (b) lại **thấp hơn** kết quả (a)!

---

### Câu 4 (2.5 điểm — Phỏng vấn Kỹ sư RF Viettel | Nguyên lý nghịch đảo trong hệ thống Radar thật)
Trong một trạm Radar thu-phát (T/R) hiện đại, người ta dùng **chung 1 chiếc anten mảng thụ động** nối qua bộ tuần hoàn từ tính **Ferrite Circulator** để tách thành 2 nhánh: nhánh phát đi ra từ bộ khuếch đại công suất **PA**, và nhánh thu đi vào bộ khuếch đại tạp âm thấp **LNA**.

- **(a)** Nếu chỉ xét **riêng khối anten mảng thụ động** (tháo rời khỏi mạch, đo riêng trên máy VNA / buồng đo), đồ thị bức xạ khi nó hoạt động ở chế độ Phát và chế độ Thu có giống hệt nhau không? Dựa vào định lý nào và cần những điều kiện gì?
- **(b)** Nếu xét **cả cụm hoàn chỉnh `Anten + Ferrite Circulator + PA/LNA`**, Nguyên lý nghịch đảo **còn đúng không**? Giải thích ngắn gọn vai trò bất đối xứng / một chiều của **từng thành phần** (Circulator và PA/LNA) khiến nguyên lý bị phá vỡ!

---

> **Tổng điểm: 2.5 + 2.5 + 2.5 + 2.5 = 10.0 điểm.**  
> *Lưu ý tự kiểm tra:* Soát lại dấu `+ / −` khi đổi `dBi ↔ dBd`, khi cộng `10·log₁₀(e)`, đơn vị **độ** trong công thức `32,400 / (θ₁·θ₂)`, và phân biệt rành mạch `khối thụ động` vs `cả cụm tích cực`!
