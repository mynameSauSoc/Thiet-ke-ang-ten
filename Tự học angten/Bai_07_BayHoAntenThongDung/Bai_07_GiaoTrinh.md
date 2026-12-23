# 📘 BÀI 07: GIẢI PHẪU TOÀN BỘ 7 HỌ ANTEN THÔNG DỤNG & TỰ THIẾT KẾ BẰNG CÔNG THỨC
### *(Microstrip Patch • Helical • Yagi-Uda • Horn • Parabol • PCB IFA • Anten Bù Liang 2015)*

> **Nguồn chuẩn:** Slide học phần **ET3280 — Chương 5: Một số anten thông dụng** (67 trang, ĐHBKHN) · `Báo cáo Horn Antenna_Mẫu.pdf` (soi trực tiếp 2 lỗi toán trang 16!) · `Liang_2015_DualBand_CP_Complementary_NOTE.md` (IEEE AWPL 2015 của chính học viên).
> **Mục tiêu sau bài này:**
> 1. Nhìn bất kỳ dự án RF/IoT/5G/Vệ tinh nào trong **10 giây** biết chọn đúng **họ anten**.
> 2. Tự tính tay được toàn bộ kích thước **Microstrip Patch** (kể cả **Inset-feed 50 Ω**), **Helical Axial-mode**, và **chảo Parabol** — không còn đoán mò khi nhập số vào HFSS/CST!
> 3. Giải thích trơn tru trước hội đồng phỏng vấn kỹ sư RF Viettel (20 triệu): hiệu ứng rìa *Fringing*, vì sao tăng độ dày đế $h$ có trade-off, vì sao PCB IFA tự phối hợp $50\ \Omega$, cơ chế Yagi-Uda, và bắt lỗi toán trong báo cáo kỹ thuật.

---

## 🎯 MỞ ĐẦU: QUY TRÌNH 9 BƯỚC THIẾT KẾ MỘT ANTEN THỰC CHIẾN *(Slide Ch.5 tr.2)*

Trước khi lao vào công thức, mọi kỹ sư RF chuyên nghiệp đều đi đúng **9 bước chuẩn** (đừng nhảy cóc vào vẽ HFSS ngay kẻo sửa nát máy!):

| Bước | Tên tiếng Anh *(Slide Ch.5 tr.2)* | Nghĩa thực chiến dễ nhớ |
|---:|---|---|
| **1** | Understanding Antenna Requirements | Chốt bài toán: tần số $f_0$, băng thông $BW$, Gain, phân cực (LP/CP), kích thước vỏ, giá tiền. |
| **2** | Choosing the Basic Antenna Type | Mở **Bản đồ Gia phả 7 Họ Anten** bên dưới để chọn đúng "giống loài". |
| **3** | Approximate Calculating Antenna Parameters | **Tính tay bằng công thức** (trọng tâm Bài 07!) để ra kích thước khởi đầu. |
| **4** | Modeling in Simulators (HFSS, CST, FEKO…) | Dựng 3D, gán vật liệu, Port, AirBox rồi chạy mô phỏng kiểm chứng. |
| **5** | Applying Techniques to Improve Performance | Thêm "tuyệt chiêu": Inset-feed, cắt vát góc CP, khe chữ U, mấu $W_1/L_2$… |
| **6** | Parametric Studies | Quét từng kích thước xem đại lượng nào nhạy tần số, đại lượng nào nhạy AR. |
| **7** | Optimization | Tinh chỉnh về đúng mục tiêu ($S_{11} \le -10\text{ dB}$, $AR \le 3\text{ dB}$, Gain đạt yêu cầu). |
| **8** | Fabrication and Measurement | Gia công PCB/cơ khí, đo VNA & buồng câm anechoic. |
| **9** | Integrating with Other Components, Tuning | Lắp vào vỏ nhựa/kim loại thật, tinh chỉnh tụ/cuộn matching lần cuối. |

---

## 🗺️ PHẦN 1: BẢN ĐỒ GIA PHẢ 7 HỌ ANTEN — CHỌN ĐÚNG TRONG 10 GIÂY

![Bản đồ gia phả 7 họ anten thông dụng](images/fig01_ban_do_gia_pha_7_ho_anten.png)

### 1.1. Hình dung đời thường *(cho người bắt đầu từ số 0)*
Chọn anten giống hệt chọn **phương tiện đi lại**:
- Đi trong hẻm nhỏ, siêu rẻ → xe đạp điện (**PCB IFA / Khe bù**).
- Gắn phẳng lên nóc xe hơi, đẹp, gọn → ván trượt gắn động cơ (**Microstrip Patch**).
- Chiếu sáng đều quanh phòng → bóng đèn tròn (**Dipole / Monopole**); soi thẳng một tia tròn xoắn → đèn pin ống kính (**Helical Axial-mode**).
- Chỉ thẳng một hướng, rẻ tiền → ống nhòm ghép nhiều thấu kính (**Yagi-Uda**); xem được mọi khoảng cách gần–xa → ống kính zoom siêu rộng (**Log-Periodic / LPDA**).
- Loa phóng thanh công suất khủng, chuẩn xác từng dB → loa đồng sân vận động (**Horn**).
- Gom ánh sáng sao từ cách hàng nghìn km → kính thiên văn gương cầu (**Parabol / Cassegrain**).
- Cả một dàn đèn pha sân khấu quét tia tự động không cần quay đầu → **Anten Mảng & MIMO** *(đã học ở Bài 06)*.

### 1.2. Bảng tra cứu nhanh 7 Họ Anten *(Bám sát ET3280 Ch.5)*

