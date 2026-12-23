# HƯỚNG DẪN GIẢI CHI TIẾT & GÓC PHẢN BIỆN HỘI ĐỒNG VIETTEL
## Bài 13 — Kỳ Sát Hạch Tốt Nghiệp Kỹ Sư Anten & Truyền Sóng (`10.0 / 10.0`)

> **Mục đích tài liệu:** Dùng để **tự đối chiếu và học sâu sau khi làm xong đề** [`De_Sat_Hach_Viettel_20Tr.md`](./De_Sat_Hach_Viettel_20Tr.md). Toàn bộ số liệu đã được **kiểm chứng độc lập bằng Python**.
> - **Phần I:** Đáp án chuẩn & góc phản biện Hội đồng Viettel cho **10 câu Vòng 1** (`10.0 điểm`).
> - **Phần II:** Đáp án chuẩn cho **2 câu Vấn đáp Bổ sung Vòng 2** (`10.0/10.0 ✅`) giúp chốt dứt điểm 2 lỗi tinh vi (*La bàn chiều xoay `Shunt C / CW`* và *`ENIG` vs `HASL` vs `Immersion Silver / OSP` + `ECC_S` khi $\eta = 40\%$*).

---

## PHẦN I — LỜI GIẢI CHUẨN 10 CÂU VÒNG 1 (`De_Sat_Hach_Viettel_20Tr.md`)

*(Quy ước: $c_0 = 3.0\times 10^8\ \text{m/s}$; trong ngoặc ghi kèm giá trị theo $c_0 = 2.99792458\times 10^8\ \text{m/s}$ để đối chiếu.)*

---

### Câu 1 (1.0 điểm) — *Nền tảng Bức xạ, Trở kháng & Hiệu suất (Bài 01)*
**Đề tóm tắt:** $R_r = 42\ \Omega$, $R_L = 8\ \Omega$, $Z_A = 50 + j35\ \Omega$, $Z_0 = 50\ \Omega$.

1. **Hiệu suất dẫn–điện môi ($e_{cd}$):**
   $$e_{cd} = \frac{R_r}{R_r + R_L} = \frac{42}{42 + 8} = \mathbf{0.8400 = 84.00\%} = 10\log_{10}(0.84) = \mathbf{-0.757\ \text{dB}}$$
2. **Hệ số phản xạ $\Gamma$, $S_{11}$, $e_r$, $e_0$:**
   $$\Gamma = \frac{Z_A - Z_0}{Z_A + Z_0} = \frac{j35}{100 + j35} = 0.10913 + j0.31180 = \mathbf{0.33035 \angle 70.71^\circ}$$
   $$S_{11} = 20\log_{10}(|\Gamma|) = 20\log_{10}(0.33035) = \mathbf{-9.621\ \text{dB}} \qquad \left(\text{VSWR} = \frac{1+|\Gamma|}{1-|\Gamma|} = 1.987\right)$$
   $$e_r = 1 - |\Gamma|^2 = 1 - 0.10913 = \mathbf{0.89087 = 89.09\%} \qquad (\text{Mismatch Loss} = 0.502\ \text{dB})$$
   $$e_0 = e_r \cdot e_{cd} = 0.89087 \times 0.8400 = \mathbf{0.74833 = 74.83\%} = \mathbf{-1.259\ \text{dB}}$$
3. **Phân biệt `50%` phối hợp liên hợp vs `100%` $e_r$:**
   - Khi nối nguồn **phối hợp liên hợp** ($Z_s = Z_A^* = 50 - j35\ \Omega$), phần ảo triệt tiêu và $R_s = R_A = 50\ \Omega$, nên công suất đưa ra tải đạt **cực đại tuyệt đối** (định lý Maximum Power Transfer).
   - **Vì sao hiệu suất nguồn chỉ `50%`?** Tính trên **tổng công suất nguồn sinh ra** ($P_s = P_{R_s} + P_A$): điện trở nội nguồn $R_s$ bằng đúng $R_A$ nên tự đốt nhiệt hết một nửa → $\eta_{\text{source}} = P_A / P_s = 50\%$.
   - **Vì sao $e_r = 100\%$?** Vì $e_r$ tính trên **công suất khả dụng (*available power*)** mà nguồn có thể giao cho tải ($P_{\text{av}} = |V_s|^2 / (8R_s)$). Hệ số phản xạ sóng công suất $\Gamma_p = (Z_A - Z_s^*)/(Z_A + Z_s) = 0$ → không có năng lượng dội ngược về nguồn → $e_r = 1 - |\Gamma_p|^2 = 100\%$.

