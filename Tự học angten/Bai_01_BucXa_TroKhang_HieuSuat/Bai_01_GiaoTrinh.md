# 📡 BÀI 01: CƠ CHẾ BỨC XẠ, TRỞ KHÁNG VÀO, PHỐI HỢP TRỞ KHÁNG & HIỆU SUẤT

> **Nguồn bám sát:** Slide ET3280 (ĐHBKHN) — *Chương 1 (toàn bộ)* & *Chương 2 (trang 1–13)*  
> **Mục tiêu sau bài học:** Một người **bắt đầu từ con số 0** vẫn có thể tự giải thích bằng hình ảnh tại sao anten phát được sóng, giải phẫu chính xác $Z_A$, đổi nhanh giữa $S_{11}$ / $RL$ / $VSWR$ / `% công suất`, tính bảo toàn công suất $P_0 = P_{ref} + P_L + P_{rad}$, và **không bao giờ bị lừa** bởi một cục điện trở 50 Ω!

---

## 🎯 Lộ trình 3 tầng trong mỗi phần học
1. **Hình dung đời thường** (cho người chưa biết gì về điện)
2. **Bản chất vật lý & Công thức chuẩn kỹ sư** (giải thích từng ký hiệu, đơn vị và **giới hạn áp dụng**)
3. **Ví dụ thực chiến & Bẫy hay gặp** (tính từng dòng chi tiết, nhắc lỗi đổi đơn vị)

---

## PHẦN 1: CƠ CHẾ BỨC XẠ — TẠI SAO DÂY THẲNG KHÔNG PHÁT SÓNG, CÒN ANTEN THÌ CÓ?

![Cơ chế bức xạ: Dòng DC vs 2 dây song hành vs Dipole mở loe](./images/fig01_co_che_buc_xa.png)

### 1.1 Hình dung đời thường (từ con số 0)
Hãy nhìn hình trên từ trái sang phải:
- **Tranh A — Dòng DC thẳng đều:** Hãy tưởng tượng một chiếc ô tô chạy **thẳng băng, đều ga** trên đường cao tốc phẳng lì. Nó không phanh gấp, không tăng ga, không đánh lái. Dòng điện một chiều (DC) trên dây sạc điện thoại cũng y hệt vậy: các hạt điện tích nối đuôi nhau chạy đều đặn → chỉ tạo một vùng từ trường tĩnh ôm sát dây, **không có sóng nào tách ra bay đi xa được!**
- **Tranh B — 2 dây song hành khít nhau:** Bây giờ ta cho dòng điện xoay chiều cao tần (RF) chạy trên 2 sợi dây đồng đặt sát cạnh nhau (giống ruột và vỏ cáp truyền hình, hay dây đôi). Dòng dây trên chạy sang phải tạo sóng $(+)$, cùng lúc dòng dây dưới chạy ngược sang trái tạo sóng $(-)$. Giống **hai người đẩy cùng lực nhưng ngược chiều vào một chiếc hộp**: lực triệt tiêu nhau ngay gần dây! Nhờ vậy cáp truyền dẫn **giữ sóng chạy bên trong** mà không bị rò hết ra không khí.
- **Tranh C — Mở loe 2 nhánh thành Anten Dipole:** Điều kỳ diệu xảy ra khi ta **bẻ loe 2 đầu dây ra $180^\circ$**! Lúc này dòng điện chạy trên hai nhánh lại **cùng hướng với nhau** (cùng đẩy sang phải rồi cùng đẩy sang trái). Các đường sức điện trường bị uốn cong, xoắn lại và **tách hẳn khỏi dây dẫn thành các vòng sóng kín bay ra ngoài không gian!** Đó chính là **anten Dipole**.

> **Định nghĩa bản chất của kỹ sư RF:**  
> Anten không phải là "thanh sắt ma thuật tự sinh ra sóng". Anten chính là **một cái phễu chuyển đổi trở kháng** đưa sóng điện từ đang bị "giam chặt" trong cáp/ống dẫn sóng ($Z_0 = 50\ \Omega$) thoát mượt ra không khí tự do ($\eta_0 = 120\pi \approx 377\ \Omega$) — và làm ngược lại khi thu sóng!

### 1.2 Bản chất vật lý & Công thức gốc (ET3280 Ch.1 tr.8–11)
Để một đoạn dây ngắn chiều dài $dl$ phát ra bức xạ điện từ, ta có phương trình gốc:

$$dl \cdot \frac{dI}{dt} = dl \cdot \rho_l \cdot a$$

**Giải thích từng ký hiệu & đơn vị:**
- $dl$ ($\text{m}$): chiều dài vi phân của đoạn dây dẫn.
- $I$ ($\text{A}$): cường độ dòng điện chạy trên dây.
- $\dfrac{dI}{dt}$ ($\text{A/s}$): tốc độ biến thiên của dòng điện theo thời gian.
- $\rho_l$ ($\text{C/m}$): mật độ điện tích dài (lượng điện tích trên 1 mét dây).
- $a = \dfrac{dv}{dt}$ ($\text{m/s}^2$): **gia tốc của điện tích**.

> **1 câu để nhớ suốt đời:** Muốn bức xạ sóng điện từ thì **điện tích PHẢI có gia tốc ($a \neq 0$)** — tức là dòng điện phải biến thiên theo thời gian (xoay chiều RF), **hoặc** cấu trúc dây phải uốn cong / cắt cụt / mở loe để ép điện tích đổi hướng!

**Giới hạn áp dụng (khi nào KHÔNG bức xạ dù có dòng điện):**
- Dòng DC thẳng đều ($dI/dt = 0 \Rightarrow a = 0$) trên dây thẳng dài vô hạn → **KHÔNG bức xạ**.
- Hai dây song hành khít nhau ($s \ll \lambda$, dòng ngược pha $I_1 = -I_2$) → mỗi dây có thể bức xạ riêng lẻ nhưng **tổng trường ở xa triệt tiêu về 0** → **KHÔNG bức xạ** (lợi dụng để làm cáp dẫn sóng).

### 1.3 Làm quen nhanh: 6 nguồn bức xạ nguyên tố (ET3280 Ch.1 tr.27–32)
Mọi chiếc anten phức tạp trên đời đều có thể "ghép hình" từ 6 viên gạch cơ bản sau:

| STT | Tên nguồn nguyên tố | Hình dung đơn giản | Ứng dụng / Vai trò hay gặp |
| :---: | :--- | :--- | :--- |
| 1 | **Dipol điện** | Một đoạn dây thẳng cực ngắn có dòng điện dao động lên xuống | Nền tảng của anten dây, Dipole, Yagi, Monopole |
| 2 | **Dipol từ** | Đối ngẫu từ của dipol điện (dòng từ dao động) | Mô hình hóa **khe hở / slot** trên tấm kim loại |
| 3 | **Vòng điện nguyên tố** | Một vòng dây dẫn nhỏ mang dòng điện xoay chiều | Anten vòng (Loop), đầu đọc RFID/NFC tần thấp |
| 4 | **Vòng từ nguyên tố** | Một vòng dòng từ nhỏ tương đương dipol điện | Mô hình bức xạ ở rìa anten mạch in (Patch) |
| 5 | **Nguyên tố bức xạ hỗn hợp** | Cặp Dipol điện + Dipol từ đặt vuông góc đồng pha (nguồn Huygens) | Bức xạ **1 hướng duy nhất** (triệt tiêu sóng ngược sau lưng) |
| 6 | **Cặp dipol điện vuông góc** | 2 thanh dipole đặt chữ thập lệch pha $90^\circ$ | Tạo **sóng phân cực tròn (CP)** cho vệ tinh / GPS |

*(Bạn chưa cần thuộc công thức trường xa của 6 nguồn này ngay ở Bài 01 — sang Bài 02 và Bài 05 ta sẽ mổ xẻ chi tiết từng nguồn!)*

---

## PHẦN 2: TRỞ KHÁNG VÀO $Z_A$, MẠCH THEVENIN & HIỆU ỨNG BỀ MẶT (SKIN DEPTH)

![Giải phẫu trở kháng vào Z_A = R_rad + R_L + jX_A và hiệu ứng bề mặt](./images/fig02_mach_tuong_duong_ZA.png)

### 2.1 Hình dung đời thường (từ con số 0)
Khi cắm dây nguồn vào hai cực **(a–b)** của một chiếc anten, máy phát chẳng nhìn thấy hình dáng 3D phức tạp của anten đâu — nó chỉ "cảm nhận" được **3 món đồ mắc nối tiếp** như trên hình:

1. **$R_{rad}$ (Điện trở bức xạ) = Bóng đèn phát sáng:**  
   Nó **KHÔNG nóng lên**! Nó là một "điện trở ảo" mà kỹ sư dùng để đại diện cho phần năng lượng **đã thoát ra ngoài không gian thành sóng điện từ có ích**. (Bóng đèn sáng càng mạnh $\leftrightarrow$ sóng bay ra càng khỏe!)
2. **$R_L$ (Điện trở tổn hao) = Cục tỏa nhiệt vô ích:**  
   Đây là điện trở **thật** của dây đồng, mối hàn và tấm nhựa/đế điện môi phía dưới. Điện chạy qua đây bị biến thành **nhiệt ấm nóng vô ích** — chẳng có sóng nào bay đi cả!
3. **$jX_A$ (Điện kháng anten) = Chiếc lò xo nhún nhảy:**  
   Hãy tưởng tượng bạn bóp lò xo rồi thả ra: năng lượng chạy tới → tích trữ → lại bật ngược về máy phát! Phần $X_A$ chỉ là năng lượng **luẩn quẩn ở ngay sát anten (trường gần)**, không bay đi xa được.
   - Nếu $X_A > 0$ (dấu **`+j`**): anten đang có **tính CẢM** (như dư cuộn cảm) → muốn triệt tiêu thì mắc thêm **tụ điện**!
   - Nếu $X_A < 0$ (dấu **`−j`**): anten đang có **tính DUNG** (như dư tụ điện) → muốn triệt tiêu thì mắc thêm **cuộn cảm**!
   - Nếu $X_A = 0$: anten đang **CỘNG HƯỞNG** ★ (tình trạng đẹp nhất, không có lò xo giằng co!)

### 2.2 Bản chất vật lý & Công thức chuẩn (ET3280 Ch.2 tr.4–7, tr.13)

**Trở kháng vào tổng quát của anten tại cổng a–b:**
$$Z_A = R_A + jX_A = (R_{rad} + R_L) + jX_A \quad [\Omega]$$

**Mạch tương đương Thevenin ở chế độ PHÁT:**
- Máy phát có điện áp đỉnh $V_g$ (V) và nội trở $Z_g = R_g + jX_g$ ($\Omega$).
- Dòng điện chạy trong vòng:
  $$I_g = \frac{V_g}{Z_A + Z_g} = \frac{V_g}{(R_{rad} + R_L + R_g) + j(X_A + X_g)} \quad [\text{A}]$$
- Công suất thực sự bức xạ ra không gian và công suất tỏa nhiệt:
  $$P_{rad} = \frac{1}{2}|I_g|^2 R_{rad} \quad [\text{W}] \qquad ; \qquad P_L = \frac{1}{2}|I_g|^2 R_L \quad [\text{W}] \qquad ; \qquad P_g = \frac{1}{2}|I_g|^2 R_g \quad [\text{W}]$$
  *(Lưu ý hệ số $\frac{1}{2}$ xuất hiện vì $|I_g|$ là **biên độ đỉnh**. Nếu dùng dòng hiệu dụng $I_{rms}$ thì không có $\frac{1}{2}$!)*

**Mạch tương đương Thevenin ở chế độ THU:**
- Khi có sóng tới, anten đóng vai trò như **nguồn phát** có áp $V_T$ và nội trở chính bằng $Z_A = (R_{rad} + R_L) + jX_A$, nối với tải thu $Z_T = R_T + jX_T$.
- Khi phối hợp liên hợp ($Z_T = Z_A^*$), công suất giao tới tải $P_T = \dfrac{|V_T|^2}{8(R_{rad}+R_L)}$, còn phần bị anten tán xạ ngược lại không gian là $P_{rad}$. Nếu anten không tổn hao ($R_L = 0$), ta thu được tối đa **50%** công suất sóng bắt được ($P_T = P_{rad} = \frac{1}{2}P_c$).