| Họ | Tên gọi & đại diện chính | Gain điển hình | Băng thông đặc trưng | Ưu điểm vàng | Nhược điểm chính | Ứng dụng thực tế |
|---:|---|---|---|---|---|---|
| **1** | **Anten dây** *(Dipole, Monopole, Loop, Helical)* | Dipole: `2.15 dBi`<br>Helical: `8–15 dBic` | Dipole: `5–15%`<br>Helical Axial: `1.78:1` | Cấu trúc đơn giản, rẻ, dễ chế tạo; Helical phát CP tự nhiên | Dipole khó gắn phẳng; Helical UHF hơi dài | Bộ đàm, Wi-Fi rời, GPS, liên lạc vệ tinh UHF (Helical) |
| **2** | **Mạch in** *(Microstrip Patch, Stacked Patch)* | `5–8 dBi` *(1 phần tử)* | Hẹp `2–5%`<br>*(nâng cấp U-slot/đế dày: 10–25%)* | Siêu mỏng, nhẹ, in thẳng trên PCB, dễ ghép mảng | **Băng hẹp**, hiệu suất giảm nếu FR-4 lỗ tổn hao cao, công suất vừa | Mảng 5G, radar ô tô 77 GHz, GPS gốm, RFID |
| **3** | **Khe / Bù & PCB IFA** *(Slot, Liang 2015, Inverted-F)* | `1–4.5 dBi / dBic` | IFA: `5–12%`<br>Bù/Khe: `8–48%` | Siêu gọn, **in thẳng lên góc bo IoT**, giá gần như `0 đ`; tự phối hợp `50 Ω` | Gain thấp, nhạy với vỏ kim loại và đồng đổ nhầm vào Keep-Out | ESP32, Wi-Fi/BLE 2.4 GHz, WLAN băng kép CP |
| **4** | **Sóng chạy / Định hướng** *(Yagi-Uda, LPDA)* | Yagi: `7–15 dBi`<br>LPDA: `6–11 dBi` | Yagi: `5–15%`<br>LPDA: **`5:1–10:1`** | Định hướng tốt, nhẹ, giá rẻ; LPDA băng siêu rộng | Cồng kềnh về chiều dài boom, khó giấu trong vỏ nhỏ | TV UHF/VHF, UAV tầm xa, đo kiểm EMC băng rộng |
| **5** | **Khẩu độ & Băng cực rộng** *(Pyramidal/Conical Horn, Vivaldi)* | Horn: `10–25 dBi`<br>Vivaldi: `5–12 dBi` | Horn: `1.5:1–20:1`<br>Vivaldi: UWB rất rộng | **Chịu công suất lớn**, gain rất ổn định, độ tinh khiết phân cực cao | Nặng, cồng kềnh ở tần thấp (< 1 GHz) | **Standard Gain Horn** phòng câm, feed chảo parabol, radar, UWB |
| **6** | **Phản xạ & Thấu kính** *(Parabol, Cassegrain, Reflectarray)* | **`30–70 dBi`** *(búp kim cực hẹp)* | Rộng *(phụ thuộc feed horn)* | Gain vô địch thiên hạ cho đường truyền siêu xa | Rất to nặng, phải căn chỉnh cơ khí chuẩn từng độ | Vệ tinh Ku/Ka-band, vi ba trục, thiên văn vô tuyến |
| **7** | **Anten Mảng & MIMO** *(Phased Array, Massive MIMO — Bài 06)* | `15–40+ dBi` | Tùy phần tử & mạch pha | Quét búp điện tử siêu nhanh, không cần motor quay | Phức tạp, đắt, tốn công suất/IC dịch pha | Trạm gốc 5G Viettel 64T64R, radar AESA, Starlink |

> **Phân loại phụ theo kích thước điện *(Slide Ch.5 tr.4)*:** Kỹ sư còn chia anten theo tích $ka$ ($k = 2\pi/\lambda$, $a$ là bán kính cầu nhỏ nhất bao trọn anten):
> - *Anten nhỏ điện (Electrically Small Antenna):* $ka < 1$ (như PCB IFA mini, anten chìa khóa ô tô — luôn chịu giới hạn Chu–Harrington về băng thông và hiệu suất!).
> - *Anten cộng hưởng (Resonant):* cỡ $\lambda/4$ đến $\lambda/2$ (Dipole, Patch).
> - *Anten băng rộng (Broadband):* LPDA, Spiral, Vivaldi.
> - *Anten khẩu độ (Aperture):* Horn, Parabol, Slot array.

---

## 🧩 PHẦN 2: GIẢI PHẪU & TỰ THIẾT KẾ ANTEN MẠCH IN (MICROSTRIP PATCH)

![Giải phẫu Microstrip Patch, hiệu ứng rìa và 3 kỹ thuật nâng cấp](images/fig02_giai_phau_microstrip_patch_va_fringing.png)

### 2.1. Tầng 1 — Hình dung đời thường *(cho người từ số 0)*
Hãy tưởng tượng tấm đồng Patch nằm phía trên mặt phẳng đất giống như **cái bánh mì kẹp**:
- Lát trên: miếng đồng mỏng hình chữ nhật ($W \times L$).
- Phần nhân ở giữa: tấm nhựa cách điện (**đế điện môi**, dày $h$, hằng số điện môi $\varepsilon_r$).
- Lát dưới: mặt đồng rộng (**Ground Plane / GND**).

**Tại sao nó phát được sóng?**
Điện áp dao động giữa miếng đồng trên và mặt đất dưới giống như **lò xo nhún**. Hai mép trái–phải của miếng đồng để hở nên điện trường **phình tràn ra ngoài không khí** giống hai khe sáng phát ra ánh đèn (**Hiệu ứng rìa — Fringing Effect**). Chính hai khe rìa đó đẩy sóng điện từ bay thẳng lên trời!

**Tại sao phải có $\Delta L$ và $\varepsilon_{reff}$?**
- Vì điện trường ở mép **phình ra ngoài** một đoạn nên về mặt điện học, miếng đồng **trông dài hơn** kích thước thật ở **cả hai đầu**:
  $$L_{\text{eff}} = L + 2\Delta L$$
  Giống như bạn đứng đo chiều dài một sợi dây nóng hổi mà không dám cắt sát mép, phải **cộng trừ hao 2 đầu** nên khi đặt gia công PCB, ta phải **cắt ngắn lại** $2\Delta L$ để lúc phát sóng nó vừa khít $\lambda_{\text{eff}}/2$!
- Còn đường sức điện rìa đi **nửa trong nhựa ($\varepsilon_r$)**, **nửa ngoài không khí ($1$)**, nên sóng cảm nhận một hằng số điện môi "pha trộn" ở giữa hai số đó:
  $$1 < \varepsilon_{reff} < \varepsilon_r$$

### 2.2. Tầng 2 — 4 Bước Vàng Công thức chuẩn đại học *(Slide Ch.5 tr.37–38)*

**Đầu vào đã biết:** tần số cộng hưởng $f_r$, hằng số điện môi đế $\varepsilon_r$, độ dày đế $h$. *(Thường lấy $c = 3\times 10^8\ \text{m/s} = 3\times 10^{11}\ \text{mm/s}$.)*

- **Bước 1 — Bề rộng $W$** *(ảnh hưởng chính đến trở kháng & hiệu suất bức xạ; không cực kỳ nhạy tần số nhưng bắt buộc phải tính trước để sang bước 2)*:
  $$W = \frac{c}{2 f_r}\sqrt{\frac{2}{\varepsilon_r + 1}}$$
- **Bước 2 — Hằng số điện môi hiệu dụng $\varepsilon_{reff}$** *(công thức tĩnh xấp xỉ cho $W/h > 1$)*:
  $$\varepsilon_{reff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + 12\frac{h}{W}\right)^{-1/2}$$
  > **Kiểm tra nhanh tự cứu mình:** Bấm xong luôn tự hỏi: *"Số $\varepsilon_{reff}$ có nằm giữa $1$ và $\varepsilon_r$ không?"* Nếu lớn hơn $\varepsilon_r$ hoặc nhỏ hơn $1$ $\Rightarrow$ **chắc chắn bấm sai ngoặc hoặc quên dấu trừ ở mũ $-1/2$!**