> **★ Góc phản biện Hội đồng Viettel:** *Thí sinh hay nói chung chung "50% là bị mất phản xạ". Nói rõ 2 mẫu số khác nhau ($P_s$ vs $P_{\text{av}}$) là chốt trọn điểm phỏng vấn!*

---

### Câu 2 (1.0 điểm) — *Vùng Trường xa & Phân cực Sóng (Bài 02 & Bài 03)*
**Đề tóm tắt:** Parabol $D = 1.2\ \text{m}$, $f = 10.0\ \text{GHz}$, phát **RHCP** thuần ($\text{AR} = 1$).

1. **Khoảng cách vùng trường xa $R_{\text{ff}}$:**
   $$\lambda_0 = \frac{c_0}{f} = 0.0300\ \text{m}\ (0.029979\ \text{m}) \quad\Rightarrow\quad R_{\text{ff}} = \frac{2D^2}{\lambda_0} = \frac{2 \times 1.2^2}{0.0300} = \mathbf{96.00\ \text{m}}\ \ (96.07\ \text{m})$$
2. **Tại sao đĩa thu `RHCP` chặn được nhiễu phản xạ từ hạt mưa tròn?**
   Khi sóng **RHCP** đập vuông góc/phản xạ 1 lần lên mặt phẳng dẫn điện hoặc **hạt mưa hình cầu**, thành phần điện trường đảo dấu và chiều truyền đảo ngược → **tính thuận tay của phân cực tròn bị lật từ `RHCP` sang `LHCP`**. Vì đĩa thu được chế tạo cho **RHCP**, trực giao hoàn toàn với **LHCP** ($\hat{\rho}_w \cdot \hat{\rho}_a^* = 0$) nên hệ số `PLF ≈ 0` — nhiễu mưa bị triệt tiêu mạnh! *(Thực tế do hạt mưa hơi dẹt khi rơi và không hoàn hảo cầu nên độ chặn đạt mức cao chứ không phải $-\infty$ dB.)*
3. **PLF khi thay đầu thu bằng phân cực tuyến tính (`LP`):**
   Một sóng tròn (`CP`) luôn phân tích thành 2 thành phần tuyến tính trực giao bằng nhau (mỗi thành phần giữ `50%` công suất):
   $$\text{PLF}_{\text{CP}\leftrightarrow\text{LP}} = \mathbf{0.500} = 10\log_{10}(0.5) = \mathbf{-3.01\ \text{dB}}$$

---

### Câu 3 (1.0 điểm) — *Đồ thị Smith & Phối hợp Trở kháng (Bài 04)*
**Đề tóm tắt:** $f_0 = 3.50\ \text{GHz}$, $Z_L = 30 - j25\ \Omega \to Z_0 = 50\ \Omega$, cấu trúc **`Series @ Load → Shunt @ Source`**.