**Hiệu ứng bề mặt (Skin Effect — tại sao $R_L$ tăng mạnh ở tần số cao RF?):**
Nhìn lại hai mặt cắt dây đồng ở thẻ giữa của **Hình 2**:
- Ở tần thấp (DC / 50 Hz): dòng điện chảy **đầy cả tiết diện lõi đồng** → đường rộng, trở nhỏ ($R_{DC} = \frac{L}{\sigma \pi b^2}$).
- Ở tần cao (MHz / GHz): dòng điện bị từ trường tự cảm đẩy dạt hết ra **lớp vỏ mỏng sát bề mặt** dày chỉ bằng **độ sâu thâm nhập $\delta$**! Phần lõi giữa hầu như bỏ trống không dẫn điện!

$$\delta = \sqrt{\frac{2}{\omega \mu_0 \sigma}} = \sqrt{\frac{1}{\pi f \mu_0 \sigma}} \quad [\text{m}] \qquad \Longrightarrow \qquad R_{RF} = \frac{1}{\sigma}\frac{L}{2\pi b \delta} = \frac{L}{2\pi b}\sqrt{\frac{\omega \mu_0}{2\sigma}} \quad [\Omega]$$

**Giải thích từng ký hiệu & đơn vị:**
- $\delta$ ($\text{m}$, hay đổi ra $\mu\text{m}$): độ sâu thâm nhập (skin depth).
- $\omega = 2\pi f$ ($\text{rad/s}$): tần số góc; $f$ ($\text{Hz}$): tần số.
- $\mu_0 = 4\pi \times 10^{-7}$ ($\text{H/m}$): độ từ thẩm chân không.
- $\sigma$ ($\text{S/m}$): độ dẫn điện của kim loại (với **đồng**: $\sigma \approx 5.8 \times 10^7\ \text{S/m}$).
- $L$ ($\text{m}$): chiều dài thanh dây dẫn; $b$ ($\text{m}$): bán kính tiết diện dây.

> **Quy luật tỉ lệ vàng để nhẩm trong 1 giây:**  
> $$\delta \propto \frac{1}{\sqrt{f}} \qquad \text{và} \qquad R_{RF} \propto \sqrt{f}$$  
> *(Ví dụ: $f$ tăng **4 lần** → $\delta$ mỏng đi **2 lần** → $R_{RF}$ tăng **2 lần**!)*  
> **Giới hạn áp dụng:** Công thức $R_{RF} = \frac{L}{2\pi b \sigma \delta}$ chỉ đúng khi dây dẫn **dày hơn nhiều độ sâu thâm nhập** ($b \gg \delta$, đúng hầu hết ở dải RF/GHz). Nếu tần cực thấp ($\delta \ge b$) thì dùng công thức $R_{DC}$.

### 2.3 Công thức bù triệt tiêu phần ảo $jX_A$ bằng 1 linh kiện nối tiếp
Nhớ mẹo đối dấu cực dễ:
- **Nếu anten có tính CẢM ($+jX_A > 0$):** mắc nối tiếp **1 Tụ điện $C$** có dung kháng $-jX_C = -j\dfrac{1}{\omega C}$ để $X_A - X_C = 0$:
  $$C = \frac{1}{2\pi f \, |X_A|} \quad [\text{F}]$$
- **Nếu anten có tính DUNG ($-jX_A < 0$):** mắc nối tiếp **1 Cuộn cảm $L$** có cảm kháng $+jX_L = +j\omega L$ để $-|X_A| + X_L = 0$:
  $$L = \frac{|X_A|}{2\pi f} \quad [\text{H}]$$

*(**Bẫy đổi đơn vị hay chết nhất:** GHz phải nhân $10^9$ ra Hz; MHz nhân $10^6$; $\text{nH} = 10^{-9}\text{ H}$; $\text{pF} = 10^{-12}\text{ F}$! Quên 1 số 0 là sai lệch cả nghìn lần!)*

---

## PHẦN 3: HAI KIỂU PHỐI HỢP TRỞ KHÁNG & BẢNG MỐC VÀNG $|S_{11}|$ – $RL$ – $VSWR$

![Ống nước khớp cỡ và đồ thị vàng S11 - VSWR - e_r](./images/fig03_phoi_hop_tro_khang_S11.png)

### 3.1 Đừng bao giờ nhầm 2 kiểu phối hợp trở kháng! (ET3280 Ch.2 tr.6–10)

| Tiêu chí | Kiểu 1: Phối hợp liên hợp (*Conjugate Matching*) | Kiểu 2: Phối hợp đường truyền (*Transmission-line Matching*) |
| :--- | :--- | :--- |
| **Khi nào dùng?** | Nguồn nối **trực tiếp sát anten** (không qua cáp dài) — điển hình là **chip thẻ RFID** | Anten là tải đặt cuối **đường truyền chuẩn $Z_0 = 50\ \Omega$** (cáp đồng trục, microstrip, CPWG, đo VNA) |
| **Điều kiện đẹp nhất** | $Z_A = Z_g^* \iff \begin{cases} R_{rad} + R_L = R_g \\ X_A = -X_g \end{cases}$ | $Z_A = Z_0 = 50 + j0\ \Omega \iff \Gamma = 0$ |
| **Đặc điểm sinh tử cần nhớ** | Dù lý tưởng hoàn hảo ($R_L = 0$), **vẫn mất đúng 50% công suất đốt nóng ngay trong nội trở $R_g$ của nguồn!** ($P_{rad} = P_g = \frac{1}{2}P_s$) | Nếu khớp hoàn hảo $Z_A = 50\ \Omega$, **100% công suất sóng tới trên cáp đi vào anten!** ($e_r = 100\%$) |

### 3.2 Hình dung đời thường cho Phối hợp đường truyền $50\ \Omega$
Hãy nhìn 2 ống nước ở nửa trên **Hình 3**:
- **Ống bằng cỡ ($Z_A = Z_0 = 50\ \Omega$):** Nước chảy ào ào qua mượt 100%, không hề bị dội ngược.
- **Ống to nối đột ngột vào ống nhỏ ($Z_A \neq 50\ \Omega$):** Nước đập vào "gờ thắt cổ chai" → **một phần lọt qua vào anten ($e_r$), một phần dội ngược lại về máy phát ($|\Gamma|^2$)**. Sóng tới và sóng dội cộng hưởng giao thoa với nhau tạo thành **sóng dừng** trên cáp (nhấp nhô đỉnh cao $V_{max}$ và đáy thấp $V_{min}$).

### 3.3 Bộ 4 công thức tương đương (bắt buộc đổi qua lại trong 3 giây!)