- **Bước 3 — Độ kéo dài rìa mỗi mép $\Delta L$**:
  $$\frac{\Delta L}{h} = 0.412\,\frac{(\varepsilon_{reff} + 0.3)\left(\dfrac{W}{h} + 0.264\right)}{(\varepsilon_{reff} - 0.258)\left(\dfrac{W}{h} + 0.8\right)} \quad \Longrightarrow \quad \Delta L = h \times \left(\frac{\Delta L}{h}\right)$$
- **Bước 4 — Chiều dài vật lý $L$** *(quyết định **trực tiếp** tần số cộng hưởng $f_r$!)*:
  $$L = \frac{c}{2 f_r \sqrt{\varepsilon_{reff}}} - 2\Delta L = \frac{\lambda_{\text{eff}}}{2} - 2\Delta L$$

| Ký hiệu | Ý nghĩa | Đơn vị chuẩn SI *(hoặc mẹo mm)* |
|---|---|---|
| $c$ | Vận tốc ánh sáng chân không | $3\times 10^8\ \text{m/s}$ *(mẹo: $3\times 10^{11}\ \text{mm/s}$)* |
| $f_r$ | Tần số cộng hưởng mong muốn | $\text{Hz}$ *(bắt buộc đổi GHz $\to \times 10^9\ \text{Hz}$!)* |
| $\varepsilon_r$ | Hằng số điện môi tương đối của đế | Không thứ nguyên *(FR-4 $\approx 4.4$, RO4003 $\approx 3.38$)* |
| $h$ | Độ dày tấm đế điện môi | $\text{m}$ *(hoặc $\text{mm}$ nếu dùng $c = 3\times 10^{11}\ \text{mm/s}$)* |
| $W, L, \Delta L$ | Bề rộng, chiều dài vật lý, độ kéo dài rìa mỗi bên | Cùng đơn vị với $h$ |

> **⚠️ Giới hạn áp dụng & Cảnh báo bẫy:**
> - Công thức trên giả thiết **đế mỏng** ($h \ll \lambda_0$, thường $h \le 0.05\lambda_0$), **$W/h > 1$**, và **mặt đất vô hạn**. Khi đưa vào HFSS/CST với đế hữu hạn, tần số thật thường lệch nhẹ $1\text{–}3\%$ $\Rightarrow$ luôn cần bước 6 (Parametric) tinh chỉnh lại $L$!
> - **Bẫy đơn vị số 1:** Quên đổi `h` từ mm sang m khi dùng `c = 3e8 m/s`, hoặc quên `2 * ΔL` (chỉ trừ 1 lần `ΔL` là lệch tần số ngay!).
> - **Bẫy đơn vị số 2:** Nhầm $\cos^2$ trong Inset-feed — hàm $\cos$ dùng **radian** ($\pi y_0/L$), đừng để máy tính ở chế độ Degree (DEG)!

### 2.3. Ba "Tuyệt chiêu" nâng cấp Patch kinh điển *(Hình 2 C–D–E)*

1. **Inset-feed (Xẻ rãnh cấp nguồn) — Tự hạ $200\text{–}300\ \Omega \to 50\ \Omega$:**
   - Mép ngoài của patch có điện áp cực đại, dòng cực tiểu $\Rightarrow R_{in}(0) \approx 200\text{–}300\ \Omega$ (cắm thẳng dây $50\ \Omega$ vào sẽ phản xạ dội ngược mạnh!).
   - Chính giữa patch ($y_0 = L/2$) có điện áp $= 0 \Rightarrow R_{in} = 0\ \Omega$.
   - Vì vậy chỉ cần **xẻ rãnh chọc đường dây sâu vào trong một đoạn $y_0$**, trở kháng giảm mượt theo quy luật $\cos^2$:
     $$R_{in}(y_0) = R_{in}(0)\cos^2\!\left(\frac{\pi y_0}{L}\right) \quad \Longrightarrow \quad y_0 = \frac{L}{\pi}\arccos\!\left(\sqrt{\frac{R_{\text{đích}}}{R_{in}(0)}}\right)$$
     *(Ghi nhớ: nếu $R_{in}(0) = 200\ \Omega$ và muốn $50\ \Omega$, thì $\sqrt{50/200} = 1/2$, $\arccos(1/2) = \pi/3$, nên **$y_0 = L/3$**! Kiểm tra bằng hình 2C cực trực quan!)*

2. **Cắt vát 2 góc đối diện (Truncated Corners) — Tạo phân cực tròn (CP):**
   - Biến hình vuông thành hình có 2 đường chéo dài hơi khác nhau $\Rightarrow$ tách làm 2 mode vuông góc $E_1, E_2$ lệch pha đúng $\pm 90^\circ$ và biên độ bằng nhau tại $f_r \Rightarrow$ phát **CP** mà chỉ cần 1 nguồn feed!
   - Đổi cặp góc cắt (chéo chính $\leftrightarrow$ chéo phụ) là đảo ngay RHCP $\leftrightarrow$ LHCP. *Nhược điểm:* băng thông $AR \le 3\text{ dB}$ rất hẹp ($\sim 1\text{–}2\%$).

3. **Mở rộng băng thông Patch (từ $2\text{–}5\%$ lên $> 8\text{–}25\%$):**
   - **Biện pháp 1 (Vật lý đế):** **Tăng độ dày đế $h$** (tăng thể tích cộng hưởng, giảm hệ số phẩm chất $Q$).
   - **Biện pháp 2 (Vật lý đế):** **Giảm $\varepsilon_r$** (chuyển từ FR-4 $\varepsilon_r=4.4$ sang Rogers $\varepsilon_r=2.2\text{–}3.55$ hoặc **đệm không khí/foam** $\varepsilon_r \approx 1$).
   - **Biện pháp 3 (Cấu trúc đồng):** **Khoét khe chữ U (U-slot)**, khoét khe chữ E/H, hoặc **xếp chồng 2 tầng patch (Stacked Patch / Parasitic Patch)** để tạo thêm cộng hưởng phụ ghép sát $f_r$, gộp 2 hố $S_{11}$ thành băng rộng!
   - **Biện pháp 4 (Kỹ thuật tiếp điện):** Tiếp điện ghép khe (Aperture-coupled) hoặc thêm đoạn matching bù điện cảm của probe feed dài.
   - **⚠️ Trade-off BẮT BUỘC nhớ khi tăng $h$ quá lớn ($h > 0.05\lambda_0\text{–}0.1\lambda_0$):**
     1. Kích thích mạnh **sóng bề mặt (surface wave)** lan dọc theo đế $\Rightarrow$ **giảm hiệu suất bức xạ**, méo giản đồ bức xạ (tăng bức xạ ngang & mép đế).
     2. Chiều dài chân cấp nguồn (probe/via) dài hơn $\Rightarrow$ sinh **điện cảm ký sinh lớn ($+j\omega L$)** khiến rất khó phối hợp trở kháng $50\ \Omega$.
     3. Kích thước & trọng lượng PCB tăng, chi phí vật liệu RF cao tần đắt hơn!