1. **Chuẩn hóa & Hướng di chuyển trên đồ thị Smith:**
   $$z_L = \frac{30 - j25}{50} = \mathbf{0.60 - j0.50}$$
   - Tải nằm ở **nửa dưới (mang tính dung)** và **bên trái vòng tròn $r = 1$** ($r = 0.60 < 1$).
   - **Bước 1 (`Series @ Load`):** Mắc phần tử **nối tiếp** làm thay đổi phần ảo $x$ → điểm $z$ di chuyển **trên vòng tròn điện trở đẳng trị $r = 0.60$** cho đến khi **cắt vòng tròn dẫn nạp đẳng trị $g = 1$**.
     $$g = \frac{r}{r^2 + x_{\text{tot}}^2} = 1 \implies x_{\text{tot}} = \pm\sqrt{r(1-r)} = \pm\sqrt{0.6 \times 0.4} = \mathbf{\pm 0.4899}$$
   - **Bước 2 (`Shunt @ Source`):** Đổi sang dẫn nạp $y_{\text{temp}} = 1/(r + jx_{\text{tot}}) = 1 \mp j0.8165$, mắc phần tử **song song** để triệt tiêu phần ảo $b$ → điểm di chuyển **trên vòng tròn dẫn nạp $g = 1$** về đúng tâm $1 + j0$ ($Z_0 = 50\ \Omega$).
   - **⚠ CHỐT LA BÀN 4 HƯỚNG (sửa dứt điểm lỗi `-0.25đ` Vòng 1!):**
     | Thao tác | Đại lượng thay đổi | Chiều xoay trên **Z-Smith chuẩn** |
     | :--- | :---: | :--- |
     | Nối tiếp **Cuộn cảm** (`+jX_L`) | $+x$ | **CW** (thuận kim đồng hồ) trên vòng **$r$** |
     | Nối tiếp **Tụ điện** (`−jX_C`) | $-x$ | **CCW** (ngược kim đồng hồ) trên vòng **$r$** |
     | Song song **Tụ điện** (`+jB_C`) | $+b$ | **CW** (thuận kim đồng hồ) trên vòng **$g$** |
     | Song song **Cuộn cảm** (`−jB_L`) | $-b$ | **CCW** (ngược kim đồng hồ) trên vòng **$g$** |
2. **Hai nghiệm toán học (ưu tiên Nghiệm 1 thực tế):**
   - **Nghiệm 1 (khuyên dùng SMD `0402` thực tế):**
     - Từ $z_L = 0.60 - j0.50$ đi **CW** trên vòng $r = 0.60$ tới $z_{\text{temp}} = 0.60 + j0.4899$:
       $$x_s = +0.4899 - (-0.50) = +0.9899 \implies X_s = +49.495\ \Omega \implies \mathbf{L_s = \frac{X_s}{2\pi f_0} = 2.251\ \text{nH}}\ \text{(nối tiếp sát tải)}$$
     - Đổi sang $y_{\text{temp}} = 1.00 - j0.8165$, đi **CW** trên vòng $g = 1$ về tâm $1 + j0$ (bù **tụ song song** $+jb_s = +j0.8165$):
       $$B_s = \frac{0.8165}{50} = +0.01633\ \text{S} \implies \mathbf{C_p = \frac{B_s}{2\pi f_0} = 0.743\ \text{pF}}\ \text{(song song sát nguồn)}$$
     - **Kiểm chứng ngược:** $Z_{\text{in}} = \left(\frac{1}{30 + j24.495} + j0.01633\right)^{-1} = \mathbf{50.000 + j0.000\ \Omega}$ ✓
   - *Nghiệm 2 (toán học, ít dùng thực tế vì $L_s$ quá nhỏ):* $z_{\text{temp}} = 0.60 - j0.4899 \implies x_s = +0.0101 \implies L_s = 0.023\ \text{nH}$ (**CW** vòng $r$), $b_s = -0.8165 \implies L_p = 2.785\ \text{nH}$ (**CCW** vòng $g$).

---

### Câu 4 (1.0 điểm) — *Lý thuyết Ảnh & Đo kiểm Monopole (Bài 05)*
1. **Dipole ngang sát `PEC` vs `AMC/EBG` ($h = \lambda/40$):**
   - Độ lệch pha đường đi khứ hồi là $2kh = 2\pi(2/40) = 18^\circ$ (rất nhỏ).
   - **Trên mặt phẳng `PEC`:** Điều kiện biên $E_{\text{tan}} = 0$ sinh ra dòng ảnh **ngược chiều (đảo pha $-180^\circ$)**. Hệ số mảng $|AF| = 2|\sin(kh)| = 2\sin(9^\circ) = 0.313\ (-10.1\ \text{dB})$ → trường trực tiếp và trường ảnh triệt tiêu lẫn nhau mạnh, trở kháng bức xạ tụt sâu.
   - **Trên bề mặt siêu vật liệu `AMC/EBG`:** Phản xạ **đồng pha ($0^\circ$)** trong băng hoạt động → dòng ảnh **cùng chiều** ($|AF| = 2\cos(9^\circ) = 1.975$). Sóng cộng pha và bị gom toàn bộ lên nửa không gian trên → tăng ích lý tưởng thêm **`+3 dB`** (×2 công suất hướng cực đại so với dipole trong không gian tự do).