1. **Hệ số phản xạ phức:**
   $$\Gamma = \frac{Z_A - Z_0}{Z_A + Z_0} \qquad \Longrightarrow \qquad |\Gamma| = \frac{\sqrt{(R_A - Z_0)^2 + X_A^2}}{\sqrt{(R_A + Z_0)^2 + X_A^2}}$$
   *(Mẹo: $|\Gamma|$ luôn nằm từ $0$ [khớp hoàn hảo] đến $1$ [hở mạch/ngắn mạch, dội ngược 100%].)*

2. **Hệ số phản xạ $S_{11}$ tính theo dB (luôn $\le 0$ dB, càng âm càng tốt):**
   $$S_{11}\text{ (dB)} = 20\log_{10}|\Gamma|$$

3. **Tổn hao ngược — Return Loss $RL$ tính theo dB (luôn $\ge 0$ dB, càng dương càng tốt):**
   $$RL\text{ (dB)} = -20\log_{10}|\Gamma| = -S_{11}\text{ (dB)}$$
   *(**Cẩn thận phân biệt ký hiệu!** $R_L$ [có chữ L nhỏ, đơn vị $\Omega$] là **điện trở tổn hao**, còn $RL$ [chữ L hoa, đơn vị dB] là **Return Loss**!)*

4. **Tỷ số điện áp sóng dừng — $VSWR$ (luôn $\ge 1$, càng gần 1 càng tốt):**
   $$VSWR = \frac{V_{max}}{V_{min}} = \frac{1 + |\Gamma|}{1 - |\Gamma|}$$

> **Lưu ý bẫy hệ số 20 vs 10:**  
> Vì $\Gamma$ là tỷ số **ĐIỆN ÁP** ($V^-/V^+$), nên đổi ra dB phải dùng **`20·log10|Γ|`**. Còn tỷ lệ **CÔNG SUẤT** phản xạ là **$|\Gamma|^2$** (bình phương lên!), nên nếu đổi theo công suất thì $10\log_{10}(|\Gamma|^2) = 20\log_{10}|\Gamma|$ — vẫn ra đúng con số đó!

### 3.4 Bảng mốc vàng kỹ sư RF bắt buộc thuộc lòng

| $\|S_{11}\|$ (dB) | $RL$ (dB) | $\|\Gamma\|$ | $VSWR$ | Công suất phản xạ $\|\Gamma\|^2$ | Công suất vào anten $e_r = 1 - \|\Gamma\|^2$ | Đánh giá thực tế |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$-3\text{ dB}$** | $+3\text{ dB}$ | 0.707 | 5.83 | 50% | 50% | Rất tệ (mất nửa công suất ở cổng) |
| **$-6\text{ dB}$** | $+6\text{ dB}$ | 0.500 | 3.00 | 25% | 75% | Chuẩn tối thiểu cho anten điện thoại nhỏ |
| **$-10\text{ dB}$** | **$+10\text{ dB}$** | **0.316** | **1.92** | **10%** | **90%** | **★ Chuẩn công nghiệp phổ biến nhất (IMBW)** |
| **$-15\text{ dB}$** | $+15\text{ dB}$ | 0.178 | 1.43 | 3.2% | 96.8% | Rất tốt |
| **$-20\text{ dB}$** | $+20\text{ dB}$ | 0.100 | 1.22 | 1% | 99% | Tuyệt hảo (chuẩn Radar / đo lường) |

---

## PHẦN 4: CHUỖI HIỆU SUẤT & "CÚ LỪA KINH ĐIỂN CỦA CỤC ĐIỆN TRỞ 50 Ω"

![Dòng chảy công suất P_0 đến P_rad và cú lừa cục điện trở 50 Ohm](./images/fig04_dong_chay_cong_suat_va_cu_lua_50ohm.png)

### 4.1 Hình dung đời thường: "2 chốt thu phí"
Hãy nhìn sơ đồ dòng chảy bên trái của **Hình 4**: Công suất $P_0$ từ máy phát muốn biến thành sóng bay ra không gian ($P_{rad}$) bắt buộc phải đi qua **2 chốt chặn liên tiếp**:
- **Chốt 1 — Phối hợp cổng vào ($e_r$):** Cổng hẹp hay vừa khít? Nếu vừa ($S_{11}$ sâu), phần lớn lọt vào được bên trong thành $P_{in}$. Phần còn lại $P_{ref}$ bị dội thẳng về nguồn.
- **Chốt 2 — Chất lượng vật liệu ($e_{cd}$):** Sau khi lọt vào trong anten, năng lượng phải chia làm 2 ngả: **sóng thật bay đi ($P_{rad}$)** hay **đốt nóng đồng/nhựa ($P_L$)**.

### 4.2 Công thức chuỗi hiệu suất & Bảo toàn công suất (ET3280 Ch.2 tr.12–13)

$$P_{rad} = e_{cd} \cdot P_{in} = e_{cd} \cdot e_r \cdot P_0 = e_c \cdot e_d \cdot (1 - |\Gamma|^2) \cdot P_0 = e_0 \cdot P_0$$

Trong đó:
- $e_r = 1 - |\Gamma|^2$: **hiệu suất phối hợp (phản xạ)** (không đơn vị, $0 \le e_r \le 1$).
- $e_{cd} = e_c \cdot e_d = \dfrac{P_{rad}}{P_{in}} = \dfrac{R_{rad}}{R_{rad} + R_L}$: **hiệu suất bức xạ** ($e_c$: tổn hao dẫn điện đồng; $e_d$: tổn hao điện môi — thực tế khó tách riêng nên gộp chung là $e_{cd}$).
- $e_0 = e_{cd} \cdot e_r$: **hiệu suất tổng** (tổng kết qua cả 2 chốt chặn).

**Định luật bảo toàn công suất (mẹo tự kiểm tra bài thi không bao giờ sai):**
$$P_{ref} + P_L + P_{rad} = P_0$$
*(Với $P_{ref} = |\Gamma|^2 P_0$, $P_{in} = e_r P_0 = P_0 - P_{ref}$, $P_L = (1 - e_{cd})P_{in}$, $P_{rad} = e_{cd} P_{in}$.)*