### 2.4. Tầng 3 — Ví dụ mẫu 1 *(Kiểm chứng Python — tách biệt số liệu với đề kiểm tra!)*
> **Đề bài VD1:** Thiết kế một anten Microstrip Patch chữ nhật hoạt động tại **$f_r = 2.45\ \text{GHz}$** trên đế **FR-4** ($\varepsilon_r = 4.4$, $h = 1.6\ \text{mm}$). Biết trở kháng mép $R_{in}(0) = 240\ \Omega$, tính độ sâu xẻ rãnh **Inset-feed $y_0$** để phối hợp về **$50\ \Omega$**.

**Giải chi tiết từng dòng** *(dùng $c = 3\times 10^{11}\ \text{mm/s}$, $f_r = 2.45\times 10^9\ \text{Hz}$)*:

- **Bước 1 — Bề rộng $W$:**
  $$W = \frac{3\times 10^{11}}{2 \times 2.45\times 10^9}\sqrt{\frac{2}{4.4 + 1}} = 61.2245 \times \sqrt{0.37037} = 61.2245 \times 0.60858 = \mathbf{37.26\ \text{mm}}$$
- **Bước 2 — Hằng số điện môi hiệu dụng $\varepsilon_{reff}$:**
  $$\frac{h}{W} = \frac{1.6}{37.2600} = 0.04294 \implies \left(1 + 12\times 0.04294\right)^{-1/2} = (1.5153)^{-1/2} = 0.81236$$
  $$\varepsilon_{reff} = \frac{4.4 + 1}{2} + \frac{4.4 - 1}{2}\times 0.81236 = 2.7 + 1.7 \times 0.81236 = \mathbf{4.0810}$$
  *(Kiểm tra hợp lý: $1 < 4.0810 < 4.4$ — CHUẨN!)*
- **Bước 3 — Độ kéo dài rìa $\Delta L$:**
  $$\frac{W}{h} = \frac{37.2600}{1.6} = 23.2875$$
  $$\Delta L = 0.412 \times 1.6 \times \frac{(4.0810 + 0.3)(23.2875 + 0.264)}{(4.0810 - 0.258)(23.2875 + 0.8)} = 0.6592 \times \frac{4.3810 \times 23.5515}{3.8230 \times 24.0875} = \mathbf{0.7386\ \text{mm}}$$
- **Bước 4 — Chiều dài vật lý $L$:**
  $$L_{\text{eff}} = \frac{3\times 10^{11}}{2 \times 2.45\times 10^9 \times \sqrt{4.0810}} = \frac{61.2245}{2.02015} = 30.3069\ \text{mm}$$
  $$L = L_{\text{eff}} - 2\Delta L = 30.3069 - 2\times 0.7386 = \mathbf{28.83\ \text{mm}}$$
- **Bước 5 — Độ sâu xẻ rãnh Inset-feed $y_0$** *(chế độ **Radian**!)*:
  $$y_0 = \frac{L}{\pi}\arccos\!\left(\sqrt{\frac{50}{240}}\right) = \frac{28.8296}{\pi}\arccos(0.45644) = \frac{28.8296}{3.14159}\times 1.09680 = \mathbf{10.07\ \text{mm}}$$

> **Kết luận thực tế:** Trên bo FR-4 1.6 mm @ 2.45 GHz, miếng patch có cỡ khoảng **$37.3 \times 28.8\ \text{mm}$**, xẻ rãnh sâu **$10.1\ \text{mm}$**. Nhìn là biết tại sao board ESP32 nhỏ xíu không bao giờ gắn Patch mà phải chuyển sang **PCB IFA**!

---

## 🌀 PHẦN 3: GIẢI PHẪU HELICAL, YAGI-UDA, HORN (VẠCH 2 LỖI BÁO CÁO MẪU!) & PARABOL

![Giải phẫu Helical, Yagi-Uda, Horn và Parabol](images/fig03_helical_yagi_horn_parabol.png)

### 3.1. Anten Xoắn Lò Xo (Helical) — *Slide Ch.5 tr.17–22*

**Hình dung đời thường:** Cuộn một sợi dây đồng thành cái **lò xo** đặt trên tấm mâm nhôm phẳng (mặt đất). Nó có **2 chế độ hoạt động** hoàn toàn khác nhau:
- **Normal mode** ($D \ll \lambda, L \ll \lambda$ — lò xo tí hon): bức xạ **vuông góc với trục** giống dipole ngắn $\Rightarrow$ hiệu suất thấp, băng hẹp (hay gặp ở anten cao su bộ đàm mini).
- **Axial mode** (lò xo đúng cỡ bước sóng — **chế độ quan trọng nhất!**): sóng chạy dọc theo vòng xoắn nên tự **phát phân cực tròn (CP) dọc thẳng theo trục lò xo** (búp *endfire*)! Cực hợp liên lạc vệ tinh UHF/VHF vì vệ tinh bay quay tròn không sợ lệch phân cực!

**Điều kiện hoạt động Axial mode *(Slide Ch.5 tr.21–22)*:**
$$\frac{3}{4}\lambda \le C \le \frac{4}{3}\lambda \quad \left(\text{cho dải băng } BW = \frac{f_U}{f_L} = \frac{4/3}{3/4} = \frac{16}{9} \approx \mathbf{1.78}\right), \qquad 12^\circ < \alpha < 15^\circ, \qquad n > 3$$
trong đó: $C = \pi D_{\text{vòng}}$ là chu vi 1 vòng xoắn, $S$ là khoảng cách giữa 2 vòng liên tiếp, $\alpha = \arctan(S/C)$ là góc nghiêng bước xoắn, $n$ là số vòng, và tổng chiều dài ống xoắn là $L_{\text{ống}} = nS$.

**4 Công thức thiết kế nhanh Axial mode *(Slide Ch.5 tr.22)*:**
$$HPBW \approx \frac{65^\circ}{(C/\lambda)\sqrt{n(S/\lambda)}}, \qquad D \approx 6.2\left(\frac{C}{\lambda}\right)^2 n\left(\frac{S}{\lambda}\right), \qquad AR = \frac{2n+1}{2n}, \qquad R_A \approx 140\left(\frac{C}{\lambda}\right)\ [\Omega]$$
*(Ngoài ra công thức $BWFN \approx \frac{115^\circ}{(C/\lambda)\sqrt{n(S/\lambda)}}$ dùng khi cần độ rộng búp giữa 2 điểm không đầu tiên.)*

> **Lưu ý vàng đổi dB:**
> - **Hệ số định hướng $D$ (tỷ số công suất):** $D_{\text{dBi}} = 10\log_{10}(D)$
> - **Tỷ số trục $AR$ (tỷ số biên độ điện trường!):** $AR_{\text{dB}} = \mathbf{20}\log_{10}(AR)$ — *rất nhiều bạn bấm nhầm $10\log_{10}$ là sai ngay!* (Chuẩn phân cực tròn tốt: **$AR \le 3\ \text{dB}$** tương ứng $AR_{\text{lần}} \le 1.4125$).

#### ✅ Ví dụ mẫu 2 *(Kiểm chứng Python)*
> **Đề bài VD2:** Thiết kế Helical **Axial mode** tại **$f = 2.4\ \text{GHz}$** với $C = \lambda$, $S = 0.23\lambda$, $n = 8$ vòng. Kiểm tra góc nghiêng $\alpha$ và tính đầy đủ kích thước + chỉ số.