2. **Chặn dòng vỏ cáp đồng trục (`Common-Mode Shield Current`) khi đo Monopole trên PCB nhỏ:**
   - Gắn **Balun / RF Choke** (như *$\lambda/4$ sleeve balun*) hoặc chuỗi **hạt Ferrite Beads cao tần** ngay sát đầu nối cáp tại cổng PCB để tạo trở kháng đồng pha rất lớn, khóa dòng RF rò chạy ngược ra mặt ngoài vỏ cáp đồng trục (khiến cáp biến thành phần tử bức xạ giả). Khi đo đặt dây cáp vuông góc mặt phẳng bức xạ.

---

### Câu 5 (1.0 điểm) — *Anten Mảng Pha AESA (Bài 06)*
**Đề tóm tắt:** $f = 10.0\ \text{GHz}$, $\theta_{\max} = \pm 50^\circ$; sau đó chọn $d = 0.5\lambda_0$, $\theta_0 = +30^\circ$.

1. **Khoảng cách phần tử tối đa tránh *Grating Lobe*:**
   $$d_{\max} = \frac{\lambda_0}{1 + \sin|\theta_{\max}|} = \frac{30.00}{1 + \sin 50^\circ} = \frac{30.00}{1.76604} = \mathbf{16.99\ \text{mm}}\ \ (16.98\ \text{mm}) = 0.5662\,\lambda_0$$
   *(Thực tế phải tính ở $f_{\max}$ của băng thông và chừa lề an toàn `5–10%`.)*
2. **Góc lệch pha $\beta$ khi $d = 0.5\lambda_0$, $\theta_0 = +30^\circ$:**
   $$\beta = -k\,d\sin\theta_0 = -2\pi\left(\frac{d}{\lambda_0}\right)\sin 30^\circ = -2\pi(0.5)(0.5) = -\frac{\pi}{2}\ \text{rad} = \mathbf{-90.00^\circ}$$
3. **Khác nhau cốt lõi giữa `Phase Shifter` và `True Time Delay (TTD)`:**
   - **`Phase Shifter`:** Cấp **độ lệch pha cố định $\Delta\phi$** không đổi theo tần số. Với tín hiệu băng rộng, điều kiện $\sin\theta(f) = (f_0/f)\sin\theta_0$ làm các thành phần tần số khác $f_0$ bị **lệch góc quét thật** (*Beam Squint*).
   - **`TTD`:** Cấp **độ trễ thời gian thực cố định $\Delta\tau = d\sin\theta_0/c_0$** → pha tự động tỉ lệ thuận với tần số ($\Delta\phi(f) = -2\pi f\Delta\tau$) → chùm tia **khóa chết 1 hướng duy nhất** trên toàn băng rộng!

---

### Câu 6 (1.0 điểm) — *Thiết kế Patch Microstrip & Ống dẫn sóng (Bài 07)*
1. **Patch `5.80 GHz` trên `Rogers RO4003C` ($\varepsilon_r = 3.55$, $h = 0.813\ \text{mm}$, $W = 17.2\ \text{mm}$):**
   - **Bước 1 — $\varepsilon_{reff}$:**
     $$\varepsilon_{reff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + 12\frac{h}{W}\right)^{-1/2} = 2.275 + 1.275\left(1 + \frac{12\times 0.813}{17.2}\right)^{-1/2} = \mathbf{3.2935}$$
     *(Kiểm chứng: $1 < 3.2935 < 3.55$ ✓)*
   - **Bước 2 — $\Delta L$:** ($W/h = 17.2/0.813 = 21.1562$)
     $$\Delta L = 0.412\,h\,\frac{(\varepsilon_{reff}+0.3)(W/h+0.264)}{(\varepsilon_{reff}-0.258)(W/h+0.8)} = \mathbf{0.3869\ \text{mm}} \quad\Rightarrow\quad 2\Delta L = 0.7737\ \text{mm}$$
   - **Bước 3 — $L_{\text{eff}}$ và chiều dài vật lý $L$:**
     $$L_{\text{eff}} = \frac{c_0}{2 f_0 \sqrt{\varepsilon_{reff}}} = \mathbf{14.251\ \text{mm}}\ \ (14.241\ \text{mm})$$
     $$L = L_{\text{eff}} - 2\Delta L = 14.251 - 0.774 = \mathbf{13.477\ \text{mm}}\ \ (13.467\ \text{mm})$$
