# 📘 SỔ TAY GHI CHÉP LÝ THUYẾT & PHẢN BIỆN ANTEN – TRUYỀN SÓNG (ET3280)

> **Quy tắc sử dụng cuốn sổ này:**
> 1. Mỗi buổi học gồm 4 phần: **Bản chất vật lý** → **Công thức & Giới hạn áp dụng** → **Bẫy phỏng vấn / Phản biện** → **Bài làm & Kết quả kiểm định (Gate)**.
> 2. Sau khi bạn tự giải và vượt qua Gate của mỗi buổi, tôi sẽ cập nhật phần **"Đúc kết & Lỗi sai cần nhớ"** vào đúng buổi đó để bạn ôn lại trong 5 phút trước khi thi hoặc đi phỏng vấn.
> 3. Tham chiếu gốc: [Slides ET3280](file:///D:/Thiết%20kế%20ăng%20ten/Slides) · [Tóm tắt lí thuyết](file:///D:/Thiết%20kế%20ăng%20ten/Slides/Tóm%20tắt%20lí%20thuyết.pdf) · [Bản viết tay](file:///D:/Thiết%20kế%20ăng%20ten/Slides/Lý%20thuyết%20và%20bài%20tập%20Anten%20và%20truyền%20sóng.pdf).

---

# BUỔI 1: CƠ CHẾ BỨC XẠ, TRỞ KHÁNG VÀO, PHỐI HỢP TRỞ KHÁNG & HIỆU SUẤT
*Nguồn: Slide Chương 1 (toàn bộ) & Chương 2 (trang 1–13)*  
*Trạng thái Gate 1.1:* 🔄 **Chờ học viên hoàn thành 4 câu kiểm định**

---

## 1.1 Bản chất vật lý: Anten là gì & Tại sao dây dẫn lại bức xạ được?

- **Định nghĩa bản chất (kiểu kỹ sư trưởng):**  
  Anten là **bộ chuyển tiếp (bộ biến đổi trở kháng)** đưa sóng điện từ bị giam trong đường truyền ($Z_0 = 50\ \Omega$) chuyển mượt sang sóng điện từ tự do lan truyền trong không gian ($\eta_0 = 120\pi \approx 377\ \Omega$) và ngược lại.
- **Điều kiện vật lý để có bức xạ điện từ (Ch.1 tr.10):**
  $$dl \cdot \frac{dI}{dt} = dl \cdot \rho_l \cdot a$$
  - **1 câu để nhớ suốt đời:** Muốn bức xạ sóng điện từ thì **điện tích phải có gia tốc ($a \ne 0$)** — tức là dòng điện phải biến thiên theo thời gian ($dI/dt \ne 0$), hoặc dây dẫn bị uốn cong / cắt cụt / mở loe khiến điện tích đổi hướng hoặc đổi tốc độ.
  - **Giới hạn / Đối chứng:**
    - Dòng DC chạy trên dây thẳng vô hạn ($a = 0$) → **KHÔNG bức xạ** (chỉ sinh từ trường tĩnh quanh dây).
    - Dòng RF xoay chiều chạy trên **2 dây song hành khít nhau** ($s \ll \lambda$) → hai dòng ngược chiều tạo hai trường ngược pha triệt tiêu lẫn nhau → **KHÔNG bức xạ** (đó chính là lý do cáp truyền dẫn không bị rò hết sóng ra ngoài!).
    - Khi **mở loe 2 đầu dây song hành ra $180^\circ$** → hai dòng điện cùng hướng cộng hưởng trường với nhau → đường sức điện trường tách khỏi dây dẫn khép vòng kín bay ra không gian → **thành anten Dipole!**

---

## 1.2 Mạch tương đương tại cổng vào anten (Ch.2 tr.4–7)

Khi nhìn từ cặp cực cấp nguồn (a–b), toàn bộ cấu trúc 3D phức tạp của anten được quy về **1 trở kháng phức duy nhất**:

$$Z_A = R_A + jX_A = (R_{rad} + R_L) + jX_A \quad [\Omega]$$

| Thành phần | Ý nghĩa vật lý thực sự | Công suất tương ứng | Mục tiêu thiết kế |
| :--- | :--- | :--- | :--- |
| **$R_{rad}$** (Điện trở bức xạ) | "Điện trở ảo" đại diện cho phần năng lượng thoát ra không gian dưới dạng sóng điện từ | $P_{rad} = \frac{1}{2}|I_g|^2 R_{rad}$ | **Càng lớn so với $R_L$ càng tốt**, và gần $50\ \Omega$ để dễ phối hợp |
| **$R_L$** (Điện trở tổn hao) | Điện trở thật của dây đồng (hiệu ứng bề mặt) + tổn hao điện môi ($\tan\delta$) biến điện thành **nhiệt** | $P_L = \frac{1}{2}|I_g|^2 R_L$ | **Càng nhỏ càng tốt** |
| **$X_A$** (Điện kháng anten) | Năng lượng tích trữ luẩn quẩn ở **trường gần cảm ứng**, không bay đi xa được ($X_A > 0$: cảm; $X_A < 0$: dung) | Công suất phản kháng (vô ích) | Đưa về **$X_A = 0$ (cộng hưởng)** |

- **Hiệu ứng bề mặt (Skin Effect — Ch.2 tr.13):** Ở tần số cao RF, dòng điện không chạy đều trong lõi đồng mà bị ép ra sát lớp vỏ mỏng dày bằng **độ sâu thâm nhập**:
  $$\delta = \sqrt{\frac{2}{\omega \mu_0 \sigma}} \implies R_{RF} = \frac{L}{2\pi b}\sqrt{\frac{\omega \mu_0}{2\sigma}} \propto \sqrt{f}$$
  *(Tần số càng cao, $\delta$ càng mỏng, tiết diện dẫn hiệu dụng càng bé nên $R_{RF}$ tăng theo $\sqrt{f}$!)*

---

## 1.3 Hai kiểu Phối hợp trở kháng — Đừng bao giờ nhầm! (Ch.2 tr.6–10)

1. **Phối hợp liên hợp (Conjugate Matching):** Dùng khi nguồn (như chip RFID có trở kháng phức $Z_g = R_g + jX_g$) nối **trực tiếp** vào anten (không qua đường truyền dài):
   $$Z_A = Z_g^* \iff \begin{cases} R_{rad} + R_L = R_g \\ X_A = -X_g \end{cases}$$
   - **Điểm cần nhớ:** Ngay cả khi phối hợp liên hợp hoàn hảo và anten không tổn hao ($R_L = 0$), **một nửa (50%) công suất nguồn cấp vẫn bị đốt nóng ngay trong nội trở $R_g$ của máy phát** ($P_{rad} = P_g = \frac{1}{2}P_s$). Tương tự ở chế độ thu, 50% năng lượng anten bắt được bị tán xạ ngược lại không gian ($P_T = P_{rad} = \frac{1}{2}P_c$).

2. **Phối hợp đường truyền (Transmission-line Matching):** Dùng khi anten là tải nối cuối đường truyền $Z_0 = 50\ \Omega$ (cáp đồng trục, microstrip, CPWG):
   - **Hệ số phản xạ phức:**
     $$\Gamma = \frac{Z_A - Z_0}{Z_A + Z_0}$$
   - **3 đại lượng tương đương hoàn toàn (phải đổi qua lại trong 3 giây):**
     $$S_{11}\text{ (dB)} = 20\log_{10}|\Gamma| \qquad | \qquad RL\text{ (dB)} = -20\log_{10}|\Gamma| \qquad | \qquad VSWR = \frac{1 + |\Gamma|}{1 - |\Gamma|}$$
   - **Bảng mốc vàng kỹ sư RF bắt buộc thuộc lòng:**

| $|S_{11}|$ (dB) | $|\Gamma|$ | $VSWR$ | Công suất phản xạ $|\Gamma|^2$ | Công suất đi vào anten $e_r = 1 - |\Gamma|^2$ | Ý nghĩa thực tế |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **$-3\text{ dB}$** | 0.707 | 5.83 | 50% | 50% | Rất tệ (mất nửa công suất) |
| **$-6\text{ dB}$** | 0.500 | 3.00 | 25% | 75% | Chuẩn tối thiểu cho ăng-ten điện thoại nhỏ |
| **$-10\text{ dB}$** | **0.316** | **1.92** | **10%** | **90%** | **Chuẩn công nghiệp phổ biến nhất xác định IMBW** |
| **$-15\text{ dB}$** | 0.178 | 1.43 | 3.2% | 96.8% | Rất tốt |
| **$-20\text{ dB}$** | 0.100 | 1.22 | 1% | 99% | Tuyệt hảo (chuẩn radar / đo lường) |

---

## 1.4 Chuỗi Hiệu suất & "Cú lừa kinh điển của $S_{11}$" (Ch.2 tr.12–13)

$$P_{rad} = e_0 P_0 = e_{cd} \cdot e_r \cdot P_0$$

- **Hiệu suất phản xạ (Mismatch efficiency):** $e_r = 1 - |\Gamma|^2$ (tỷ lệ công suất vào được anten không bị dội ngược).
- **Hiệu suất bức xạ (Radiation efficiency):** $e_{cd} = e_c e_d = \frac{P_{rad}}{P_{in}} = \frac{R_{rad}}{R_{rad} + R_L}$ (trong phần đã vào được anten, bao nhiêu % thực sự hóa thành sóng, bao nhiêu % biến thành nhiệt).
- **Hiệu suất tổng (Total efficiency):** $e_0 = e_{cd} \cdot e_r$.

> [!WARNING]
> **BẪY PHỎNG VẤN KINH ĐIỂN:** Một cục **điện trở tải 50 Ω** (dummy load) đo trên VNA cho $|S_{11}| = -40\text{ dB}$ ($VSWR \approx 1.02$, $e_r = 99.99\%$) trên dải thông từ DC đến 10 GHz! Tại sao nó KHÔNG phải anten tốt? Vì $R_{rad} = 0, R_L = 50\ \Omega \implies e_{cd} = 0\% \implies P_{rad} = 0\text{ W}$!  
> **Bài học khắc cốt:** $|S_{11}|$ đẹp + băng thông rộng **KHÔNG chứng minh anten phát tốt** — đôi khi nó chỉ chứng minh anten của bạn đang **quá tổn hao** (giống cục điện trở trên đế FR-4 kém chất lượng)! Luôn phải kiểm tra cả $e_{cd}$ và Gain thực tế.

---

## 1.5 Bài tập & Phản biện Khóa Cổng — Gate 1.1

*(Học viên tự giải bằng tay/nhẩm trước, KHÔNG bỏ qua bước nào. Sau khi chữa xong sẽ lưu đúc kết vào mục 1.6.)*

1. **Bài tập 1 (Tính số + Bảo toàn công suất + Phối hợp):**  
   Một anten hoạt động tại $f = 2.4\text{ GHz}$ có trở kháng vào $Z_A = 45 + j25\ \Omega$, nối với đường truyền $Z_0 = 50\ \Omega$. Biết điện trở tổn hao của anten là $R_L = 5\ \Omega$.
   - (a) Tính $R_{rad}$, $|\Gamma|$, $S_{11}\text{ (dB)}$, $VSWR$, $e_r$, $e_{cd}$, và $e_0$.
   - (b) Giả sử máy phát gửi tới anten công suất sóng tới $P_0 = 1\text{ W}$. Tính chính xác: công suất phản xạ ngược về nguồn ($P_{ref}$), công suất tỏa nhiệt trên anten ($P_L$), và công suất thực sự bức xạ ra không gian ($P_{rad}$). Kiểm tra $P_{ref} + P_L + P_{rad} = 1\text{ W}$.
   - (c) Nhìn vào phần ảo $+j25\ \Omega$, anten đang có tính cảm hay tính dung? Nếu muốn mắc **1 linh kiện nối tiếp** ngay đầu vào anten để triệt tiêu hoàn toàn phần ảo này tại 2.4 GHz, bạn chọn **tụ điện** hay **cuộn cảm**, và giá trị xấp xỉ bao nhiêu (pF hoặc nH)?

2. **Câu hỏi phản biện 2 (Chuẩn phỏng vấn 20 triệu):**  
   Một kỹ sư thiết kế anten mini $10 \times 10\text{ mm}$ cho thiết bị IoT 2.4 GHz, đem đồ thị VNA khoe với sếp: *"Em đo được $|S_{11}| = -22\text{ dB}$, băng thông rộng tới 400 MHz, anten cực ngon!"*. Đứng ở góc nhìn giáo sư/kỹ sư trưởng, bạn đặt ngay **nghi vấn vật lý** gì? Bạn yêu cầu đo/kiểm tra thêm chỉ số nào để vạch trần sự thật?

3. **Câu hỏi phản biện 3 (Gắn trực tiếp vào bài Liang 2015 của bạn):**  
   Trong ghi chú [Liang_2015_DualBand_CP_Complementary_NOTE.md](file:///D:/Thiết%20kế%20ăng%20ten/notes/Liang_2015_DualBand_CP_Complementary_NOTE.md) (mục 4.5), tại $2.41\text{ GHz}$ mô phỏng HFSS của bạn cho $Z_{in} = 54.9 - j38.8\ \Omega$ (hệ $50\ \Omega$).  
   - Không cần bấm máy phức tạp, chỉ nhìn hai con số $54.9$ và $-j38.8$: thủ phạm chính làm $S_{11}$ chưa sâu là phần thực hay phần ảo?
   - Anten tại $2.41\text{ GHz}$ đang mang tính cảm hay dung?

4. **Câu hỏi nhẩm nhanh 4 (Kiểm tra trực giác công thức):**  
   Với cùng một thanh dây dẫn bằng đồng (chiều dài $L$, bán kính $b$ không đổi), khi tăng tần số làm việc từ $100\text{ MHz}$ lên $10\text{ GHz}$ (tăng 100 lần), điện trở tổn hao cao tần $R_{RF}$ của thanh dây tăng lên bao nhiêu lần? Giải thích bằng 1 câu.

---

## 1.6 Đúc kết & Lỗi sai cần nhớ của Học viên (Cập nhật sau khi vượt Gate 1.1)

*(Chờ cập nhật sau khi học viên trả lời Gate 1.1)*