- **Bước sóng:** $\lambda = \dfrac{3\times 10^8}{2.4\times 10^9} = 0.125\ \text{m} = \mathbf{125.00\ \text{mm}}$.
- **Kích thước cơ khí:**
  - $C = \lambda = 125.00\ \text{mm} \implies D_{\text{vòng}} = \dfrac{C}{\pi} = \mathbf{39.79\ \text{mm}}$.
  - $S = 0.23\times 125 = \mathbf{28.75\ \text{mm}} \implies$ góc nghiêng $\alpha = \arctan(0.23) = \mathbf{12.95^\circ}$ *(nằm gọn trong $12^\circ < \alpha < 15^\circ$ — ĐẠT!)*.
  - Tổng chiều dài ống xoắn: $L_{\text{ống}} = nS = 8 \times 28.75 = \mathbf{230.00\ \text{mm}}$.
- **Chỉ số bức xạ:**
  - $n(S/\lambda) = 8 \times 0.23 = 1.84 \implies \sqrt{1.84} = 1.3565$.
  - $HPBW \approx \dfrac{65^\circ}{1 \times 1.3565} = \mathbf{47.92^\circ}$ *(và $BWFN \approx \mathbf{84.78^\circ}$)*.
  - $D \approx 6.2 \times 1^2 \times 1.84 = \mathbf{11.41\ \text{lần}} \implies D_{\text{dBi}} = 10\log_{10}(11.408) = \mathbf{10.57\ \text{dBi}}$.
  - $AR = \dfrac{2(8)+1}{2(8)} = \dfrac{17}{16} = \mathbf{1.0625\ \text{lần}} \implies AR_{\text{dB}} = 20\log_{10}(1.0625) = \mathbf{0.53\ \text{dB}} \le 3\ \text{dB}$ *(phân cực tròn cực đẹp!)*.
  - $R_A \approx 140 \times 1 = \mathbf{140\ \Omega}$ *(nhớ thiết kế đoạn biến đổi $\lambda/4$ để phối hợp về cáp $50\ \Omega$!)*.

---

### 3.2. Anten Yagi-Uda & Log-Periodic (LPDA) — *Slide Ch.5 tr.45–50*

**Hình dung đời thường:** Hãy tưởng tượng **anten TV xương cá trên mái nhà**:
- Ở giữa chỉ có **1 thanh duy nhất được nối dây đồng vào TV** (**Chủ động — Driven**, dài $\approx \lambda/2$).
- Phía sau nó có **1 thanh dài hơn $\lambda/2$** (**Phản xạ — Reflector**) đóng vai trò như **"tấm gương lưng"** hắt sóng quay ngược về phía trước. Về điện, dài hơn cộng hưởng nên mang **tính CẢM ($+jX$)** $\Rightarrow$ dòng cảm ứng trễ pha!
- Phía trước nó là **dàn thanh ngắn hơn $\lambda/2$** (**Dẫn xạ — Directors**) đóng vai trò như **"chuỗi thấu kính hội tụ"** kéo sóng phóng thẳng về phía trước. Về điện, ngắn hơn cộng hưởng nên mang **tính DUNG ($-jX$)** $\Rightarrow$ dòng cảm ứng sớm pha!

**Tiến hóa độ lợi thực nghiệm *(Slide Ch.5 tr.46 — xem biểu đồ cột trong Hình 3.2)*:**
- Chỉ 1 chấn tử Driven: **$D = 2.14\ \text{dBi}$** (nhìn hình bánh donut tròn đều).
- Thêm 1 thanh Phản xạ (R): **$D = 6.99\ \text{dBi}$** (dồn hẳn sóng ra trước!).
- Thêm 1 thanh Dẫn xạ (D1): **$D = 9.73\ \text{dBi}$** (búp trước nhọn hẳn, búp sau teo nhỏ!).
- **Quy luật thiết kế:** Muốn tăng độ lợi Yagi nữa $\Rightarrow$ **chỉ tăng số phần tử Dẫn xạ (Director)** *(không thêm nhiều thanh Phản xạ)*. Nhược điểm: băng thông hẹp ($\sim 5\text{–}15\%$).

**Nâng cấp siêu băng rộng — LPDA (Log-Periodic Dipole Array):**
Thay vì chỉ cộng hưởng ở 1 tần số như Yagi, LPDA ghép nhiều cặp chấn tử có chiều dài giảm dần theo tỷ lệ logarit ($\tau$): ở tần số thấp cặp dài nhất đúng cỡ $\lambda/2$ hoạt động; ở tần số cao cặp ngắn nhất đúng cỡ $\lambda/2$ hoạt động $\Rightarrow$ đạt băng thông khổng lồ **`5:1 – 10:1`**!

---

### 3.3. Anten Loa (Horn) & BÀI HỌC SOI LỖI BÁO CÁO MẪU *(Slide Ch.5 tr.29–33 + PDF mẫu tr.16)*

**Hình dung đời thường:** Giống cái **loa phóng thanh đồng** — ta nối từ một ống dẫn sóng chữ nhật nhỏ ($a \times b$) rồi mở loe dần ra miệng lớn ($a_1 \times b_1$). Việc mở loe dần giúp sóng "rời ống êm ái" (phối hợp mượt với trở kháng $377\ \Omega$ của không khí $\Rightarrow$ phản xạ rất thấp, băng thông rất rộng $1.5:1$ đến $20:1$!), chịu công suất cực lớn, làm **nguồn feed chiếu chảo parabol** và làm **Standard Gain Horn** để hiệu chuẩn phòng đo câm!

**CẢNH BÁO KỸ SƯ — 2 LỖI TOÁN CÓ THẬT TRONG `Báo cáo Horn Antenna_Mẫu.pdf` (trang 16, thiết kế Horn 12–18 GHz @ 15 GHz):**
Sinh viên khóa trước rất chịu khó, nhưng do chủ quan **không kiểm chéo bằng Python** nên để lọt **2 lỗi toán** ngay trong bảng tính:

| Vị trí trang 16 | Báo cáo mẫu viết *(SAI)* | Kiểm chéo chuẩn *(ĐÚNG)* | Giải thích nguồn gốc lỗi |
|---|---|---|---|
| **Lỗi 1** *(đổi dB $\to$ lần)* | `G₀ = 18,63 dB → G₀ = 74,95` | $G_0 = 10^{18.63/10} = \mathbf{72.9458 \approx 72.95}$ | Gõ nhầm số `2` thành `4` *(vì `74.95` thực tế ứng với `18.75 dB`! May ở dòng $x_1$ họ bấm đúng `72.95` nên ra `4.6316`)*. |
| **Lỗi 2** *(chiều dài loa $p_h$)* | $p_h = (a_1 - a)\left[\left(\dfrac{\rho_h}{a_1}\right)^2 - \mathbf{1}\right]^{1/2} = \mathbf{9.26\ \text{cm}}$ | $p_h = (a_1 - a)\sqrt{\left(\dfrac{\rho_h}{a_1}\right)^2 - \mathbf{\dfrac{1}{4}}}$ | Gõ nhầm `- 1/4` thành `- 1`! Hơn nữa, thay đúng số mẫu ($a=1.575,\ a_1=7.4555,\ \rho_h=9.2642\ \text{cm}$) phải ra **$p_h = 6.69\ \text{cm}$** (còn công thức lỗi `- 1` ra `4.34 cm`) — con số `9.26 cm` là họ **chép nhầm** giá trị của $\rho_h$ xuống! |

