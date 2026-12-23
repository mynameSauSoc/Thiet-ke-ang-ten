# BÀI 05: ANTEN LƯỠNG CỰC (DIPOLE), LÝ THUYẾT ẢNH (PEC/PMC) & ANTEN ĐƠN CỰC (MONOPOLE)

> **Chương trình:** Tự học Anten & Truyền sóng (bám sát 100% Slide ET3280 — ĐHBKHN, Chương 3, 54 trang)  
> **Mục tiêu đầu ra:** Hiểu bằng hình ảnh từ con số 0 cách một sợi dây điện phát ra sóng điện từ, thuộc lòng thông số của **Dipole $\lambda/2$** ("Vua anten dây") và **Monopole $\lambda/4$**, nắm vững **Lý thuyết Ảnh PEC/PMC** để không bao giờ mắc lỗi chết người dán sát anten lên vỏ kim loại, sẵn sàng tự tin trả lời phỏng vấn kỹ sư RF/Anten tại Viettel.

---

## 🎯 Bản đồ kiến thức Bài 05

Sau bài này, bạn sẽ trả lời được ngay 4 câu hỏi sống còn của kỹ sư anten:
1. Tại sao kỹ sư không giải thẳng phương trình Maxwell mà phải đi vòng qua **vec-tơ thế $\vec{A}, \vec{F}$**?
2. Tại sao **Dipole $\lambda/2$** nổi tiếng nhất thế giới, còn **Dipole $L < \lambda/10$** thì hiệu suất tụt thảm, **Dipole $L = \lambda$** lại không cấp nguồn ở giữa được, và **Dipole $L = 1.5\lambda$** bị chẽ thành 6 cánh sóng?
3. Chuyện gì xảy ra khi đặt một sợi dây anten **đứng** hoặc **nằm ngang** cạnh một **tấm kim loại (PEC)**?
4. Làm sao chỉ dùng **một nửa sợi dây** (Monopole $\lambda/4$) mà lại **tăng độ định hướng thêm $+3.01\text{ dB}$** và ghép cáp $50\ \Omega$ dễ hơn Dipole?

---

## PHẦN 1. CON ĐƯỜNG GIẢI BÀI TOÁN BỨC XẠ: "CÂY CẦU" VEC-TƠ THẾ $\vec{A}, \vec{F}$
*(Bám sát Slide ET3280 Chương 3, trang 10–21)*

### 1.1. Hình dung đời thường (như chưa biết gì về điện)
Hãy tưởng tượng bạn cần đi từ nhà (**Nguồn dòng điện $\vec{J}$ trên dây anten**) đến công ty (**Trường điện từ $\vec{E}, \vec{H}$ ở xa hàng km**):
- **Đi thẳng (giải trực tiếp 4 phương trình Maxwell):** giống như lao thẳng vào ngã tư giờ tan tầm, các phương trình $\vec{E}$ và $\vec{H}$ xoắn chặt vào nhau cực kỳ rối rắm, giải bằng tay gần như bất khả thi.
- **Đi đường vòng qua "cây cầu" vec-tơ thế từ $\vec{A}$:** thay vì tính thẳng $\vec{E}, \vec{H}$, ta tính một đại lượng trung gian đơn giản hơn rất nhiều là $\vec{A}$ (chỉ cần biết dòng điện $\vec{J}$ chảy trên dây), rồi từ $\vec{A}$ chỉ cần **1 bước nhân/đạo hàm** là rơi ra cả $\vec{E}$ và $\vec{H}$!

Sơ đồ "đường vòng thông minh":
$$\text{Dòng điện } \vec{J} \xrightarrow{\text{Tích phân dễ}} \text{Thế từ } \vec{A} \xrightarrow{\text{Lấy trường xa } (1/r)} \vec{E} \xrightarrow{\text{Nhân chéo } \hat{a}_r/\eta} \vec{H}$$

Tương tự, với những anten dạng **khe hở / anten vi dải (patch)** nơi ta thay khe hở bằng **nguồn dòng từ tương đương $\vec{M}$**, ta đi qua cây cầu song sinh là **vec-tơ thế điện $\vec{F}$**:
$$\text{Dòng từ } \vec{M} \xrightarrow{\text{Tích phân dễ}} \text{Thế điện } \vec{F} \xrightarrow{\text{Lấy trường xa } (1/r)} \vec{H} \xrightarrow{\text{Nhân chéo}} \vec{E}$$

### 1.2. Bản chất vật lý & Công thức chuẩn đại học / kỹ sư