2. **Ống dẫn sóng `WR-90` ($a = 22.86\ \text{mm}$):**
   $$f_c(\text{TE}_{10}) = \frac{c_0}{2a} = \frac{3.0\times 10^8}{2 \times 0.02286} = \mathbf{6.562\ \text{GHz}}\ \ (6.557\ \text{GHz})$$
   - Tần số cắt mode cao tiếp theo: $f_c(\text{TE}_{20}) = 2 f_c(\text{TE}_{10}) \approx 13.12\ \text{GHz}$.
   - Vì $6.56\ \text{GHz} < \mathbf{10.0\ \text{GHz}} < 13.12\ \text{GHz}$ → **WR-90 chạy tốt đơn mode `TE10` ở `10.0 GHz`** (nằm ngay giữa dải chuẩn X-band `8.2–12.4 GHz`).

---

### Câu 7 (1.0 điểm) — *Truyền sóng Viba, Vùng Fresnel & Độ lồi Trái Đất (Bài 08)*
**Đề tóm tắt:** $f = 5.80\ \text{GHz}$ ($\lambda_0 = 0.05172\ \text{m}$), $d = 20.0\ \text{km}$, $d_1 = d_2 = 10.0\ \text{km}$, $k = 4/3$, $R_E = 6371\ \text{km}$.

1. **Bán kính vùng Fresnel 1 & 60% Fresnel 1:**
   $$r_1 = \sqrt{\frac{\lambda_0 d_1 d_2}{d_1 + d_2}} = \sqrt{\frac{0.051724 \times 10^4 \times 10^4}{2\times 10^4}} = \mathbf{16.08\ \text{m}}$$
   $$0.6\,r_1 = 0.6 \times 16.082 = \mathbf{9.65\ \text{m}}$$
2. **Độ lồi Trái Đất tại trung điểm:**
   $$h_{\text{lồi}} = \frac{d_1 d_2}{2\,k\,R_E} = \frac{10^4 \times 10^4}{2 \times (4/3) \times 6.371\times 10^6} = \mathbf{5.89\ \text{m}}$$
   *(Kiểm tra mẹo nhanh: $10\times 10 / 17 = 5.88\ \text{m}$ — khớp sát!)*
3. **Chiều cao tối thiểu của tia `LOS` (đồi cao `25 m`):**
   $$H_{\text{LOS,min}} = h_{\text{đồi}} + h_{\text{lồi}} + 0.6\,r_1 = 25.0 + 5.89 + 9.65 = \mathbf{40.53\ \text{m}}\ \ (40.54\ \text{m})$$

---

### Câu 8 (1.0 điểm) — *Mô phỏng HFSS & Thiết kế PCB RF Altium (Bài 09 & Bài 10)*
1. **HFSS 2020 R1:**
   - **`GainTotal` vs `RealizedGainTotal`:** `GainTotal = e_cd · D` (tính từ công suất *đã đi vào* ăng-ten, **chưa trừ** phản xạ cổng); `RealizedGainTotal = e_r · e_cd · D = (1 - |Γ|²)·GainTotal` (**đã trừ** suy hao phản xạ `|S11|²` — đây mới là con số thật khớp với bàn đo VNA!).
   - **Cấm bật `Solve Inside` trên đồng 3D dày `35 µm` ở `5.8 GHz`:** Độ sâu da của đồng tại `5.8 GHz` chỉ có $\delta_{\text{Cu}} = 1/\sqrt{\pi f \mu_0 \sigma} \approx \mathbf{0.87\ \mu\text{m}}$, **mỏng hơn `40×`** so với độ dày lá đồng `35 µm`! Dòng RF chỉ bám mặt ngoài. Bật `Solve Inside` ép FEM chia hàng triệu phần tử tứ diện siêu mỏng bên trong khối đồng → tràn RAM/treo mô phỏng. Phải dùng **`2D Finite Conductivity`** (hoặc `Perfect E`).