> **Bài học trị giá 20 triệu:** Khi nhận bảng tính của người khác (hoặc của AI!), luôn kiểm chéo **tối thiểu 2 đại lượng** bằng máy tính/Python trước khi đem đi gia công cơ khí CNC tốn chục triệu!

---

### 3.4. Chảo Parabol & Hệ Cassegrain *(Slide Ch.5 tr.51–57)*

**Hình dung đời thường:** Mặt gương parabol có một phép màu hình học: mọi tia sóng xuất phát từ **tiêu điểm** (*feed horn*) khi đập vào lòng chảo đều **phản xạ song song và cùng quãng đường (đồng pha)** phóng thẳng ra không gian!

**Công thức vàng:**
$$G = e_{ap}\left(\frac{\pi d}{\lambda}\right)^2, \qquad G_{\text{dBi}} = 10\log_{10}(G), \qquad HPBW \approx 70^\circ \cdot \frac{\lambda}{d}$$
- $d$: đường kính miệng chảo ($\text{m}$); $\lambda = c/f$ ($\text{m}$).
- $e_{ap}$: **hiệu suất khẩu độ** (thường $0.55\text{–}0.70$, tính cả suy hao chiếu tràn, che bóng do giá đỡ/feed, sai số mặt chảo).
- **Tại sao trạm vệ tinh lớn dùng Cassegrain (2 mặt phản xạ)?** Vì gương phụ hyperbol hắt tia ngược về **đỉnh chảo**, giúp đặt khối công suất nặng/đắt tiền (LNB/HPA) ngay **sau lưng chảo** thay vì treo lơ lửng ngoài tiêu điểm — vừa chắc chắn cơ khí vừa **cắt giảm mạnh suy hao ống dẫn sóng/cáp RF**! *(Ở Ka-band 30 GHz, chảo đường kính $d \approx 11\ \text{m}$ với $e_{ap}=0.65$ đạt $G \approx \mathbf{69\ \text{dBi}}$!)*

#### ✅ Ví dụ mẫu 3 *(Kiểm chứng Python)*
> **Đề bài VD3:** Một anten chảo Parabol thu truyền hình vệ tinh Ku-band tại **$f = 12\ \text{GHz}$** có đường kính **$d = 0.9\ \text{m}$**, hiệu suất khẩu độ **$e_{ap} = 0.60$**. Tính độ lợi $G$ (lần và dBi) và độ rộng búp nửa công suất $HPBW$.

- $\lambda = \dfrac{3\times 10^8}{12\times 10^9} = \mathbf{0.025\ \text{m}} = 25\ \text{mm}$.
- $d/\lambda = 0.9 / 0.025 = 36$.
- $G = 0.60 \times (\pi \times 36)^2 = 0.60 \times 12791.0 = \mathbf{7674.6\ \text{lần}} \implies G_{\text{dBi}} = 10\log_{10}(7674.6) = \mathbf{38.85\ \text{dBi}}$.
- $HPBW \approx 70^\circ \times \dfrac{0.025}{0.9} = \mathbf{1.94^\circ}$ *(chỉ lệch 2 độ là mất sóng — đó là lý do thợ lắp chảo K+ phải xoay rất tỉ mỉ!)*.

---

## 🛠️ PHẦN 4: VŨ KHÍ THỰC CHIẾN — PCB IFA (IoT 2.4 GHz) & ANTEN BÙ CP BĂNG KÉP (LIANG 2015)

![Giải phẫu PCB IFA và Anten bù CP băng kép Liang 2015](images/fig04_PCB_IFA_va_Liang2015_Complementary.png)

### 4.1. Tại sao PCB IFA (Inverted-F Antenna) thống trị 90% bo IoT / ESP32 / Wi-Fi / BLE?

**Hình dung đời thường:** Nếu bạn vẽ một sợi dây monopole $\lambda_g/4$ thẳng tưng lên bo ESP32, nó dài thòng và khó phối hợp $50\ \Omega$. Người ta bèn **bẻ gập nó nằm ngang** (thành chữ **L ngược**) rồi **hàn thêm 1 chân sắt nối thẳng xuống mass (GND)** bên cạnh chân cấp nguồn $\Rightarrow$ nhìn giống hệt **chữ F nằm ngang (Inverted-F Antenna — IFA)**!

**Bản chất vật lý cực gọn (2 câu bỏ túi đi phỏng vấn Viettel!):**
1. **Vai trò chân nối mass (*Shorting stub*):** Khi anten bị thu gọn ngắn hơn $\lambda/4$, trở kháng mang **tính DUNG ($-jX_C$)**. Nhánh nối mass tạo thành **cuộn cảm mắc song song ($+jX_L$)** triệt tiêu đúng phần dung đó $\Rightarrow$ cộng hưởng sạch tại 2.45 GHz!
2. **Tại sao dịch điểm cấp nguồn (*Tap Feed*) lại đưa $R_{in}$ ngay về $50\ \Omega$ không cần linh kiện rời?**
   - Ngay tại **chân nối mass**: điện áp $V = 0$ nhưng dòng $I$ cực đại $\Rightarrow R_{in} = V/I \approx \mathbf{0\ \Omega}$.
   - Càng **dịch điểm cấp nguồn ra xa chân nối mass** (tăng khoảng cách $x$): điện áp $V$ tăng dần, dòng $I$ giảm dần $\Rightarrow R_{in}$ tăng mượt từ $0\ \Omega$ lên vài trăm $\Omega$.
   - Chỉ cần đặt chân *tap feed* đúng vị trí có $R_{in} = \mathbf{50\ \Omega}$ là **tự phối hợp trở kháng luôn trên đồng PCB**, không tốn tiền tụ/cuộn matching ngoài! *(Cũng phải nhớ: **Vùng Keep-Out** phía dưới anten IFA cấm đổ đồng GND ở mọi lớp PCB!)*

### 4.2. Giải phẫu bài báo IEEE của chính bạn — Liang 2015 *(Complementary Dual-Band CP)*