1. **Tích phân tìm vec-tơ thế từ $\vec{A}$** (cho nguồn dòng điện $\vec{J}$ trong thể tích $V$):
   $$\vec{A}(x,y,z) = \frac{\mu}{4\pi} \iiint_{V} \vec{J}(x',y',z') \,\frac{e^{-jkR}}{R}\, dv'$$
   **Giải thích từng ký hiệu & đơn vị:**
   - $\vec{A}$: Vec-tơ thế từ ($\text{Wb/m}$ hoặc $\text{T}\cdot\text{m}$).
   - $\mu = \mu_0 \mu_r$: Độ từ thẩm môi trường ($\text{H/m}$); trong không khí/chân không $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$.
   - $\vec{J}$: Mật độ dòng điện trên dây anten ($\text{A/m}^2$). Với dây mảnh mang dòng $I(z')$, ta thay $\vec{J}\,dv' \to \hat{a}_z I(z')\,dz'$.
   - $R = |\vec{r} - \vec{r}'|$: Khoảng cách từ mẩu dây nguồn $(x',y',z')$ tới điểm quan sát $(x,y,z)$ ($\text{m}$).
   - $k = \frac{2\pi}{\lambda} = \omega\sqrt{\mu\varepsilon}$: Số sóng ($\text{rad/m}$). Số hạng $e^{-jkR}$ chính là **độ trễ pha** (sóng đi mất thời gian mới tới nơi!).

2. **Biểu thức trường xa (Far-field — chỉ giữ số hạng tắt chậm $1/r$):**
   Ở khoảng cách rất xa anten ($r \ge 2D^2/\lambda$, $r \gg \lambda$), mọi thành phần $1/r^2, 1/r^3$ (trường gần) tắt sạch, và thành phần dọc bán kính $E_r \approx 0, H_r \approx 0$. Sóng trở thành sóng phẳng cục bộ (**TEM**):
   $$\begin{cases} E_\theta \approx -j\omega A_\theta \\ E_\phi \approx -j\omega A_\phi \end{cases} \qquad \text{và} \qquad \vec{H} = \frac{\hat{a}_r}{\eta} \times \vec{E}$$

   Khai triển tích có hướng $\hat{a}_r \times (E_\theta \hat{a}_\theta + E_\phi \hat{a}_\phi) = E_\theta \hat{a}_\phi - E_\phi \hat{a}_\theta$ (vì trong hệ tọa độ cầu tay phải: $\hat{a}_r \times \hat{a}_\theta = +\hat{a}_\phi$ và $\hat{a}_r \times \hat{a}_\phi = -\hat{a}_\theta$), ta thu được:
   $$\boxed{H_\phi = +\frac{E_\theta}{\eta} \qquad \text{và} \qquad H_\theta = -\frac{E_\phi}{\eta}}$$
   - $\omega = 2\pi f$: Tần số góc ($\text{rad/s}$).
   - $\eta = \sqrt{\mu/\varepsilon}$: Trở kháng sóng nội tại của môi trường ($\Omega$); trong không gian tự do $\eta_0 \approx 120\pi \approx 377\ \Omega$.
   - $E_\theta, E_\phi$: Điện trường ($\text{V/m}$); $H_\theta, H_\phi$: Từ trường ($\text{A/m}$).

> **⚠️ ĐÍNH CHÍNH QUAN TRỌNG SLIDE ET3280 (Chương 3, trang 21):**  
> Trong bản gốc Slide ET3280 Ch.3 trang 21 có lỗi đánh máy **đảo nhầm chỉ số** giữa $H_\theta$ và $H_\phi$. Công thức ĐÚNG (kiểm chứng bằng quy tắc bàn tay phải để vec-tơ Poynting $\vec{S} = \frac{1}{2}\vec{E}\times\vec{H}^*$ hướng ra ngoài theo $+\hat{a}_r$!) phải là:
> - $E_\theta$ đi cặp với **$H_\phi = +E_\theta/\eta$** (thử: $\hat{a}_\theta \times \hat{a}_\phi = +\hat{a}_r$ ✓)
> - $E_\phi$ đi cặp với **$H_\theta = -E_\phi/\eta$** (thử: $\hat{a}_\phi \times (-\hat{a}_\theta) = +\hat{a}_r$ ✓)

**Giới hạn áp dụng:** Công thức $E_\theta \approx -j\omega A_\theta$ và $H_\phi = E_\theta/\eta$ **chỉ đúng ở vùng trường xa (Fraunhofer)**! Không được dùng nó để tính điện dung, cảm kháng hay trường sát bề mặt anten ($r < \lambda$).

---

## PHẦN 2. BA CỠ ANTEN DIPOLE & PHÂN BỐ DÒNG SÓNG ĐỨNG HÌNH SIN
*(Bám sát Slide ET3280 Chương 3, trang 22–35)*

### 2.1. Hình dung đời thường: Sóng đứng trên sợi dây anten
Hãy tưởng tượng bạn cầm **2 sợi dây thừng** hở đầu (không buộc vào tường ở 2 đầu ngoài). Khi bạn lắc đều ở chính giữa (chính là **cổng cấp nguồn / feed**):
- Ở **2 đầu dây hở ngoài cùng ($z = \pm L/2$):** điện tích **không thể chạy tiếp ra không khí**, nên **dòng điện bắt buộc phải bằng 0** ($I(\pm L/2) = 0$)!
- Dọc thân dây, dòng điện đi tới đầu hở rồi bật ngược lại tạo thành **sóng đứng hình sin**:
  $$I(z) = I_0 \sin\!\left[k\!\left(\frac{L}{2} - |z|\right)\right] \qquad \left(-\frac{L}{2} \le z \le +\frac{L}{2}\right)$$
  *(Với $I_0$ là biên độ dòng tại bụng sóng, không nhất thiết là dòng ngay tại cổng cấp nguồn khi $L$ lớn!)*

![Phân bố dòng sóng đứng và đồ thị bức xạ 2D của Anten Dipole theo chiều dài L](images/fig01_phan_bo_dong_va_do_thi_dipole.png)

Hãy quan sát thật kỹ **Hình 1** ở trên — toàn bộ bí mật của anten Dipole nằm gói gọn trong 4 cột này:
- **Cột 1 ($L = \lambda/10$):** Sợi dây ngắn quá, đường cong sin gần như thẳng tắp thành **hình tam giác**. Đồ thị bức xạ hình số 8 béo tròn (trong 3D giống chiếc bánh rán Donut).
- **Cột 2 ($L = \lambda/2$):** Chiều dài vàng! **Bụng dòng ($I_{\max}$)** nằm đúng ngay tại khe cấp nguồn ở giữa, toàn bộ dòng điện trên cả 2 cánh đều chảy **cùng một chiều** ($I > 0$) → cộng hưởng siêu đẹp!
- **Cột 3 ($L = \lambda$):** Tai nạn ở cổng nguồn! Vì mỗi cánh dài $\lambda/2$, dòng điện đi từ đầu hở về giữa đúng nửa chu kỳ hình sin → **về tới giữa thì $I(0) = 0$ (nút dòng)!** Đồ thị búp sóng thon hơn ($D_0 = 2.411$, $3.82\text{ dBi}$) nhưng cực khó cấp nguồn ở giữa vì $R_{in} = R_{rad}/\sin^2(\pi) \to \infty$!
- **Cột 4 ($L = 1.5\lambda$):** Khi dây dài hơn $1.25\lambda$, trên **cùng một cánh dây** xuất hiện đoạn **dòng chảy ngược chiều ($I < 0$, màu tím)**! Đoạn dòng ngược này phát sóng **ngược pha** triệt tiêu một phần sóng ở phương ngang $\theta = 90^\circ$ và làm búp sóng chính **bị chẽ ra 6 cánh** (3 cánh mỗi bên, cực đại chéo ở $\theta = 42.6^\circ$ và $137.4^\circ$).

### 2.2. Vì sao anten quá nhỏ lại kém hiệu suất thảm hại?

![Cuộc đua giữa R_rad và R_L và so sánh 3 cỡ Dipole](images/fig02_dipole_nho_vs_nua_buoc_song.png)

Hãy nhìn **Hình 2A** và dùng ví dụ đời thường **bóng đèn phát sáng vs dây tỏa nhiệt**:
- Điện trở anten gồm 2 phần nối tiếp: **$R_{rad}$** (phần biến điện thành **sóng bay đi**) và **$R_L$** (điện trở thuần của dây đồng, biến điện thành **nhiệt nóng**).
- Hiệu suất bức xạ của dây dẫn:
  $$e_{cd} = \frac{R_{rad}}{R_{rad} + R_L}$$
- Khi bạn **cắt ngắn sợi dây anten** (giữ nguyên tần số $f$, tức giảm $L/\lambda$):
  - Điện trở tỏa nhiệt giảm **bậc 1**: $R_L \propto L$ (dây ngắn đi 2 lần → $R_L$ giảm 2 lần).
  - Nhưng điện trở bức xạ lại tụt theo **bình phương**: $R_{rad} \propto L^2$ (dây ngắn đi 2 lần → $R_{rad}$ tụt **4 lần**!).
- Kết quả: Khi $L \to 0$, $R_{rad}$ lao xuống 0 nhanh hơn $R_L$ rất nhiều $\implies$ **$e_{cd} \to 0\%$!** Điện năng bạn bơm vào gần như chỉ làm **ấm sợi dây**, sóng bay ra ngoài vô cùng ít!

### 2.3. Công thức chuẩn cho 3 cỡ Dipole & Giới hạn áp dụng

#### (a) Dipole điện nguyên tố (Infinitesimal / Hertz Dipole — $L \ll \lambda$, dòng ĐỀU $I_0$)
Dùng làm "viên gạch lý thuyết" để tích phân cho mọi anten khác (giả sử dòng điện trên cả đoạn dây ngắn đều nhau $= I_0$):
- **Trường xa:**
  $$E_\theta \approx \frac{j\eta k I_0 L e^{-jkr}}{4\pi r} \sin\theta, \qquad H_\phi \approx \frac{E_\theta}{\eta}$$
- **Điện trở bức xạ:** $R_{rad} \approx 80\pi^2 \left(\dfrac{L}{\lambda}\right)^2\ (\Omega)$
- **Độ định hướng:** $D_0 = 1.5$ ($1.76\text{ dBi}$)
- **Diện tích hiệu dụng cực đại:** $A_{em} = \dfrac{\lambda^2}{4\pi} D_0 = \dfrac{3\lambda^2}{8\pi} \approx 0.119\lambda^2$
- **Giới hạn áp dụng:** Chỉ đúng khi $L \le \lambda/50$ (và cần có hai quả cầu tích điện ở 2 đầu mới giữ được dòng đều).

#### (b) Dipole nhỏ thực tế (Short Dipole — $L < \lambda/10$, dòng TAM GIÁC)
Với dây mảnh thực tế hở 2 đầu, dòng điện bắt buộc bằng 0 ở 2 đầu nên có dạng **tam giác** (dòng trung bình chỉ còn $\mathbf{I_0/2}$!):
- **Dòng giảm $\frac{1}{2}$ $\implies$ Biên độ trường $\vec{E}$ giảm $\frac{1}{2}$ $\implies$ Công suất & $R_{rad}$ giảm $\left(\frac{1}{2}\right)^2 = \frac{1}{4}$!**
- **Điện trở bức xạ:**
  $$\boxed{R_{rad} \approx 20\pi^2 \left(\frac{L}{\lambda}\right)^2\ (\Omega)}$$
- **Độ định hướng:** Vẫn $D_0 = 1.5$ ($1.76\text{ dBi}$), đồ thị vẫn $\propto \sin\theta$.
- **Giới hạn áp dụng:** Áp dụng tốt khi $L < \lambda/10$ (sai số tăng dần nếu $L$ vượt $\lambda/10$). **Bẫy kinh điển:** Rất nhiều bạn nhầm lấy công thức $80\pi^2$ cho dây thực tế không có đĩa nạp đầu → sai gấp 4 lần!

#### (c) Dipole chiều dài bất kỳ $L$ (Thin Finite-Length Dipole)
Tích phân từ dòng sóng đứng hình sin $I(z) = I_0\sin[k(L/2 - |z|)]$:
$$E_\theta = \frac{j\eta I_0 e^{-jkr}}{2\pi r} \cdot \frac{\cos\!\left(\frac{kL}{2}\cos\theta\right) - \cos\!\left(\frac{kL}{2}\right)}{\sin\theta}$$
Điện trở bức xạ quy về **bụng dòng** là $R_{rad}$, còn điện trở **nhìn vào cổng feed ở chính giữa** (nơi dòng là $I_{in} = I_0\sin(kL/2)$) là:
$$\boxed{R_{in} = \frac{R_{rad}}{\sin^2\!\left(\frac{kL}{2}\right)}}$$
*(Vì công suất không đổi: $\frac{1}{2}|I_{in}|^2 R_{in} = \frac{1}{2}|I_0|^2 R_{rad}$!)*

#### (d) Dipole nửa bước sóng ($L = \lambda/2$ — "Vua của các anten dây")
Thay $kL/2 = \pi/2$ vào công thức trên:
- **Biểu thức trường xa:**
  $$E_\theta = \frac{j\eta I_0 e^{-jkr}}{2\pi r} \cdot \frac{\cos\!\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}$$
  *(Mẹo nhớ: Dạng đồ thị gần giống $\sin\theta$ nhưng hơi dẹt hơn một chút ở phương ngang $\theta = 90^\circ$!)*
- **Độ định hướng:** **$D_0 = 1.643$ ($2.15\text{ dBi}$)** *(tính lý tưởng dây cực mảnh cho $1.641$; sách Balanis/ET3280 chuẩn hóa $1.643$ — $2.15\text{ dBi}$)*.
- **Diện tích hiệu dụng cực đại:** $A_{em} = \dfrac{1.643}{4\pi}\lambda^2 \approx \mathbf{0.13\lambda^2}$.
- **Trở kháng vào ở $L = 0.500\lambda$:** **$Z_{in} = 73 + j42.5\ \Omega$**.
  - Lưu ý phần ảo **$+j42.5\ \Omega$** dương nghĩa là anten còn **hơi có tính cảm kháng** (hơi "dài" về mặt điện!).
  - **Mẹo thực chiến của kỹ sư RF:** Nếu **rút ngắn nhẹ** dây dipole xuống còn **$L \approx 0.47\text{–}0.48\lambda$** (rút khoảng $4\%\text{–}6\%$), phần cảm kháng tự triệt về **$X_{in} = 0\ \Omega$** (đạt **cộng hưởng thuần trở**!), lúc đó **$R_{in} \approx 70\ \Omega$** (ghép cáp $75\ \Omega$ truyền hình gần như tuyệt đối, ghép cáp $50\ \Omega$ vẫn đạt $S_{11} \approx -15.6\text{ dB}$!).

### 2.4. Bảng tổng hợp so sánh 4 cấu hình Dipole

| Loại / Chiều dài $L$ | Phân bố dòng | $R_{rad}$ / $Z_{in}$ tại giữa | $D_0$ (lần / dBi) | Đặc điểm & lưu ý thiết kế |
| :--- | :--- | :--- | :---: | :--- |
| **Dipole điện** ($L \ll \lambda$) | Đều $I_0$ | $R_{rad} = 80\pi^2(L/\lambda)^2$ | $1.50$ ($1.76$) | Mô hình lý thuyết, viên gạch xây công thức |
| **Dipole nhỏ** ($L < \lambda/10$) | Tam giác | $R_{rad} = 20\pi^2(L/\lambda)^2$ | $1.50$ ($1.76$) | $R_{rad}$ giảm 4 lần, $e_{cd}$ thấp vì $R_{rad} \propto L^2$ |
| **Dipole $\lambda/2$** ($L = 0.5\lambda$) | Nửa chu kỳ sin | $Z_{in} = 73 + j42.5\ \Omega$ | $1.643$ ($2.15$) | Cắt ngắn còn **$0.47\text{–}0.48\lambda$** để $X_{in}=0, R_{in}\approx 70\ \Omega$ |
| **Dipole $\lambda$** ($L = 1.0\lambda$) | 2 nửa sin ($I(0)=0$) | $R_{in} \to \infty$ (nút dòng!) | $2.411$ ($3.82$) | Rất khó cấp nguồn ở chính giữa |
| **Dipole $1.5\lambda$** | Đảo chiều trên 1 cánh | Thay đổi mạnh | $2.226$ ($3.48$) | Búp sóng chính **bị chẽ 6 cánh** ($\theta_{\max} = 42.6^\circ$) |

---

## PHẦN 3. LÝ THUYẾT ẢNH: "TẤM GƯƠNG THẦN" PEC vs PMC
*(Bám sát Slide ET3280 Chương 3, trang 36–54)*

### 3.1. Hình dung đời thường
Khi bạn đứng trước gương, bạn không thấy ánh sáng đi xuyên qua tường sau gương — ánh sáng bật ngược trở lại khiến bạn **tưởng như có một người giống hệt đang đứng sau gương**.
Trong kỹ thuật anten, **mặt phẳng đất kim loại dẫn điện hoàn hảo PEC ($\sigma = \infty$)** cũng đóng vai trò như một **tấm gương thần**:
- Để tính sóng ở nửa không gian phía trên mặt kim loại, bạn được phép **gỡ bỏ hoàn toàn tấm kim loại**, miễn là đặt một **nguồn ẢNH (Image)** đối xứng phía dưới sao cho trên mặt gương cũ **điện trường tiếp tuyến $E_{\text{tan}} = 0$**!

### 3.2. Bảng 4 ô quy tắc soi gương PEC vs PMC

![Bảng 4 ô quy tắc soi gương PEC vs PMC và ảnh hưởng độ cao h đối với Dipole ngang](images/fig03_guong_than_PEC_va_chieu_cao_h.png)

Hãy nhớ **quy luật vàng** nhìn vào **Hình 3A**:
- Với **mặt kim loại thật PEC** ($\sigma = \infty$, bắt buộc **$E_{\text{tan}} = 0$**):
  - **Dòng điện ĐỨNG ($\perp$ mặt PEC):** Nguồn ảnh **CÙNG CHIỀU** ($\uparrow$ trên, $\uparrow$ dưới)! Lý do: thành phần $E_{\text{tan}}$ của dòng đứng ở sát mặt đất đối nhau tự triệt tiêu $\implies E_{\text{tan}} = 0$, còn theo phương ngang chúng **cộng hưởng gấp đôi**!
  - **Dòng điện NGANG ($\parallel$ mặt PEC):** Nguồn ảnh **NGƯỢC CHIỀU** ($\rightarrow$ trên, $\leftarrow$ dưới)! Lý do: để điện trường tiếp tuyến ngay trên mặt gương cộng lại $= 0$, dòng ảnh phải chạy ngược lại!
- Với **mặt từ dẫn hoàn hảo PMC** ($\sigma_m = \infty$, bắt buộc **$H_{\text{tan}} = 0$** — không có sẵn trong tự nhiên, nhưng kỹ sư chế tạo bằng **siêu vật liệu AMC/EBG**!):
  - Quy tắc **ngược lại hoàn toàn**: dòng **ngang** có ảnh **CÙNG CHIỀU**, còn dòng **đứng** có ảnh **NGƯỢC CHIỀU**! *(Chính vì thế bề mặt AMC được dùng để đặt anten phẳng sát lưng mà vẫn bức xạ mạnh!)*

> **Ghi chú nhanh cho nguồn từ $\vec{M}$:** Với nguồn dòng từ $\vec{M}$, dấu ảnh ngược với nguồn dòng điện $\vec{J}$: trên PEC, dòng từ **ngang** có ảnh **cùng chiều** ($\rightarrow$ trên, $\rightarrow$ dưới — giải thích vì sao **anten khe / patch vi dải** nằm sát mặt đất kim loại vẫn bức xạ rất tốt!).

### 3.3. Tính toán trường xa & Cảnh báo sống còn về độ cao $h$

Đặt một dipole nhỏ cách mặt phẳng đất **PEC vô hạn** một độ cao $h$ (sóng từ nguồn thật và nguồn ảnh cách nhau một khoảng **$d = 2h$**):

1. **Dipole ĐỨNG (vuông góc PEC):**
   - Ảnh **cùng chiều** $\implies$ Hệ số dãy (Array Factor):
     $$AF_{\text{đứng}}(\theta) = 2\cos(kh\cos\theta)$$
   - Tại phương ngang ($\theta = 90^\circ$): $\cos\theta = 0 \implies AF = 2\cos(0) = \mathbf{2}$ (luôn **cộng hưởng cực đại** sát mặt đất bất kể $h$!).
   - Số búp sóng ở nửa không gian trên xấp xỉ: $N_{\text{búp}} \approx \dfrac{2h}{\lambda} + 1$.

2. **Dipole NGANG (song song PEC):**
   - Ảnh **ngược chiều** (bị **lật pha $180^\circ$**!) $\implies$ Hệ số dãy:
     $$\boxed{AF_{\text{ngang}}(\theta) = 2j\sin(kh\cos\theta) \implies |AF_{\text{ngang}}(\theta)| = 2|\sin(kh\cos\theta)|}$$
   - Hãy nhìn **Hình 3B** (so sánh cùng một thang đo biên độ `[0 → 2.0]` ở mặt phẳng vuông góc sợi dây):
     - **Khi dán sát mặt kim loại ($h = \lambda/20$):** $kh = \pi/10 \implies$ biên độ cực đại chỉ còn $2\sin(\pi/10) = 0.618$ (tụt **$-10.2\text{ dB}$ công suất**!). Nếu $h \to 0$, sóng từ ảnh ngược **triệt tiêu sạch 100%** sóng từ dây thật! *(Đây là lỗi số 1 của người mới khi dán anten dipole/PCB lên vỏ sắt hoặc nóc xe!)*
     - **Khi đặt ở độ cao vàng ($h = \lambda/4$):** Kiểm tra **tổng độ lệch pha** cho sóng bắn thẳng lên trời ($\theta = 0^\circ$):
       - Pha do **ảnh ngược chiều** trên PEC: $\Delta\phi_{\text{ảnh}} = 180^\circ$.
       - Pha do **quãng đường đi xuống + bật lên** ($2h = 2 \cdot \frac{\lambda}{4} = \frac{\lambda}{2}$): $\Delta\phi_{\text{đường}} = k \cdot (2h) = \frac{2\pi}{\lambda}\cdot\frac{\lambda}{2} = \pi = 180^\circ$.
       - **Tổng độ lệch pha:** $180^\circ + 180^\circ = \mathbf{360^\circ}$ $\implies$ **ĐỒNG PHA CỘNG HƯỞNG TUYỆT ĐỐI**, $|AF(0^\circ)| = 2\sin(\pi/2) = \mathbf{2.0}$ (bắn thẳng lên trời cực mạnh!).
     - **Khi nâng quá cao ($h = \lambda$):** Quãng đường $2h = 2\lambda$ tạo ra **điểm không (NULL)** ngay tại $\theta = 0^\circ$ ($2\sin(2\pi) = 0$) và tách thành **$2h/\lambda = 2$ búp chính mỗi bên** (ở $\theta \approx 41.4^\circ$ và $75.5^\circ$)!

---

## PHẦN 4. ANTEN ĐƠN CỰC (MONOPOLE $\lambda/4$ TRÊN MẶT ĐẤT PEC)
*(Bám sát Slide ET3280 Chương 3, trang 47–51)*

![Anten Monopole λ/4 so sánh với Dipole λ/2 và hiệu ứng mặt phẳng đất hữu hạn](images/fig04_monopole_vs_dipole_va_GND_huu_han.png)

### 4.1. Phép biến hình tuyệt diệu
Nhìn **Hình 4A**: ta lấy một **Dipole $\lambda/2$** dựng đứng, **đặt một tấm gương kim loại PEC vô hạn cắt ngang chính giữa bụng dòng**, rồi **vứt bỏ hoàn toàn nửa dây bên dưới**!
- Nửa dây thật phía trên chỉ cần dài **$L_{\text{mono}} = \frac{L_{\text{dipole}}}{2} = \frac{\lambda}{4}$**.
- Tấm gương PEC sẽ tự động sinh ra một **ảnh ảo dài $\lambda/4$ cùng chiều** phía dưới $\implies$ **trường điện từ ở toàn bộ nửa không gian trên ($z \ge 0$) GIỐNG HỆT Dipole $\lambda/2$!**

### 4.2. Ba Công Thức Vàng của Monopole $\lambda/4$ (phải thuộc nằm lòng!)

Với **cùng một dòng điện kích thích $I_0$** và mặt phẳng đất **PEC vô hạn**:
1. **Công suất bức xạ giảm 2 lần** (chỉ bức xạ ở nửa trên $z \ge 0$, nửa dưới bằng 0):
   $$P_{rad,\text{mono}} = \frac{1}{2} P_{rad,\text{dipole}}$$
2. **Điện trở bức xạ & Trở kháng vào chia 2 lần:**
   $$\boxed{R_{rad,\text{mono}} = \frac{1}{2} R_{rad,\text{dipole}} \approx 36.5\ \Omega}$$
   $$\boxed{Z_{in,\text{mono}} = \frac{1}{2} Z_{in,\text{dipole}} \approx 36.5 + j21.25\ \Omega}$$
   *(Khi rút ngắn nhẹ còn **$L \approx 0.235\text{–}0.24\lambda$** để cộng hưởng thuần trở $X_{in}=0$: $R_{in} \approx 36.5\ \Omega$ — gần với cáp chuẩn $50\ \Omega$ hơn Dipole rất nhiều!)*
3. **Độ định hướng NHÂN 2 lần (tăng $+3.01\text{ dB}$):**
   Vì toàn bộ sóng bị ép vào **nửa không gian trên** nên góc khối búp sóng giảm một nửa ($\Omega_{A,\text{mono}} = \Omega_{A,\text{dipole}}/2$):
   $$\boxed{D_{0,\text{mono}} = 2 \cdot D_{0,\text{dipole}} = 2 \times 1.643 = 3.286 \quad (\mathbf{5.17\text{ dBi}},\text{ tăng } +3.01\text{ dB})}$$

> **Kiểm tra độ hợp lý (Sanity Check) kiểu kỹ sư:** Nhiều bạn bị nhầm tưởng *"cắt mất 1 nửa dây thì Gain/Directivity phải giảm 2 chứ?"*. **SAI!** Hãy nhớ phép ẩn dụ **chiếc đèn pin**: năng lượng chỉ tập trung vào 1 nửa bầu trời (không rò xuống đất) thì độ sáng ở nửa bầu trời đó phải **mạnh gấp đôi ($+3.01\text{ dB}$)**!

### 4.3. Từ sách giáo khoa ra thực tế: Mặt phẳng đất hữu hạn & Balun
Trong thực tế thiết kế anten trên **bo PCB nhỏ, nóc xe ô tô hay vỏ UAV**, ta không bao giờ có tấm kim loại vô hạn:
1. **Hiệu ứng mặt phẳng đất hữu hạn (Hình 4C):**
   - Mặt đất lý tưởng vô hạn: búp sóng cực đại nằm **sát ngang chân trời** ($\theta = 90^\circ$), bên dưới đất không có sóng.
   - Mặt đất hữu hạn (cỡ $\sim \lambda$ hoặc nhỏ hơn): sóng nhiễu xạ ở mép tấm kim loại làm **búp sóng chính bị NGẨNG LÊN TRỜI** (thường ngẩng $20^\circ\text{–}35^\circ$ so với mặt ngang!), đồng thời **rò ra búp sau phía dưới** và **trở kháng vào bị trôi lệch** (kèm giảm $D_0$ cực đại)!
   - Quy tắc thiết kế nhanh: cố gắng giữ bán kính mặt đất GND xung quanh monopole ít nhất **$\ge \lambda/4$**.
2. **Tại sao nối cáp đồng trục $50\ \Omega$ cho Dipole cần Balun còn Monopole thì không bắt buộc?**
   - **Dipole là tải cân bằng (Balanced):** hai cánh dây giống hệt nhau, dòng trên hai cánh phải bằng độ lớn và ngược pha ở cổng feed.
   - **Cáp đồng trục là đường truyền không cân bằng (Unbalanced):** lõi trong chạy bên trong vỏ bọc ngoài chống nhiễu.
   - Nếu nối thẳng Dipole vào cáp đồng trục, sẽ xuất hiện **dòng rò chạy dọc mặt ngoài vỏ bọc cáp** làm méo đồ thị bức xạ và trôi tần số $\implies$ bắt buộc phải có bộ **Balun** (*BALanced-to-UNbalanced*).
   - Với **Monopole**, chính mặt đất kim loại PEC được hàn thẳng vào **vỏ ngoài cáp đồng trục** (không cân bằng nối thẳng không cân bằng!) nên không bắt buộc phải có Balun.

---

## PHẦN 5. BA VÍ DỤ MẪU TỪNG BƯỚC (ĐÃ KIỂM CHỨNG BẰNG PYTHON)

### Ví dụ 1 (Siêu dễ — Tránh bẫy $20\pi^2$ vs $80\pi^2$):
Một anten Dipole dây mảnh ngắn dài **$L = 5\text{ cm}$** (phân bố dòng **tam giác**) hoạt động ở tần số **$f = 300\text{ MHz}$**, có điện trở tổn hao dây **$R_L = 0.5\ \Omega$**.  
**(a)** Kiểm tra điều kiện dipole nhỏ. **(b)** Tính $R_{rad}$ và hiệu suất bức xạ $e_{cd}$ (%). **(c)** Nếu ai đó nhầm dùng công thức dòng đều ($80\pi^2$), kết quả sai khác thế nào?

**Lời giải từng bước:**
- **Bước 1 — Đổi đơn vị & tính bước sóng:**
  $$\lambda = \frac{c}{f} = \frac{3\times 10^8\ \text{m/s}}{300\times 10^6\ \text{Hz}} = 1.0\ \text{m} = 100\ \text{cm}$$
  $$L = 5\ \text{cm} = 0.05\ \text{m} \implies \frac{L}{\lambda} = \frac{0.05}{1.0} = 0.05 < 0.1 \quad \checkmark\ (\text{Thỏa điều kiện dipole nhỏ } L < \lambda/10!)$$
- **Bước 2 — Tính $R_{rad}$ và $e_{cd}$ với dòng tam giác:**
  $$R_{rad} \approx 20\pi^2 \left(\frac{L}{\lambda}\right)^2 = 20 \times (3.14159)^2 \times (0.05)^2 = 0.493\ \Omega$$
  $$e_{cd} = \frac{R_{rad}}{R_{rad} + R_L} = \frac{0.493}{0.493 + 0.500} = 0.4967 \approx \mathbf{49.7\%}$$
  *(Hơn một nửa công suất bị đốt nóng trên dây đồng — thấy rõ nhược điểm của anten nhỏ điện!)*
- **Bước 3 — Kiểm tra bẫy dòng đều:**
  Nếu nhầm dùng $80\pi^2(L/\lambda)^2$, ta ra $R_{rad,\text{đều}} = 1.974\ \Omega$ (**gấp 4 lần** thực tế!) và tưởng nhầm hiệu suất rất cao ($\approx 79.8\%$). Đây là lỗi cực kỳ hay bị trừ điểm khi đi thi!

---

### Ví dụ 2 (Trung bình — Thiết kế Dipole $\lambda/2$ Wi-Fi $2.4\text{ GHz}$):
Thiết kế một anten **Dipole nửa bước sóng** dùng cho chuẩn Wi-Fi **$f = 2.4\text{ GHz}$** nối với cáp đồng trục $Z_0 = 50\ \Omega$.  
**(a)** Tính chiều dài lý thuyết $L = \lambda/2$ và chiều dài thực tế khi rút ngắn về $0.475\lambda$ (theo **mm**).  
**(b)** So sánh $S_{11}$ (dB) và $\text{VSWR}$ ở hai trường hợp: $Z_{in} = 73 + j42.5\ \Omega$ (chưa rút ngắn) và $Z_{in} = 70 + j0\ \Omega$ (đã rút ngắn cộng hưởng).

**Lời giải từng bước:**
- **Bước 1 — Tính bước sóng & chiều dài:**
  $$\lambda = \frac{3\times 10^8}{2.4\times 10^9} = 0.125\ \text{m} = 125.0\ \text{mm}$$
  - Lý thuyết: $L = 0.5\,\lambda = \mathbf{62.50\ \text{mm}}$.
  - Thực tế cộng hưởng: $L_{\text{res}} = 0.475\,\lambda = \mathbf{59.38\ \text{mm}}$ (mỗi cánh dài khoảng $29.7\ \text{mm}$).
- **Bước 2 — Trường hợp chưa rút ngắn ($Z_{in} = 73 + j42.5\ \Omega$):**
  $$\Gamma = \frac{Z_{in} - Z_0}{Z_{in} + Z_0} = \frac{23 + j42.5}{123 + j42.5} \implies |\Gamma| = \frac{\sqrt{23^2 + 42.5^2}}{\sqrt{123^2 + 42.5^2}} = \frac{48.32}{130.14} = \mathbf{0.3713}$$
  $$S_{11} = 20\log_{10}(0.3713) = \mathbf{-8.60\ \text{dB}} \quad (\text{Chưa đạt chuẩn } -10\text{ dB!}), \qquad \text{VSWR} = \frac{1 + 0.3713}{1 - 0.3713} = \mathbf{2.18}$$
- **Bước 3 — Trường hợp đã rút ngắn cộng hưởng ($Z_{in} = 70\ \Omega$):**
  $$|\Gamma| = \left|\frac{70 - 50}{70 + 50}\right| = \frac{20}{120} = \mathbf{0.1667}$$
  $$S_{11} = 20\log_{10}(0.1667) = \mathbf{-15.56\ \text{dB}} \quad (\text{Đạt rất tốt!}), \qquad \text{VSWR} = \frac{1 + 0.1667}{1 - 0.1667} = \mathbf{1.40}$$
  *(Chỉ cần cắt bớt ~3 mm dây mà $S_{11}$ cải thiện gần $7\text{ dB}$!)*

---

### Ví dụ 3 (Thực chiến / Phỏng vấn Viettel — Monopole IoT & Gương PEC):
**(a)** Tính chiều dài lý thuyết ($\lambda/4$) và chiều dài cộng hưởng thực tế ($0.2375\lambda$) của anten roi **Monopole** cho mạch IoT LoRa ở tần số **$f = 433\text{ MHz}$**.  
**(b)** Một kỹ sư muốn đặt một anten **Dipole ngang** trước một tấm phản xạ kim loại phẳng (PEC) cho trạm **1.8 GHz** để bức xạ vuông góc khỏi mặt tấm phản xạ. Cần đặt khoảng cách tối ưu $h_{\text{opt}}$ bằng bao nhiêu mm? Nếu lắp sai, dán sát cách mặt tấm phản xạ chỉ $h = \lambda/20$, cường độ sóng bị suy hao mất bao nhiêu dB so với mức tối ưu?

**Lời giải từng bước:**
- **Phần (a) — Monopole LoRa $433\text{ MHz}$:**
  $$\lambda = \frac{3\times 10^8}{433\times 10^6} = 0.6928\ \text{m} = 69.28\ \text{cm}$$
  - Lý thuyết: $L = \lambda/4 = 69.28 / 4 = \mathbf{17.32\ \text{cm}}$.
  - Cộng hưởng thực tế ($0.2375\lambda$): $L_{\text{res}} = 0.2375 \times 69.28 = \mathbf{16.45\ \text{cm}}$.
  *(Đó là lý do anten roi 433 MHz ngoài đời thường dài khoảng 16.5 cm!)*
- **Phần (b) — Dipole ngang trên PEC ở $1.8\text{ GHz}$:**
  $$\lambda = \frac{3\times 10^8}{1.8\times 10^9} = 0.16667\ \text{m} = 166.67\ \text{mm}$$
  - Khoảng cách tối ưu: $h_{\text{opt}} = \lambda/4 = 166.67 / 4 = \mathbf{41.67\ \text{mm}}$.
  - Khi đặt sát $h = \lambda/20 = 8.33\ \text{mm}$: ở hướng thẳng đứng $\theta = 0^\circ$, $|AF| = 2\sin(2\pi \times 0.05) = 2\sin(18^\circ) = 0.618$, trong khi ở $h_{\text{opt}}$ là $2.000$.
  - Tỉ số suy hao công suất:
    $$20\log_{10}\!\left(\frac{0.618}{2.000}\right) = 20\log_{10}(0.309) = \mathbf{-10.20\ \text{dB}}$$
    *(Mất hơn **90% công suất** sóng chỉ vì dán anten quá sát mặt kim loại!)*

---

## PHẦN 6. CHECKLIST NHẮC BẪY TRƯỚC KHI LÀM ĐỀ KIỂM TRA

- [ ] **Bẫy đổi đơn vị:** Luôn quy về hệ mét (hoặc cùng đơn vị $L$ và $\lambda$ khi tính tỉ số $L/\lambda$), $1\ \text{GHz} = 10^9\ \text{Hz}$, $1\ \text{MHz} = 10^6\ \text{Hz}$, $1\ \text{m} = 100\ \text{cm} = 1000\ \text{mm}$.
- [ ] **Bẫy hệ số $R_{rad}$:** Dòng đều dùng $80\pi^2(L/\lambda)^2$; dây ngắn thực tế (dòng **tam giác**) dùng **$20\pi^2(L/\lambda)^2$** (giảm 4 lần!).
- [ ] **Bẫy dBi vs lần:** $D(\text{dBi}) = 10\log_{10} D(\text{lần})$; nhân đôi $D_0$ tương ứng **$+3.01\text{ dB}$**, còn tỉ số biên độ điện trường đổi sang dB dùng **$20\log_{10}$**!
- [ ] **Bẫy gương PEC:** Dòng **đứng** → ảnh **cùng chiều**; dòng **ngang** → ảnh **ngược chiều** (phải cách $\lambda/4$!).
- [ ] **Bẫy Monopole vs Dipole:** Monopole $\lambda/4$ trên PEC vô hạn có $Z_{in} \div 2$, $R_{rad} \div 2$, $D_0 \times 2$!

---
*👉 Khi đã đọc kỹ lý thuyết và tự bấm lại 3 ví dụ trên, hãy mở file `Bai_05_DeKiemTra.md` để tự làm bài kiểm tra thang 10 điểm (không xem tài liệu!).*

---

## 8. 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến Lab/Viettel (Giải góc búp, Bẫy cáp VNA PCB nhỏ, AMC & Folded Dipole)

*(Bổ sung trực tiếp sau đánh giá Vòng 1 — 8.50/10.0 — nhằm bịt kín 3 lỗ hổng thực chiến thường bị hỏi xoáy khi phỏng vấn kỹ sư RF/Anten tại Viettel và khi đo thực tế trong phòng Lab VNA!)*

![Gỡ rối thực chiến Lab/Viettel: Giải góc búp, Bẫy cáp VNA PCB nhỏ, AMC & Folded Dipole](./images/fix05_giai_goc_bup_AMC_va_FoldedDipole.png)

### 8.1. Gỡ rối Lỗ hổng 1 — Bẫy đo VNA với Monopole trên PCB nhỏ (< λ/4)
- **Hiểu nhầm hay gặp:** *"Monopole nối vỏ cáp đồng trục thẳng vào GND nên KHÔNG BAO GIỜ cần Balun."*
- **Sự thật tại Lab VNA:** Điều đó **chỉ đúng khi mặt phẳng đất PEC rất rộng ($> \lambda$)**! Khi bạn gắn Monopole $\lambda/4$ lên **bo PCB nhỏ (cạnh mass $< \lambda/4$)**, mặt mass không đủ lớn để chứa hết dòng ảnh đối xứng $\implies$ **dòng RF rò ngược ra mặt ngoài vỏ bọc cáp đồng trục VNA**, biến chính sợi dây cáp đo thành **nửa dưới bất đắc dĩ của anten Dipole**!
  - Hệ quả: Hễ bạn đưa tay lại gần hoặc chạm vào sợi cáp VNA là đường $S_{11}$ và tần số cộng hưởng **nhảy loạn xạ**, đồ thị bức xạ bị méo hoàn toàn so với sản phẩm khi rút cáp đo!
- **2 Biện pháp phần cứng bắt buộc tại Lab:**
  1. **Gắn chuỗi hạt Ferrite (Ferrite Beads / Common-Mode Choke)** bao quanh sát phía sau đầu nối cáp VNA (tạo trở kháng đồng pha $Z_{\text{choke}}$ rất lớn để chặn đứng dòng rò trên vỏ cáp).
  2. **Lồng ống đồng Sleeve Balun (còn gọi là ống Bazooka $\lambda/4$)** đồng trục quanh vỏ cáp (một đầu hàn ngắn mạch vào vỏ cáp cách đầu nối đúng $\lambda/4$, đầu kia hở mạch hướng về anten $\implies$ đoạn đường truyền $\lambda/4$ biến ngắn mạch thành **hở mạch $Z \to \infty$** ngay tại điểm cấp nguồn, khóa chặt dòng rò!).

---

### 8.2. Gỡ rối Lỗ hổng 2 — Băm nhỏ 3 bước giải chính xác góc cực đại $\theta_{\max}$ & góc mù $\theta_{\text{null}}$

Khi đặt Dipole phía trên mặt phẳng đất PEC vô hạn ở độ cao $h$, ta xét nửa không gian trên **$0^\circ \le \theta \le 90^\circ$** (vì $\theta$ đo từ trục thẳng đứng $+z$ hướng lên trời nên **$0 \le \cos\theta \le 1$**). Đặt $kh = 2\pi(h/\lambda)$:

- **Bước 1 — Chọn đúng hàm hệ số ảnh:**
  - **Dipole NGANG trên PEC:** $|AF(\theta)| = |2\sin(kh\cos\theta)|$
    - Cực đại ($|AF| = 2$): $kh\cos\theta = \frac{\pi}{2} + m\pi \implies \boxed{\cos\theta_{\max} = \dfrac{2m+1}{4(h/\lambda)}}$
    - Góc mù / NULL ($|AF| = 0$): $kh\cos\theta = n\pi \implies \boxed{\cos\theta_{\text{null}} = \dfrac{n}{2(h/\lambda)}}$
  - **Dipole ĐỨNG trên PEC:** $|AF(\theta)| = |2\cos(kh\cos\theta)|$
    - Cực đại ($|AF| = 2$): $kh\cos\theta = m\pi \implies \boxed{\cos\theta_{\max} = \dfrac{m}{2(h/\lambda)}}$
    - Góc mù / NULL ($|AF| = 0$): $kh\cos\theta = \frac{\pi}{2} + n\pi \implies \boxed{\cos\theta_{\text{null}} = \dfrac{2n+1}{4(h/\lambda)}}$
- **Bước 2 — Lần lượt thử các số nguyên $m, n = 0, 1, 2, \dots$** và **CHỈ GIỮ** những nghiệm thỏa mãn $0 \le \cos\theta \le 1$.
- **Bước 3 — Bấm máy $\theta = \arccos(\dots)$** để ra chính xác góc theo độ (nhớ đổi máy tính sang chế độ `DEG`!). *(Lưu ý: với Dipole đứng, toàn phần bức xạ còn nhân thêm yếu tố phần tử $\sin\theta$ nên tại $\theta = 0^\circ$ dù $|AF_{\text{đứng}}|$ có cực đại thì bức xạ tổng vẫn $= 0$.)*

---

### 8.3. Gỡ rối Lỗ hổng 3 — Ba vũ khí kỹ sư thực chiến cho Dipole

1. **Đặt Dipole ngang siêu sát mặt kim loại ($h \approx 0.05\lambda$) bằng bề mặt giả từ AMC / EBG:**
   - Mặt kim loại thật **PEC** có pha phản xạ **$180^\circ$** (ảnh ngang ngược chiều) nên muốn cộng hưởng bắt buộc phải cách mặt tôn tới **$h = \lambda/4$** (quá dày cho UAV, điện thoại, áo giáp hay radar phẳng!).
   - Kỹ sư khắc các ô vuông nhỏ lặp lại (**siêu vật liệu AMC — Artificial Magnetic Conductor / EBG**) trên bo PCB để **giả lập mặt từ dẫn PMC** trong dải tần làm việc: **pha phản xạ bằng $0^\circ$** (ảnh ngang **cùng chiều!**) $\implies$ đặt Dipole ngang sát chỉ **$h \approx 0.05\lambda$** mà sóng vẫn cộng hưởng rực rỡ, không bị triệt tiêu!
2. **Mở rộng băng thông Dipole (từ ~10% lên 40%–100%):**
   - Dây mảnh ($L/d$ lớn) có độ phẩm chất $Q$ cao → băng thông hẹp ($\sim 8\text{–}10\%$).
   - Muốn **mở rộng băng thông**: **tăng đường kính dây dẫn** (giảm tỉ số $L/d$ — gọi là *dipole ống béo / fat dipole*), hoặc loe rộng cánh thành **hình nón kép (Biconical)** / **cánh bướm (Bow-tie)** để giảm mạnh độ nhạy tần số của phần ảo $X_{in}$!
3. **Dipole gập (Folded Dipole) — nâng trở kháng lên 4 lần ($\sim 292\text{–}300\ \Omega$):**
   - Cấu tạo gồm **2 thanh dây $\lambda/2$ song song nối kín hai đầu** (nhìn hình C2 trên ảnh `fix05`), chỉ cấp nguồn vào giữa 1 thanh.
   - Hai thanh dẫn song song chia đôi dòng điện: mỗi thanh mang dòng $I_1 = I/2$, nhưng 2 thanh cùng chiều nằm cực sát nhau nên **tổng dòng bức xạ vẫn là $I/2 + I/2 = I$** $\implies$ **công suất bức xạ $P_{rad}$ giữ nguyên** như Dipole thường!
   - Cân bằng công suất tại cổng cấp nguồn (dòng vào chỉ là $I_{in} = I/2$):
     $$P_{rad} = \frac{1}{2} I^2 R_{rad,\text{dipole}} = \frac{1}{2} \left(\frac{I}{2}\right)^2 R_{in,\text{folded}} \implies \boxed{R_{in,\text{folded}} = 4 \cdot R_{rad,\text{dipole}} \approx 4 \times 73 = \mathbf{292\text{–}300\ \Omega}}$$
   - **Ứng dụng kinh điển:** làm chấn tử chủ động trong **anten Yagi-Uda** (vì các chấn tử ký sinh — chấn tử phản xạ & dẫn xạ — làm trở kháng vào tụt mạnh; nếu dùng Dipole thường $73\ \Omega$ sẽ tụt xuống $15\text{–}20\ \Omega$ rất khó phối hợp, còn dùng Folded Dipole $300\ \Omega$ tụt xuống đúng quanh **$50\text{–}75\ \Omega$** đẹp như mơ!).

---

### 8.4. Hai ví dụ mẫu gỡ rối từng bước (đã kiểm chứng bằng Python)

#### Ví dụ gỡ rối 1 (Giải góc búp & NULL cho Dipole NGANG tại $h = 1.0\lambda$):
Đúng cấu hình vẽ ở **Hình `fix05` (Panel A)**: tìm toàn bộ $\theta_{\max}$ và $\theta_{\text{null}}$ trong nửa không gian trên $0^\circ \le \theta \le 90^\circ$ của Dipole nằm **ngang** cách mặt PEC một khoảng **$h = 1.0\lambda$**.
- **Tìm góc cực đại ($\theta_{\max}$):**
  $$\cos\theta_{\max} = \frac{2m+1}{4 \times 1.0} = \frac{2m+1}{4}$$
  - $m = 0$: $\cos\theta = 0.250 \implies \theta_{\max,1} = \arccos(0.250) = \mathbf{75.5^\circ}$ ✓
  - $m = 1$: $\cos\theta = 0.750 \implies \theta_{\max,2} = \arccos(0.750) = \mathbf{41.4^\circ}$ ✓
  - $m = 2$: $\cos\theta = 1.250 > 1$ (loại!).
- **Tìm góc mù ($\theta_{\text{null}}$):**
  $$\cos\theta_{\text{null}} = \frac{n}{2 \times 1.0} = \frac{n}{2}$$
  - $n = 0$: $\cos\theta = 0.000 \implies \theta_{\text{null},1} = \mathbf{90.0^\circ}$ (sát mặt PEC) ✓
  - $n = 1$: $\cos\theta = 0.500 \implies \theta_{\text{null},2} = \mathbf{60.0^\circ}$ ✓
  - $n = 2$: $\cos\theta = 1.000 \implies \theta_{\text{null},3} = \mathbf{0.0^\circ}$ (thẳng đứng lên trời!) ✓

#### Ví dụ gỡ rối 2 (Dipole ĐỨNG tại $h = 0.75\lambda$ & So sánh độ dày PEC vs AMC ở $2.4\text{ GHz}$):
- **(a) Tìm $\theta_{\max}$ và $\theta_{\text{null}}$ của riêng hệ số ảnh $|AF_{\text{đứng}}(\theta)| = |2\cos(kh\cos\theta)|$ với $h = 0.75\lambda$ ($0^\circ \le \theta \le 90^\circ$):**
  - **MAX:** $\cos\theta_{\max} = \dfrac{m}{2 \times 0.75} = \dfrac{m}{1.5} = \dfrac{2m}{3}$
    - $m = 0$: $\cos\theta = 0 \implies \theta = \mathbf{90.0^\circ}$ (luôn cộng hưởng phương ngang!).
    - $m = 1$: $\cos\theta = 2/3 \approx 0.6667 \implies \theta = \arccos(0.6667) = \mathbf{48.2^\circ}$.
    - $m = 2$: $\cos\theta = 4/3 > 1$ (loại!).
  - **NULL:** $\cos\theta_{\text{null}} = \dfrac{2n+1}{4 \times 0.75} = \dfrac{2n+1}{3}$
    - $n = 0$: $\cos\theta = 1/3 \approx 0.3333 \implies \theta = \arccos(0.3333) = \mathbf{70.5^\circ}$.
    - $n = 1$: $\cos\theta = 3/3 = 1.000 \implies \theta = \mathbf{0.0^\circ}$.
- **(b) So sánh độ dày khi gắn Dipole ngang Wi-Fi $f = 2.4\text{ GHz}$ ($\lambda = 125.0\text{ mm}$) lên mặt kim loại:**
  - Dùng mặt **PEC thường** ($h = \lambda/4$): phải kê cao **$31.25\text{ mm}$** (hơn 3 cm — rất cồng kềnh!).
  - Dùng bề mặt **AMC / EBG** ($h \approx 0.05\lambda$, pha phản xạ $0^\circ$): chỉ dày khoảng **$6.25\text{ mm}$** (**mỏng hơn 5 lần** mà sóng vẫn cộng hưởng đồng pha!).

---
*👉 Khi đã nắm vững 3 tuyệt chiêu thực chiến này, hãy mở file `Bai_05_DeKiemTra_Vong2.md` để chinh phục điểm **10/10 tuyệt đối** chuẩn kỹ sư RF/Anten Viettel!*