### 4.3 Cảnh báo đỏ: "Cú lừa cục điện trở 50 Ω" (Câu tủ phỏng vấn!)
Nhìn nửa phải của **Hình 4**:
- **Cục điện trở 50 Ω (Dummy Load)** gắn vào máy đo VNA cho đường $S_{11} = -40\text{ dB}$ **siêu sâu và phẳng lì** từ DC tới hàng chục GHz! Người mới nhìn vào tưởng "siêu anten băng cực rộng"!
- **Sự thật vật lý:** Điện trở 50 Ω có $R_L = 50\ \Omega$, $R_{rad} = 0\ \Omega$! Vì vậy:
  - Chốt 1 ($e_r$): $99.99\%$ công suất **chui vào được** (không dội lại).
  - Chốt 2 ($e_{cd}$): **0%** hóa thành sóng — **100% biến thành nhiệt!**
- **Bài học sống còn cho kỹ sư:** Trong thiết kế thật (như làm anten mini trên đế FR-4 tổn hao cao), nếu $S_{11}$ bỗng nhiên sâu đẹp bất thường và băng thông rộng bất thường → **hãy nghi ngờ ngay nó đang quá tổn hao** (giống cục điện trở!). **KHÔNG BAO GIỜ** kết luận anten tốt chỉ bằng mỗi đồ thị $S_{11}$; bắt buộc phải kiểm tra thêm **hiệu suất bức xạ $e_{cd}$ (hoặc $e_0$)** và **độ tăng ích thực tế (Gain / Realized Gain)**!

---

## PHẦN 5: 3 VÍ DỤ MẪU GIẢI TỪNG BƯỚC (TỪ SIÊU DỄ → THỰC CHIẾN)

### Ví dụ 1 (Siêu dễ): Đổi nhanh $S_{11}$, $RL$, $VSWR$ và tách công suất ở cổng vào
**Đề bài:** Một anten điện thoại cỡ nhỏ đạt mức phối hợp tối thiểu $|S_{11}| = -6\text{ dB}$. Máy phát đưa tới công suất sóng tới $P_0 = 2\text{ W}$. Tính: $RL$ (dB), $|\Gamma|$, $VSWR$, công suất bị phản xạ $P_{ref}$ và công suất đi vào anten $P_{in}$.

**Giải từng bước:**
1. **Return Loss $RL$:** đổi dấu của $S_{11}$ → $RL = -(-6) = \mathbf{6\text{ dB}}$.
2. **Độ lớn hệ số phản xạ $|\Gamma|$:**
   $$|\Gamma| = 10^{S_{11}/20} = 10^{-6/20} = 10^{-0.3} \approx \mathbf{0.5012}$$
   *(Ghi chú: trong bảng nhẩm nhanh người ta hay làm tròn $0.500$, vì thế bảng ghi $25\%$ và $VSWR = 3.00$.)*
3. **Tỷ số sóng dừng $VSWR$:**
   $$VSWR = \frac{1 + 0.5012}{1 - 0.5012} = \frac{1.5012}{0.4988} \approx \mathbf{3.01}$$
4. **Công suất phản xạ & Công suất đi vào:**
   - $|\Gamma|^2 = (0.5012)^2 \approx 0.2512$ ($25.12\%$ dội ngược).
   - $P_{ref} = 0.2512 \times 2 = \mathbf{0.5024\text{ W}}$.
   - $P_{in} = P_0 - P_{ref} = 2 - 0.5024 = \mathbf{1.4976\text{ W}}$ ($\approx 74.88\%$).

---

### Ví dụ 2 (Trung bình): Tính Skin Depth $\delta$ và sự thay đổi của $R_{RF}$
**Đề bài:** Một thanh dây đồng thẳng dài $L = 10\text{ cm}$, bán kính $b = 1\text{ mm}$, độ dẫn điện $\sigma = 5.8 \times 10^7\ \text{S/m}$.
(a) Tính độ sâu thâm nhập $\delta$ và $R_{RF}$ tại $f_1 = 2.4\text{ GHz}$ (so sánh với $R_{DC}$).
(b) Nếu giảm tần số xuống $f_2 = 600\text{ MHz}$ (giảm 4 lần), $\delta$ và $R_{RF}$ thay đổi thế nào?

**Giải từng bước:**
1. **Đổi hết sang đơn vị chuẩn SI trước khi bấm máy (tránh bẫy!):**
   - $L = 10\text{ cm} = 0.10\text{ m}$
   - $b = 1\text{ mm} = 10^{-3}\text{ m}$
   - $f_1 = 2.4\text{ GHz} = 2.4 \times 10^9\text{ Hz}$
   - $\omega_1 = 2\pi f_1 = 2\pi \times 2.4 \times 10^9 \approx 1.508 \times 10^{10}\text{ rad/s}$
   - $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$
2. **Độ sâu thâm nhập ở $2.4\text{ GHz}$:**
   $$\delta_1 = \sqrt{\frac{2}{\omega_1 \mu_0 \sigma}} = \sqrt{\frac{2}{(1.508 \times 10^{10})(4\pi \times 10^{-7})(5.8 \times 10^7)}} \approx 1.349 \times 10^{-6}\text{ m} = \mathbf{1.35\ \mu\text{m}}$$
   *(Hãy tưởng tượng: sợi dây dày $1000\ \mu\text{m}$, nhưng dòng điện 2.4 GHz chỉ chịu chạy ở lớp vỏ mỏng **$1.35\ \mu\text{m}$** ngoài cùng — mỏng hơn cả 1/50 sợi tóc!)*
3. **Điện trở cao tần $R_{RF}$ ở $2.4\text{ GHz}$ (kiểm điều kiện $b = 1000\ \mu\text{m} \gg \delta = 1.35\ \mu\text{m}$ → ĐÚNG!):**
   $$R_{RF,1} = \frac{L}{2\pi b \sigma \delta_1} = \frac{0.10}{2\pi (10^{-3})(5.8 \times 10^7)(1.349 \times 10^{-6})} \approx \mathbf{0.203\ \Omega}$$
   So với điện trở một chiều $R_{DC} = \dfrac{0.10}{(5.8 \times 10^7)\pi(10^{-3})^2} \approx 0.000549\ \Omega$: **$R_{RF}$ lớn gấp ~370 lần $R_{DC}$!**
4. **Khi tần số giảm từ $2.4\text{ GHz}$ xuống $600\text{ MHz}$ (giảm 4 lần):**
   - Vì $\delta \propto 1/\sqrt{f}$ → $\delta_2 = \delta_1 \times \sqrt{4} = 2 \times 1.349 \approx \mathbf{2.70\ \mu\text{m}}$ (dày gấp đôi).
   - Vì $R_{RF} \propto \sqrt{f}$ → $R_{RF,2} = R_{RF,1} / \sqrt{4} = 0.203 / 2 \approx \mathbf{0.102\ \Omega}$ (giảm một nửa).