Nhìn hình `fig04` bên phải, bạn sẽ hiểu xuyên suốt bài báo chỉ trong **15 giây**:
- **Cấu trúc "con dấu âm–dương" (Complementary):** Mặt trên in miếng đồng **bán nguyệt ($R = 12\ \text{mm}$)** + đường vi dải $50\ \Omega$; mặt dưới khoét **khe bù** trên mặt phẳng đất (FR-4 $42 \times 30 \times 0.8\ \text{mm}^3$). Khung này **đã tự tạo sẵn 2 băng tần** ($\sim 2.4$ GHz và $\sim 5.4$ GHz) nhưng chỉ **phân cực tuyến tính** ($AR \approx 20\ \text{dB}$ ở 2.4 GHz $\Rightarrow$ xoay điện thoại là mất sóng!).
- **Phép màu của mấu chữ nhật $L_2$ ($1.0\ \text{mm}$) và khe chữ L ($W_1 = 13.85\ \text{mm}$):** Chúng đóng vai trò như **"cánh lái dòng điện"**, bẻ thêm một thành phần dòng điện bề mặt theo trục $y$ lệch pha $\pm 90^\circ$ so với thành phần chính. Kết quả (xét hướng $+z$):
  - Tại **2.4 GHz**: vector dòng tổng $J_s$ xoay **ngược chiều kim đồng hồ (CCW)** $\Rightarrow$ **RHCP** (`ARBW mô phỏng = 40 MHz`, `2.39–2.43 GHz`).
  - Tại **5.4 GHz**: vector dòng tổng $J_s$ xoay **cùng chiều kim đồng hồ (CW)** $\Rightarrow$ **LHCP** (`ARBW mô phỏng = 640 MHz`, `5.06–5.70 GHz`).
- **Điểm đắt giá khi nâng cấp lên đề tài tốt nghiệp (RO4003C):** Khi đổi đế từ FR-4 ($\tan\delta = 0.02$) sang Rogers RO4003C ($\tan\delta = 0.0027$, ít suy hao hơn gần 8 lần), hiệu suất bức xạ $\eta_{\text{rad}}$ tăng vọt từ **`83.3% → 95.3%`** ở băng 2.4 GHz!

---

## ⚡ BẢNG TÓM TẮT "BẪY PHÒNG THI & PHỎNG VẤN VIETTEL"

| # | Bẫy hay sập nhất | Cách né trong 2 giây |
|---:|---|---|
| 1 | Quên đổi đơn vị $h, f_r$ khi tính Patch | Đổi hết sang $\text{Hz}$ & $\text{m}$, hoặc dùng mẹo **$c = 3\times 10^{11}\ \text{mm/s}$** để ra thẳng **mm**. |
| 2 | Quên trừ **$2\Delta L$** *(chỉ trừ 1 lần $\Delta L$)* | Có **2 mép rìa** (trái + phải) $\Rightarrow L = L_{\text{eff}} - \mathbf{2}\Delta L$. |
| 3 | Để máy tính ở chế độ Degree khi tính Inset-feed | Bên trong $\arccos$ không sao, nhưng ngoài nhân **$L/\pi$** $\Rightarrow$ máy tính **bắt buộc để RAD**! |
| 4 | Bấm nhầm `10·log10(AR)` | $AR$ là tỷ số **điện trường** $\Rightarrow AR_{\text{dB}} = \mathbf{20}\log_{10}(AR)$; còn $D, G$ là công suất $\Rightarrow \mathbf{10}\log_{10}$. |
| 5 | Tăng Gain Yagi bằng cách thêm nhiều Reflector | **SAI!** Chỉ tăng **Director** (dẫn xạ ngắn $< \lambda/2$, tính dung). |
| 6 | Phủ đồng GND vào vùng Keep-Out của PCB IFA | Làm chập trường bức xạ $\Rightarrow$ mất sạch sóng Wi-Fi/BLE! |
| 7 | Không kiểm chéo số liệu báo cáo/phần mềm | Luôn test nhanh `10^(dB/10)` và công thức gốc (như 2 lỗi Horn mẫu tr.16!). |

---

> 👉 **Bước tiếp theo:** Gấp giáo trình lại và tự tay chinh phục **`Bai_07_DeKiemTra.md`** (thang 10 điểm — trong đó **Câu 2 chính là bài tập thiết kế Patch RO4003 5.5 GHz từ Slide Ch.5 tr.37–38**!). Chúc bạn tính chuẩn từng chữ số thập phân!


---

## 9. 🩹 Góc Gỡ Rối & 3 Kinh Nghiệm Thiết Kế Anten Thực Chiến (4 kiểu Feed Patch, Phối hợp Helical & Cutoff Cổ Loa)

> **Tại sao có mục này?** Ở bài kiểm tra Vòng 1, bạn đã tính cực chuẩn công thức lý thuyết (`8.50 / 10.0`) — nhưng khi bước vào xưởng làm anten thật tại Viettel, có **3 "cái bẫy thực tế"** mà công thức cơ bản trên slide **không nói trước**! Hãy đọc kỹ hình gỡ rối dưới đây và ghi nhớ từng bước băm nhỏ.

![Gỡ rối thực chiến Bài 07: 4 kiểu feed Patch, phối hợp Helical và cutoff cổ loa Horn](./images/fix07_4_kieu_feed_patch_helical_va_cutoff_horn.png)

### 9.1. Gỡ rối #1 — Bẫy va chạm hình học Inset-feed trên đế dày & 4 Kiểu Cấp Nguồn Patch

**Tình huống hay sập bẫy nhất (chính bài Patch RO4003 5.5 GHz!):**
- **Bước 1:** Tính xong công thức lý thuyết ra Patch nhỏ xinh: $W = 18.43\ \text{mm}$, $L = 13.27\ \text{mm}$, với đế dày $h = 3.048\ \text{mm}$ ($h/\lambda_0 = 5.6\%$, rất dày!).
- **Bước 2:** Giờ bạn muốn vẽ đường vi dải $50\ \Omega$ để nối SMA vào rãnh Inset-feed. Bất ngờ ập tới: đế càng **dày**, đường vi dải $50\ \Omega$ phải càng **béo** để giữ điện dung! Trên RO4003 ($\varepsilon_r=3.38,\ h=3.048\ \text{mm}$), bề rộng đường $50\ \Omega$ lên tới **$W_{50} \approx 7.12\ \text{mm}$** — tức chiếm gần **40% bề rộng Patch** (cộng thêm 2 khe rãnh cách điện nữa là ăn lẹm gần **nửa miếng đồng**!).
- **Bước 3 (Hậu quả):** Dòng điện mode cơ bản $TM_{010}$ bị xé nát, tần số lệch xa tính toán, cộng thêm bức xạ ký sinh rất mạnh từ bản thân đường feed béo ú!

**4 Kiểu cấp nguồn Patch thực chiến — chọn đúng theo độ dày đế & mục tiêu băng thông:**