2. **Altium PCB RF:**
   - **Tính $\varepsilon_{reff}$ từ `Thru Line 40 mm` ($\Delta f = 1.0\ \text{GHz}$, $|\Delta\phi| = 100.8^\circ$):**
     $$\sqrt{\varepsilon_{reff}} = \frac{|\Delta\phi|^\circ}{360^\circ}\cdot\frac{c_0}{\Delta f \cdot L} = \frac{100.8}{360}\cdot\frac{3.0\times 10^8}{1.0\times 10^9 \times 0.040} = 2.1000 \implies \mathbf{\varepsilon_{reff} = 4.410}\ \ (4.404)$$
   - **2 quy tắc sống còn ở `5.8 GHz` (đã cập nhật chuẩn RF thực chiến sau Vòng 2!):**
     1. **Tránh lớp mạ `ENIG` — ưu tiên `Immersion Silver` hoặc `OSP`:** Lớp **Niken** sắt từ (`3–6 µm`) nằm ngay dưới lớp vàng siêu mỏng (`0.05 µm`) sẽ bị độ sâu da $\delta = 0.87\ \mu\text{m}$ xuyên qua làm tăng vọt suy hao dẫn. *Lưu ý: KHÔNG chọn `HASL` cho mạch `5.8 GHz` hàn linh kiện `0402` vì bề mặt thiếc tráng nóng lồi lõm khó hàn `0402` và làm sai lệch độ nhám/trở kháng RF.*
     2. **Dùng `Direct Connect` — CẤM `Thermal Relief` 4 nan mảnh:** Tại `5.8 GHz`, 4 nan mảnh tạo điện cảm ký sinh nối tiếp ($X_L \approx 10\text{–}18\ \Omega$) phá hỏng mass GND RF. Đồng thời mở bỏ lớp sơn xanh (*Solder Mask Opening*) trên mặt Patch `> 5 GHz` để tránh tụt tần `1–2%`.

---

### Câu 9 (1.0 điểm) — *Đo Kiểm Phòng Lab VNA & Bẫy Dummy Load (Bài 11)*
1. **Đo Gain tuyệt đối bằng 2 ăng-ten giống hệt nhau (`f = 5.80 GHz`, `R = 3.00 m`, `S21 = -42.0 dB`):**
   $$\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi R}{\lambda_0}\right) = 20\log_{10}\!\left(\frac{4\pi \times 3.0}{0.051724}\right) = \mathbf{57.253\ \text{dB}}\ \ (57.259\ \text{dB})$$
   $$G = \frac{1}{2}\big(S_{21,\text{dB}} + \text{FSPL}_{\text{dB}}\big) = \frac{1}{2}(-42.0 + 57.253) = \mathbf{+7.63\ \text{dBi}}$$
2. **Bẫy `Dummy Load Trap` (`L = 3.9 nH`, `Q_L = 12`, `f = 2.45 GHz`, `R_ant = 25 Ω`):**
   $$X_L = 2\pi f L = 2\pi(2.45\times 10^9)(3.9\times 10^{-9}) = 60.036\ \Omega \quad\Rightarrow\quad R_{\text{loss}} = \frac{X_L}{Q_L} = \frac{60.036}{12} = 5.003\ \Omega$$
   $$\eta_{\text{match}} = \frac{R_{\text{ant}}}{R_{\text{ant}} + R_{\text{loss}}} = \frac{25}{30.003} = 83.33\% \implies \textbf{mất } \mathbf{16.67\%} \text{ thành nhiệt},\quad L_{\text{match}} = -10\log_{10}(0.83325) = \mathbf{0.792\ \text{dB}}$$
3. **Giảm `IFBW` từ `10 kHz → 1 kHz` (giảm `10×`):**
   - **Sàn nhiễu giảm `10 dB`** (đường đo mịn, tăng dải động).
   - **Thời gian quét tăng `10×`** (quét chậm hơn tương ứng).