---

### Ví dụ 3 (Thực chiến): Giải trọn bộ $Z_A$, hiệu suất, bảo toàn công suất & triệt tiêu $X_A$
**Đề bài:** Một anten Wi-Fi băng $f = 5\text{ GHz}$ có trở kháng vào $Z_A = 60 - j30\ \Omega$, nối với đường truyền $Z_0 = 50\ \Omega$. Biết điện trở tổn hao $R_L = 10\ \Omega$, công suất sóng tới $P_0 = 2\text{ W}$.
- (a) Tính $R_{rad}$, $|\Gamma|$, $S_{11}$ (dB), $RL$ (dB), $VSWR$, $e_r$, $e_{cd}$, $e_0$.
- (b) Tách chính xác $P_{ref}$, $P_L$, $P_{rad}$ và kiểm tra tổng = $2\text{ W}$.
- (c) Chọn **1 linh kiện nối tiếp** ngay đầu vào anten để triệt tiêu phần ảo $-j30\ \Omega$ tại $5\text{ GHz}$ và tính giá trị.

**Giải từng bước:**
- **(a) Tính các tham số:**
  1. Phần thực $R_A = R_{rad} + R_L = 60\ \Omega \implies R_{rad} = 60 - 10 = \mathbf{50\ \Omega}$.
  2. Độ lớn hệ số phản xạ:
     $$|\Gamma| = \frac{|(60 - j30) - 50|}{|(60 - j30) + 50|} = \frac{|10 - j30|}{|110 - j30|} = \frac{\sqrt{10^2 + (-30)^2}}{\sqrt{110^2 + (-30)^2}} = \frac{\sqrt{1000}}{\sqrt{13000}} = \frac{1}{\sqrt{13}} \approx \mathbf{0.2774}$$
  3. $S_{11}$ và $RL$:
     $$S_{11} = 20\log_{10}(0.2774) \approx \mathbf{-11.14\text{ dB}} \qquad \Longrightarrow \qquad RL = \mathbf{+11.14\text{ dB}}$$
     *(Nhận xét: sâu hơn mốc vàng $-10\text{ dB}$ → đạt chuẩn công nghiệp!)*
  4. $VSWR$:
     $$VSWR = \frac{1 + 0.2774}{1 - 0.2774} = \frac{1.2774}{0.7226} \approx \mathbf{1.77}$$
  5. Chuỗi hiệu suất:
     - $e_r = 1 - |\Gamma|^2 = 1 - \frac{1}{13} = \frac{12}{13} \approx \mathbf{92.31\%}$.
     - $e_{cd} = \dfrac{R_{rad}}{R_{rad} + R_L} = \dfrac{50}{50 + 10} = \dfrac{5}{6} \approx \mathbf{83.33\%}$.
     - $e_0 = e_{cd} \cdot e_r = \frac{5}{6} \times \frac{12}{13} = \frac{10}{13} \approx \mathbf{76.92\%}$.

- **(b) Tách công suất (từ $P_0 = 2\text{ W}$):**
  - $P_{ref} = |\Gamma|^2 P_0 = \frac{1}{13} \times 2 \approx \mathbf{0.1538\text{ W}}$ (dội ngược về nguồn).
  - $P_{in} = P_0 - P_{ref} = 2 - 0.1538 = 1.8462\text{ W}$ (đi vào trong anten).
  - $P_L = (1 - e_{cd}) P_{in} = \frac{1}{6} \times 1.8462 \approx \mathbf{0.3077\text{ W}}$ (biến thành nhiệt).
  - $P_{rad} = e_{cd} P_{in} = \frac{5}{6} \times 1.8462 \approx \mathbf{1.5385\text{ W}}$ (sóng bức xạ thật).
  - **Kiểm tra bảo toàn:** $0.1538 + 0.3077 + 1.5385 = \mathbf{2.0000\text{ W}}$ ✓ *(Khớp tuyệt đối!)*

- **(c) Triệt tiêu phần ảo $-j30\ \Omega$ tại $f = 5\text{ GHz}$:**
  - Phần ảo mang dấu **`−j`** → anten đang có **tính DUNG**.
  - Muốn bù cho về $0$, phải mắc nối tiếp **1 CUỘN CẢM ($L$)** để tạo cảm kháng $+j30\ \Omega$:
    $$X_L = 2\pi f L = 30\ \Omega \implies L = \frac{30}{2\pi \times 5 \times 10^9} \approx 9.549 \times 10^{-10}\text{ H} \approx \mathbf{0.955\text{ nH}}$$
  *(Sau khi mắc thêm cuộn cảm $0.955\ \text{nH}$, trở kháng trở thành $60 + j0\ \Omega$ — hết hẳn phần ảo!)*

---

## 🗺️ BẢN ĐỒ TÓM TẮT 1 TRANG BẰNG HÌNH ẢNH TRONG ĐẦU

> **Trước khi rời Bài 01, hãy nhắm mắt lại và tự chiếu 4 bức tranh này trong đầu:**
> 1. **Bức tranh Cái xe & Cặp dây mở loe:** Xe chạy đều = DC (không sóng). Hai dây đẩy ngược nhau = cáp 50 Ω (triệt tiêu). Mở loe 2 nhánh = Dipole ($a \neq 0$, phễu chuyển 50 Ω → 377 Ω).
> 2. **Bức tranh 3 món đồ trong hộp anten:** **Bóng đèn** $R_{rad}$ (sóng có ích) + **Cục nóng** $R_L$ (dòng RF bị ép ra vỏ mỏng $\delta \propto 1/\sqrt{f}$ nên $R_{RF} \propto \sqrt{f}$) + **Lò xo** $jX_A$ (tới lui ở trường gần; `+j` cảm bù C, `-j` dung bù L).
> 3. **Bức tranh Ống nước & Mốc vàng `-10 dB`:** Cỡ lệch thì dội ngược. Nhớ thuộc lòng: **`-10 dB` = `RL +10 dB` = `|Γ| 0.316` = `VSWR 1.92` = 90% vào / 10% dội ngược**.
> 4. **Bức tranh 2 chốt thu phí & Cục điện trở 50 Ω:** $P_0 \xrightarrow{e_r} P_{in} \xrightarrow{e_{cd}} P_{rad}$. Đừng bao giờ tin mỗi $S_{11}$ — cục điện trở 50 Ω có $S_{11} = -40\text{ dB}$ nhưng phát ra đúng **0%** sóng!