| Kiểu Feed | Cấu tạo ngắn gọn | Ưu điểm | Nhược điểm | Khi nào dùng? |
|---|---|---|---|---|
| **1. Microstrip Inset-feed** | Đường vi dải cùng mặt đồng, xẻ rãnh vào patch | Đơn giản nhất, 1 lớp PCB rẻ | Đế dày ($h > 0.02\lambda_0$) → $W_{50}$ quá to, phá nát patch & nhiễu ký sinh | Patch đế mỏng, đơn giản |
| **2. Coaxial Probe Feed** | Chọc lõi đầu nối SMA xuyên từ dưới lên đúng điểm $50\ \Omega$ | Gọn, không chiếm diện tích mặt trên | Đế dày → chân via dài sinh cảm kháng $+j\omega L$, khó matching | Patch đơn tử gọn, cần gắn SMA mặt sau |
| **3. Aperture-Coupled Feed** | 2 lớp đế ngăn cách bởi GND có khoét khe ghép *(đế feed mỏng $\varepsilon_r$ cao, đế patch dày $\varepsilon_r$ thấp)* | **GND chắn sạch nhiễu phía sau, băng thông rộng 15–25%** | Gia công đa lớp, phải căn khe chính xác | **Mảng 5G Viettel băng rộng!** |
| **4. Proximity-Coupled Feed** | Đường feed kẹp giữa 2 lớp đế, ghép điện dung lên patch | Không cần via/khe GND, bức xạ rất sạch, BW 10–13% | 2 lớp đế, khó căn lệch & khó nối matching | Anten chính xác cần nhiễu feed thấp |

---

### 9.2. Gỡ rối #2 — Phối hợp $140\ \Omega \to 50\ \Omega$ & Quy tắc Chiều xoắn RHCP/LHCP cho Helical

Nhiều bạn thiết kế xong Helical Axial-mode ($R_A = 140\ \Omega$) rồi vẽ connector SMA $50\ \Omega$ cắm thẳng vào — lên máy đo thấy sóng dội ngược tá lả!

- **Bước 1 (Hiểu mức độ trượt):**
  $$|\Gamma| = \left|\frac{R_A - Z_0}{R_A + Z_0}\right| = \frac{|140 - 50|}{140 + 50} = \mathbf{0.4737} \implies |S_{11}| = 20\log_{10}(0.4737) = \mathbf{-6.49\ \text{dB}}$$
  *(Tới **22.4% công suất phát bị dội ngược**, trượt xa ngưỡng chuẩn $-10\ \text{dB}$!)*
- **Bước 2 (Cách sửa "rẻ như cho" bằng biến áp $\lambda/4$):**
  Gắn một **dải đồng dài $\lambda/4$ nằm sát mặt phẳng đất GND** ngay ở vòng xoắn đầu tiên (hoặc ép $1/4$ vòng xoắn đầu hạ thấp sát mặt mass), với trở kháng đặc tính:
  $$Z_q = \sqrt{Z_0 \cdot R_A} = \sqrt{50 \times 140} \approx \mathbf{83.67\ \Omega}$$
  - *Ví dụ kiểm chứng tại **2.4 GHz** (trên không khí $\varepsilon_{reff}\approx 1$):* $\lambda = 125\ \text{mm} \implies$ chiều dài đoạn biến áp $l_q = \lambda/4 = \mathbf{31.25\ \text{mm}}$!
- **Bước 3 (Quy tắc chiều xoắn tạo RHCP vs LHCP — cấm đoán mò!):**
  - Cuộn dây **xoắn theo chiều đinh ốc tay phải** (ngón cái chỉ hướng sóng rời mặt đất, 4 ngón tay cuộn theo chiều vòng dây đi lên) $\implies$ phát **RHCP**.
  - Cuộn dây **xoắn ngược tay trái** $\implies$ phát **LHCP**. *(Phát RHCP mà dùng anten thu LHCP là bị suy hao lệch cực gần 20 dB — mất sạch liên lạc!)*

---

### 9.3. Gỡ rối #3 — Cửa sổ tần số đơn mode $TE_{10}$ của Ống dẫn sóng Cổ Loa (Horn)

Loa hình chóp được gắn vào một **ống dẫn sóng chữ nhật** ($a \times b$, với $a > b$). Không phải tần số nào cấp vào cũng chạy được đâu!

- **Bước 1 — Nhớ 3 tần số cắt (chân không / không khí):**
  $$f_{c,10} = \frac{c}{2a} \quad (\text{mode cơ bản } TE_{10}), \qquad f_{c,20} = \frac{c}{a} \quad (\text{mode bậc hai}), \qquad f_{c,01} = \frac{c}{2b}$$
- **Bước 2 — Quy tắc "Vùng vàng" đơn mode an toàn:**
  $$1.25\,f_{c,10} \le f \le 0.95\,\min(f_{c,20},\ f_{c,01})$$
  - Nếu cấp **$f < f_{c,10}$**: sóng bị **tắt ngúm** (suy giảm theo hàm mũ — *evanescent*), không truyền nổi qua cổ loa!
  - Nếu cấp **$f > f_{c,20}$** (hoặc $f_{c,01}$): xuất hiện **đa mode bậc cao** giao thoa làm **méo nát đồ thị bức xạ** và lệch tâm pha!
- **Bước 3 — Ví dụ mẫu kiểm chứng (WR-90 băng X: $a = 22.86\ \text{mm},\ b = 10.16\ \text{mm}$):**
  - $f_{c,10} = \dfrac{3\times 10^8}{2\times 22.86\times 10^{-3}} = \mathbf{6.562\ \text{GHz}}$.
  - $f_{c,20} = \dfrac{3\times 10^8}{22.86\times 10^{-3}} = \mathbf{13.123\ \text{GHz}}$; $f_{c,01} = \dfrac{3\times 10^8}{2\times 10.16\times 10^{-3}} = \mathbf{14.764\ \text{GHz}}$.
  - Vì $\min(13.123,\ 14.764) = 13.123\ \text{GHz} \implies$ vùng an toàn: $1.25\times 6.562 = \mathbf{8.20\ \text{GHz}}$ đến $0.95\times 13.123 = \mathbf{12.47\ \text{GHz}}$ — **khớp khít dải chuẩn công nghiệp WR-90: `8.2–12.4 GHz`!**

> **Bài tập mồi tự kiểm tra trước khi làm Đề Vòng 2:**
> 1. *(Dễ)* Một Patch chạy trên đế rất mỏng $h = 0.01\lambda_0$ có dùng Inset-feed thoải mái không? Còn nếu đổi sang $h = 0.06\lambda_0$ để mở băng thông thì nên chuyển sang kiểu feed nào?
> 2. *(Trung bình)* Bạn mua nhầm loa chuẩn WR-90 (`8.2–12.4 GHz`) nhưng lại cấp tín hiệu Wi-Fi `5 GHz` vào cổ loa — sóng đi qua được hay tắt?
> 3. *(Khó)* So sánh nhanh lý do bạn phải nâng cấp đề tài Liang 2015 từ FR-4 sang Rogers RO4003C (về tổn hao $\tan\delta$, hằng số $\varepsilon_r$ kéo theo kích thước vật lý, và đặc tính bức xạ hai chiều khiến Gain bị trần).

---
> 👉 **Bước chốt hạ:** Gấp giáo trình lại và chinh phục **`Bai_07_DeKiemTra_Vong2.md`** (thang 10.0 điểm — đạt $\ge 9.0$ là chính thức tốt nghiệp Bài 07!).