---

### Câu 10 (1.0 điểm) — *Hệ Thống 5G Massive MIMO & Chuỗi Thu/Phát TRM (Bài 12)*
1. **Chuỗi thu `TRM` (`B = 50 MHz`, `SNR_min = 8.0 dB`):**
   - Quy đổi tuyến tính: $F_1 = 10^{1.5/10} = 1.4125$, $G_1 = 1/F_1 = 0.7079$; $F_2 = 10^{1.2/10} = 1.3183$, $G_2 = 100.0$; $F_3 = 10.0$.
   - Áp dụng Friis:
     $$F_{\text{tot}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} = 1.4125 + \frac{0.3183}{0.7079} + \frac{9.0}{70.7946} = 1.9892 \implies \mathbf{NF_{\text{tot}} = 2.987\ \text{dB}}$$
   - Độ nhạy máy thu:
     $$S_{\min} = -174 + 10\log_{10}(50\times 10^6) + 2.987 + 8.0 = -174 + 76.990 + 2.987 + 8.0 = \mathbf{-86.023\ \text{dBm}}$$
2. **`EIRP` mảng chủ động `N = 64` ($P_{1\text{PA}} = 30.0\ \text{dBm}$, $G_{\text{elem}} = 5.0\ \text{dBi}$, $L_{\text{feed}} = 1.5\ \text{dB}$):**
   $$\text{EIRP} = P_{1\text{PA}} + G_{\text{elem}} - L_{\text{feed}} + 20\log_{10}(N) = 30.0 + 5.0 - 1.5 + 36.124 = \mathbf{69.624\ \text{dBm}}\ \ (\approx 9.17\ \text{kW})$$
   *(Mẹo kiểm chéo: $P_{\text{tot,out}} = 30 + 18.062 - 1.5 = 46.562\ \text{dBm}$, $G_{\text{array}} = 5 + 18.062 = 23.062\ \text{dBi}$ → cộng lại đúng `69.624 dBm`!)*
3. **Cận trên toán học `ECC_S,max` ($|S_{11}| = -12\ \text{dB} = 0.25119$, $|S_{21}| = -18\ \text{dB} = 0.12589$):**
   $$\text{ECC}_{S,\max} = \left(\frac{2|S_{11}||S_{21}|}{1 - |S_{11}|^2 - |S_{21}|^2}\right)^2 = \left(\frac{2 \times 0.25119 \times 0.12589}{1 - 0.06310 - 0.01585}\right)^2 = \left(\frac{0.06325}{0.92106}\right)^2 = \mathbf{0.004715}\ \ (\approx 4.72\times 10^{-3})$$

---

## PHẦN II — LỜI GIẢI CHUẨN 2 CÂU VẤN ĐÁP BỔ SUNG VÒNG 2 (`10.0 / 10.0 ✅`)

### Vấn đáp 1 — Phối hợp `Z_L = 80 + j40 Ω` @ `5.80 GHz` (`Shunt @ Load → Series @ Source`)
*(Kiểm chứng độc lập bằng Python — cả 2 nghiệm đều trả về đúng `Z_in = 50.000 + j0.000 Ω`!)*

- **Bước 1 — Chuẩn hóa:**
  $$z_L = \frac{80 + j40}{50} = 1.60 + j0.80 \quad\Rightarrow\quad y_L = \frac{1}{z_L} = \mathbf{0.50 - j0.25}$$
- **Bước 2 — Cắt vòng $r = 1$ từ vòng $g = 0.50$:**
  $$r = \frac{g}{g^2 + b_{\text{tot}}^2} = 1 \implies b_{\text{tot}} = \pm\sqrt{g(1-g)} = \pm\sqrt{0.5\times 0.5} = \mathbf{\pm 0.50}$$