---

## 6. 🩹 Góc Gỡ Rối & Băm Nhỏ (Sửa 4 lỗi Vòng 1 chuẩn Viettel 20 triệu)

> **Tại sao có mục này?** Ở bài kiểm tra Vòng 1, người học đã tính đúng cơ bản nhưng chỉ đạt **8.25/10** vì vướng 4 "bẫy tư duy tinh vi" cực kỳ hay xuất hiện trong phỏng vấn kỹ sư RF/Anten Viettel. Dưới đây là bản băm nhỏ từng bước siêu dễ hiểu kèm hình ảnh gỡ rối để bạn chốt chặt **10/10 không tì vết!**

![Gỡ rối Vòng 1: Ranh giới 50% Conjugate vs 100% e_r và Thước đo bước sóng lambda 0](./images/fix01_go_roi_50pt_va_kich_thuoc_dien.png)

---

### Nút thắt 1: Tại sao phối hợp liên hợp mất 50% trong $R_g$, mà phối hợp đường truyền lại nói $e_r = 100\%$?
*Đừng để hai con số **50%** và **100%** đánh nhau trong đầu!* Hãy băm nhỏ thành 3 bước theo nửa trái hình trên:

- **Bước 1 (Đứng TRONG máy phát nhìn ra):** Nguồn áp lý tưởng $V_g$ có nội trở $R_g$ (khi phối hợp cực đại $R_{tải} = R_g$) sinh ra tổng công suất:
  $$P_s = \frac{|V_g|^2}{4R_g}$$
  Một nửa (**50%**) bị đốt nóng ngay trong nội trở $R_g$ ($P_g = \frac{1}{2}P_s$). Chỉ còn đúng nửa kia thoát ra khỏi cửa nguồn!
- **Bước 2 (Định nghĩa công suất sóng tới khả dụng $P_0 = P_{av}$):** Lượng công suất thoát được qua cửa máy phát để đi vào đường truyền 50 Ω được đặt tên là **công suất khả dụng**:
  $$P_0 = P_{av} = \frac{|V_g|^2}{8R_g} = \frac{1}{2}P_s$$
- **Bước 3 (Đứng NGOÀI đầu cáp 50 Ω — mặt chuẩn VNA):** Từ lúc này trở đi, kỹ sư RF **coi $P_0$ là 100% vốn liếng sóng tới**. Khi $Z_A = 50\ \Omega \Rightarrow \Gamma = 0 \Rightarrow e_r = 1 - |\Gamma|^2 = 100\%$, nghĩa là **100% của $P_0$** chui vào anten (chứ không phải 100% của $P_s$!).

> **Câu chốt phỏng vấn:** *"Hai con số KHÔNG hề mâu thuẫn vì dùng hai mốc tham chiếu khác nhau: $50\%$ tính trên tổng công suất nguồn $P_s$ (gồm cả phần nóng trong $R_g$), còn $e_r = 100\%$ tính trên công suất sóng tới khả dụng $P_0 = P_{av} = \frac{1}{2}P_s$ tại mặt chuẩn đầu cáp."*

---

### Nút thắt 2: Phản biện anten mini phải rút "Thước đo bước sóng $\lambda_0$" + Giới hạn Chu!
Nhìn nửa phải hình trên — **nguyên tắc vàng của kỹ sư RF trưởng thành:** hễ ai khoe kích thước anten (tính bằng mm), việc ĐẦU TIÊN trong 3 giây là đổi nó ra **bước sóng $\lambda_0$**!

- **Bước 1 — Tính bước sóng chân không:**
  $$\lambda_0 = \frac{c}{f} \qquad (\text{với } c = 3 \times 10^8\ \text{m/s})$$
  *Ví dụ tại $2.4\text{ GHz}$:* $\lambda_0 = \dfrac{3\times 10^8}{2.4\times 10^9} = 0.125\text{ m} = \mathbf{125\text{ mm}}$ ($\lambda_0/2 = 62.5\text{ mm}$, $\lambda_0/4 = 31.25\text{ mm}$).
- **Bước 2 — Quy đổi kích thước anten ra $\lambda_0$ & tính $ka$:**
  Với anten mini $10\times 10\text{ mm}$ ở $2.4\text{ GHz}$: chiều dài chỉ bằng $10/125 = \mathbf{0.08\lambda_0} \ll \lambda_0/4$! Bán kính khối cầu bao quanh $a \approx 5\text{–}7.07\text{ mm} \implies ka = \frac{2\pi a}{\lambda_0} \approx \mathbf{0.25\text{–}0.36 < 1}$ (vùng **anten nhỏ điện — Electrically Small Antenna**).
- **Bước 3 — Đối chiếu Giới hạn Chu (*Chu Limit*) & vạch mặt 2 nghi phạm:**
  - Theo giới hạn vật lý Chu, anten càng nhỏ điện ($ka < 1$) thì hệ số phẩm chất $Q$ tối thiểu càng cao → **BẮT BUỘC băng thông tương đối ($FBW = \frac{\Delta f}{f_0}$) phải RẤT HẸP**!
  - Nếu đo được băng thông rộng bất thường (ví dụ $FBW = \frac{400}{2400} = 16.7\%$), còi báo động đỏ reo ngay vì **2 nghi phạm thực tế**:
    1. **Tổn hao cực lớn** ($R_L$ quá cao trên đế FR-4 / đồng mảnh → $Q$ giảm ảo, biến thành cục điện trở 50 Ω làm $S_{11}$ đẹp giả!).
    2. **Dòng rò vỏ cáp đồng trục VNA đang bức xạ thay anten** (chưa gắn choke/balun khử dòng mode chung, nên chính sợi cáp dài đóng vai anten băng rộng!).

---

### Nút thắt 3: Không bao giờ quên kiểm tra điều kiện $b \gg \delta$ của Skin Depth!
Nhiều bạn nhớ vẹt $R_{RF} \propto \sqrt{f}$, nhưng khi bị hỏi xoáy *"dây siêu mảnh thì sao?"* lại tắt điện! Hãy thuộc bảng tra nhanh độ sâu thâm nhập $\delta$ của **đồng** ($\sigma = 5.8 \times 10^7\ \text{S/m}$):

| Tần số $f$ | $1\text{ MHz}$ | $100\text{ MHz}$ | $1\text{ GHz}$ | $2.4\text{ GHz}$ | $10\text{ GHz}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$\delta$ của đồng** | $66.1\ \mu\text{m}$ | **$6.61\ \mu\text{m}$** | $2.09\ \mu\text{m}$ | $1.35\ \mu\text{m}$ | **$0.66\ \mu\text{m}$** |

- **Bước kiểm tra bắt buộc trước khi dùng $R_{RF} \propto \sqrt{f}$:** So sánh bán kính dây $b$ với $\delta$ ở **cả tần thấp lẫn tần cao**!
  - Nếu **$b \gg \delta$** (ví dụ $b = 0.5\text{ mm} = 500\ \mu\text{m} \gg 6.61\ \mu\text{m}$ và $\gg 0.66\ \mu\text{m}$): Dòng bị ép sát lớp vỏ mỏng ở cả hai tần số → công thức $R_{RF} = \frac{L}{2\pi b \sigma \delta} \propto \sqrt{f}$ **ĐÚNG CHUẨN** ($f$ tăng 100× ⇒ $R_{RF}$ tăng 10×).
  - Nếu dây **siêu mảnh ($b \lesssim \delta$)** ở tần thấp (ví dụ $b = 2\ \mu\text{m} < \delta_{100\text{ MHz}} = 6.61\ \mu\text{m}$): Tại 100 MHz dòng vẫn chảy **gần đầy cả tiết diện lõi** (xấp xỉ $R_{DC}$ chứ chưa bị dạt vỏ mạnh!), sang 10 GHz ($\delta = 0.66\ \mu\text{m} < b$) mới bắt đầu xuất hiện hiệu ứng bề mặt rõ rệt → **tỷ lệ tăng $R_{RF}$ sẽ NHỎ HƠN 10 lần**, quy luật $\sqrt{f}$ thuần túy **KHÔNG còn đúng nữa**!

---

### Nút thắt 4: Tính xong linh kiện bù $C/L$ PHẢI kiểm tra lại $S_{11,\text{mới}}$ và $P_{rad,\text{mới}}$!
Kỹ sư thật không dừng ở "tính ra pF/nH là xong" — phải chứng minh **lợi ích cụ thể (cải thiện bao nhiêu dB và bao nhiêu W sóng phát thêm!)**.

**Ví dụ nối tiếp ngay từ Ví dụ 3 ở trên ($f = 5\text{ GHz}$, $Z_A = 60 - j30\ \Omega$, $R_L = 10\ \Omega$, $R_{rad} = 50\ \Omega$, $P_0 = 2\text{ W}$):**
- **Trước khi bù:** $S_{11,\text{cũ}} = -11.14\text{ dB}$, $e_{r,\text{cũ}} = 92.31\%$, $P_{rad,\text{cũ}} = 1.5385\text{ W}$.
- **Mắc nối tiếp cuộn cảm lý tưởng $L = 0.955\text{ nH}$** (tạo $+j30\ \Omega$ triệt tiêu $-j30\ \Omega$):
  1. Trở kháng mới: $Z_{A,\text{mới}} = 60 + j0\ \Omega$.
  2. Hệ số phản xạ mới: $|\Gamma_{\text{mới}}| = \dfrac{|60 - 50|}{|60 + 50|} = \dfrac{10}{110} \approx \mathbf{0.0909}$.
  3. **$S_{11,\text{mới}}$:** $20\log_{10}(0.0909) \approx \mathbf{-20.83\text{ dB}}$ → **cải thiện sâu thêm $9.69\text{ dB}$!**
  4. Hiệu suất phối hợp mới: $e_{r,\text{mới}} = 1 - (0.0909)^2 \approx \mathbf{99.17\%}$.
  5. Hiệu suất bức xạ $e_{cd}$: **KHÔNG đổi** $= \dfrac{50}{50 + 10} = 83.33\%$ (vì cuộn cảm lý tưởng không tổn hao, không làm đổi $R_{rad}, R_L$).
  6. Hiệu suất tổng & Công suất bức xạ mới:
     $$e_{0,\text{mới}} = 99.17\% \times 83.33\% = \mathbf{82.64\%} \implies P_{rad,\text{mới}} = 0.8264 \times 2 \approx \mathbf{1.6529\text{ W}}$$
     *(Tăng thêm **+0.1144 W** sóng thật bay ra không gian mà chẳng tốn thêm 1 giọt pin máy phát!)*

---

### 🧩 Bài tập mồi siêu ngắn (tự nhẩm trước khi vào Đề Vòng 2)
1. *(Dễ)* Tại $f = 3\text{ GHz}$, $\lambda_0$ bằng bao nhiêu mm? Một anten $12\times 12\text{ mm}$ chiếm bao nhiêu phần $\lambda_0$?
2. *(Trung bình)* Một anten có $Z_A = 50 + j50\ \Omega$ (hệ $50\ \Omega$). Trước khi bù, $|S_{11}|$ khá xấu. Nếu bạn nối tiếp **1 tụ điện lý tưởng** triệt tiêu đúng $+j50\ \Omega$, trở kháng mới bằng bao nhiêu và $S_{11,\text{mới}}$ về lý thuyết đạt bao nhiêu dB?
3. *(Khó hơn)* Máy phát có tổng công suất nguồn $P_s = 10\text{ W}$ khi phối hợp cực đại. Hỏi công suất sóng tới khả dụng $P_0 = P_{av}$ thoát ra đầu cáp là bao nhiêu W? Nếu đầu cáp nối anten có $S_{11} = -10\text{ dB}$, công suất chui vào anten $P_{in}$ là bao nhiêu W?

---

*👉 Bước tiếp theo: Mở đề **[Bai_01_DeKiemTra.md](./Bai_01_DeKiemTra.md)** (Vòng 1) hoặc **[Bai_01_DeKiemTra_Vong2.md](./Bai_01_DeKiemTra_Vong2.md)** (Vòng 2 sát hạch chuẩn Viettel 20 triệu) để tự kiểm tra. Xem lịch sử chấm & sửa lỗi tại **[Bai_01_NhatKy_DayVaSuaLoi.md](./Bai_01_NhatKy_DayVaSuaLoi.md)**.*