- **Hai nghiệm chuẩn tuyệt đối (đúng cả 4 chiều xoay La bàn Smith!):**
  1. **Nghiệm 1 (`b_tot = +0.50`, đi CW rồi CW):**
     - `Shunt C` sát tải: $b_s = +0.50 - (-0.25) = +0.75$ (**CW** trên vòng $g = 0.5$) $\implies B_s = +0.0150\ \text{S} \implies \mathbf{C_p = 0.412\ \text{pF}}$.
     - Sang trở kháng: $y_{\text{temp}} = 0.50 + j0.50 \implies z_{\text{temp}} = 1.00 - j1.00$.
     - `Series L` sát nguồn: $x_s = +1.00$ (**CW** trên vòng $r = 1$) $\implies X_s = +50.0\ \Omega \implies \mathbf{L_s = 1.372\ \text{nH}}$.
  2. **Nghiệm 2 (`b_tot = -0.50`, đi CCW rồi CCW):**
     - `Shunt L` sát tải: $b_s = -0.50 - (-0.25) = -0.25$ (**CCW** trên vòng $g = 0.5$) $\implies B_s = -0.0050\ \text{S} \implies \mathbf{L_p = 5.488\ \text{nH}}$.
     - Sang trở kháng: $y_{\text{temp}} = 0.50 - j0.50 \implies z_{\text{temp}} = 1.00 + j1.00$.
     - `Series C` sát nguồn: $x_s = -1.00$ (**CCW** trên vòng $r = 1$) $\implies X_s = -50.0\ \Omega \implies \mathbf{C_s = 0.549\ \text{pF}}$.
- **Góc nhìn kỹ sư `5.8 GHz`:** Giá trị $0.41\ \text{pF}$ / $1.37\ \text{nH}$ quá nhỏ, rất nhạy dung sai pad hàn và SRF linh kiện `0402` → **thực tế nên thay bằng dây chêm vi dải `Microstrip Open-Stub / Short-Stub`** tích hợp thẳng trên PCB!

### Vấn đáp 2 — So sánh lớp mạ `ENIG` vs `HASL` vs `Immersion Silver / OSP` & Cảnh báo `ECC_S` khi $\eta = 40\%$
1. **Bảng quyết định lớp mạ PCB RF `5.8 GHz` hàn linh kiện `0402`:**
   | Lớp mạ bề mặt | Độ phẳng hàn `0402` | Suy hao RF ở `5.8 GHz` | Kết luận |
   | :--- | :---: | :---: | :--- |
   | **`ENIG`** (Vàng hóa học trên Niken) | Rất phẳng | **Rất cao** (lớp Niken sắt từ `3–6 µm` hút dòng RF khi $\delta = 0.87\ \mu\text{m}$) | **✗ Cấm dùng > 5 GHz** |
   | **`HASL`** (Thiếc tráng nóng) | **Lồi lõm kém** (lỗi bia mộ / lệch pad `0402`) | Trung bình (nhám bề mặt lệch $Z_0$) | **✗ Không ưu tiên > 5 GHz** |
   | **`Immersion Silver`** (Bạc hóa học) | Rất phẳng | **Rất thấp** (độ dẫn bạc cao nhất) | **✓ Chuẩn số 1 RF** *(chống xỉn)* |
   | **`OSP`** (Phủ bảo vệ hữu cơ) | Rất phẳng | **Rất thấp** (sóng đi thẳng trên đồng) | **✓ Rẻ & tốt** *(hàn ngay sau bóc)* |
2. **Tại sao `ECC_S,max = 0.0047` vô hiệu khi $\eta_{\text{rad}} = 40\%$?**
   - Công thức `ECC_S` được suy ra từ bảo toàn năng lượng với giả định **không tổn hao ($\eta_{\text{rad}} > 85\%$)** — coi toàn bộ năng lượng không phản xạ và không sang cổng kia (`1 - |S11|² - |S21|²`) đều được bức xạ.
   - Khi **$\eta_{\text{rad}} = 40\%$**, có tới **`60%` năng lượng bị đốt nóng trong đế/đồng** dọc đường! Sóng đi sang cổng 2 bị hấp thụ trước khi tới nơi làm `|S21|` giả tạo nhỏ xuống → `ECC_S,max` cho con số **đẹp ảo**. Bắt buộc phải xuất **`ECC` từ tích phân trường xa 3D (`Far-Field`)**!
