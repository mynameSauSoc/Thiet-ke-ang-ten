# 📡 BÀI 02: ĐỒ THỊ BỨC XẠ, 3 VÙNG TRƯỜNG, HỆ SỐ ĐỊNH HƯỚNG (DIRECTIVITY), TĂNG ÍCH (GAIN) & NGUYÊN LÝ NGHỊCH ĐẢO

> **Nguồn bám sát:** Slide ET3280 (ĐHBKHN) — *Chương 2 (trang 14–38)* & *Chương 1 (trang 26–32)*  
> **Mục tiêu sau bài học:** Từ con số 0, bạn đọc thông thạo mọi đồ thị bức xạ Polar & dB, biết đứng cách anten bao xa mới đo đúng (**Trường xa Fraunhofer**), hiểu bản chất `W_rad` vs `U`, tự tính tích phân `Ω_A` và `D_0`, **không bao giờ nhầm** giữa `D_0` — `G_0` — `G_realized`, và hiểu trực quan tại sao anten phát = anten thu (**Nguyên lý nghịch đảo**).

---

## 🎯 Lộ trình 3 tầng trong mỗi phần học
1. **Hình dung đời thường** (như dạy người chưa từng học điện từ)
2. **Bản chất vật lý & Công thức chuẩn kỹ sư** (giải thích từng ký hiệu, đơn vị & **giới hạn áp dụng**)
3. **Ví dụ thực chiến & Bẫy hay gặp** (tính từng bước chi tiết, kiểm chứng bằng Python)

---

## PHẦN 1: HỆ TỌA ĐỘ CẦU $(r, \theta, \varphi)$ & GÓC ĐẶC $\Omega$

![Hệ tọa độ cầu quả địa cầu và 3 vùng trường quanh anten](./images/fig01_toa_do_cau_va_3_vung_truong.png)

### 1.1 Hình dung đời thường (Ẩn dụ Quả địa cầu & Miếng vỏ cam)
Sóng từ anten bay ra mọi phía trong không gian 3D giống như tỏa ra từ tâm một **quả địa cầu**. Để chỉ đúng vị trí một điểm $P$ ngoài không gian, kỹ sư anten không dùng $(x, y, z)$ mà dùng **3 con số cực kỳ trực quan** $(r, \theta, \varphi)$:

- **$r$ (bán kính):** Bạn đứng **cách tâm anten bao xa** (mét hoặc km).
- **$\theta$ (góc cực — từ Bắc Cực xuống):** Đứng ở cực Bắc ($+z$), cúi cổ xuống một góc bao nhiêu độ để nhìn tới điểm $P$:
  - $\theta = 0^\circ$: thẳng đứng trên đỉnh đầu (Bắc Cực).
  - $\theta = 90^\circ$: nằm ngay trên đường xích đạo (mặt phẳng $xy$).
  - $\theta = 180^\circ$: thẳng đứng dưới chân (Nam Cực).
- **$\varphi$ (góc phương vị — xoay quanh xích đạo):** Chiếu điểm $P$ xuống mặt phẳng xích đạo thành $P'$, rồi xoay từ hướng $+x$ (kinh tuyến gốc) sang $+y$ một góc bao nhiêu độ ($0^\circ \to 360^\circ$).

Còn **Góc đặc $\Omega$ (đơn vị: steradian — ký hiệu `sr`)** thì tưởng tượng y như bạn **cắt một miếng vỏ cam**:
- Miếng vỏ cam trên quả cầu bán kính $r$ có diện tích bề mặt là $dA$.
- **Góc đặc** chính là "độ mở hình nón" của miếng vỏ cam đó khi nhìn từ tâm quả cam: nếu miếng vỏ có diện tích đúng bằng $r^2$, nó chắn một góc đặc đúng bằng **$1\text{ sr}$**!
- Bóc sạch cả quả cam (toàn bộ mặt cầu có diện tích $4\pi r^2$) → tổng góc đặc luôn là **$4\pi\text{ sr} \approx 12.57\text{ sr}$**, chẳng phụ thuộc quả cam to hay nhỏ!

### 1.2 Bản chất vật lý & Công thức chuẩn (ET3280 Ch.2 tr.14–16)

$$dA = r^2 \sin\theta\, d\theta\, d\varphi \quad [\text{m}^2]$$
$$d\Omega = \frac{dA}{r^2} = \sin\theta\, d\theta\, d\varphi \quad [\text{sr}]$$
$$\Omega_{\text{cả mặt cầu}} = \int_0^{2\pi} \int_0^{\pi} \sin\theta\, d\theta\, d\varphi = 4\pi \approx 12.5664\text{ sr}$$

**Đổi đơn vị góc đặc sang "độ vuông" ($\text{deg}^2$):**  
Vì $1\text{ rad} = \dfrac{180^\circ}{\pi} \approx 57.2958^\circ$, nên:
$$1\text{ sr} = (1\text{ rad})^2 = \left(\frac{180}{\pi}\right)^2 \approx 3282.8\text{ deg}^2$$
$$\Rightarrow 4\pi\text{ sr} = 4\pi \times \left(\frac{180}{\pi}\right)^2 = \frac{129600}{\pi} \approx \mathbf{41{,}253\text{ deg}^2}$$

> **Nhớ con số thần thánh `41,253`!** Nó sẽ xuất hiện lại ngay ở Phần 5 khi ước lượng nhanh độ định hướng của anten!

**Giải thích từng ký hiệu & giới hạn:**
- $r$ ($\text{m}$): khoảng cách từ tâm tọa độ (anten) đến điểm quan sát.
- $\theta$ ($\text{rad}$ khi tính tích phân!): $0 \le \theta \le \pi$.
- $\varphi$ ($\text{rad}$ khi tính tích phân!): $0 \le \varphi \le 2\pi$.
- **Bẫy chết người:** Khi **làm tích phân** $\iint \sin\theta\,d\theta\,d\varphi$, công thức cho ra đơn vị **radian/sr**, không phải độ! Và khi tính $dA$ có yếu tố **$\sin\theta$** vì càng gần hai cực (Bắc/Nam), vòng vĩ tuyến càng bé!

---

## PHẦN 2: BA VÙNG TRƯỜNG QUANH ANTEN (TỪ SÁT CẠNH ĐẾN TRƯỜNG XA)

### 2.1 Hình dung đời thường
Hãy tưởng tượng bạn đứng nghe một cái **loa sân khấu** kích thước lớn:
1. **Dí sát tai vào màng loa (vùng 1 — Trường gần cảm ứng):** Không khí chỉ rung giật qua lại đánh vào mặt bạn, bạn không nghe rõ giai điệu. Năng lượng đang **luẩn quẩn tích trữ** quanh loa chứ chưa tách ra truyền đi xa.
2. **Đứng cách loa vài mét (vùng 2 — Fresnel):** Bạn đã nghe tiếng nhạc nhưng âm thanh từ mép trên và mép dưới loa tới tai bạn ở **khoảng cách lệch nhau rõ rệt** — bước thêm 1 mét thì âm sắc và độ lớn thay đổi thất thường!
3. **Đứng cuối sân vận động (vùng 3 — Trường xa Fraunhofer):** Toàn bộ mặt loa trông chỉ như **một chấm nhỏ**, các tia sóng tới tai bạn gần như **song song tuyệt đối** (mặt sóng phẳng). Bạn có lùi xa thêm nữa thì **hình dạng đồ thị hướng của loa vẫn giữ nguyên** (chỉ nhỏ dần đi đều đặn)!

### 2.2 Bản chất vật lý & Công thức ranh giới (ET3280 Ch.2 tr.22–24)
Gọi **$D$** ($\text{m}$) là **kích thước lớn nhất** của anten (ví dụ: đường kính chảo parabol, chiều dài thanh Dipole, đường chéo mảng Patch) và **$\lambda = c/f$** ($\text{m}$) là bước sóng:

| Vùng trường | Ranh giới khoảng cách $r$ | Đặc điểm vật lý cốt lõi | Có đo đồ thị bức xạ chuẩn được không? |
| :--- | :--- | :--- | :---: |
| **1. Trường gần cảm ứng**<br>*(Reactive Near-Field)* | $r < 0.62 \sqrt{\dfrac{D^3}{\lambda}}$ | Năng lượng phản kháng (tụ/cuộn) **chiếm ưu thế**, chưa bức xạ thực đi xa. | ❌ Không |
| **2. Trường gần bức xạ**<br>*(Radiating Near-Field / Fresnel)* | $0.62 \sqrt{\dfrac{D^3}{\lambda}} \le r < \dfrac{2D^2}{\lambda}$ | Đã có bức xạ nhưng **mặt sóng còn CONG**, sai pha ở mép anten $> \pi/8$ ($22.5^\circ$); **hình dạng đồ thị phụ thuộc $r$**. | ⚠️ Không chuẩn<br>*(phải biến đổi Near-to-Far)* |
| **3. Trường xa**<br>*(Far-Field / Fraunhofer)* | $r \ge R_{far} = \dfrac{2D^2}{\lambda}$ | Mặt sóng coi như **phẳng ngang TEM** ($\vec{E} \perp \vec{H} \perp \hat{r}$); phân bố góc **KHÔNG phụ thuộc $r$**. | ✅ **CHUẨN!**<br>*(dùng trong phòng đo câm)* |

**Giới hạn áp dụng quan trọng (hay bị bỏ quên!):**
- Công thức $R_{far} = \dfrac{2D^2}{\lambda}$ được suy ra từ điều kiện **sai lệch pha giữa tâm và rìa anten $\le 22.5^\circ$** khi anten **lớn hơn bước sóng ($D > \lambda$)**.
- Với anten **rất nhỏ** (ví dụ dipole ngắn $D = 0.1\lambda$), $2D^2/\lambda$ lại cho số rất bé, nên ta bắt buộc kiểm tra thêm **2 điều kiện phụ**:
  $$r \gg D \qquad \text{và} \qquad r \gg \lambda \quad (\text{thường lấy } r \ge 5\lambda \text{ hoặc } 10\lambda)$$
- **Thực tế phòng đo câm (Anechoic Chamber):** Các bức tường gắn hàng nghìn **kim tự tháp mút xốp pha carbon** (xem nửa phải `fig01`) để hấp thụ sạch sóng phản xạ từ tường, mô phỏng bầu trời tự do vô tận. Nếu anten chảo quá lớn ở tần số cao, $R_{far}$ lên đến vài chục mét → phòng đo không đủ dài → kỹ sư phải chuyển sang dùng **hệ đo trường gần (Near-Field Scanner)** hoặc **Compact Range** có gương phản xạ tạo mặt sóng phẳng nhân tạo!

---

## PHẦN 3: GIẢI PHẪU ĐỒ THỊ BỨC XẠ (POLAR vs ĐỀ-CÁC dB)

![Giải phẫu đồ thị bức xạ 2D Polar và Đề-các dB](./images/fig02_giai_phau_do_thi_buc_xa.png)

### 3.1 Hình dung đời thường
Hãy tưởng tượng bạn đứng giữa sân tối và quay **đèn pin** một vòng $360^\circ$, rồi vẽ lại độ sáng đo được ở từng góc:
- **Đồ thị cực (Polar):** Giống như nhìn **bản đồ radar từ trên trời xuống** — vòng tròn càng xa tâm nghĩa là hướng đó sóng càng mạnh. Rất dễ hình dung anten đang "bắn" sóng về phía nào!
- **Đồ thị Đề-các (Cartesian, trục ngang là góc $\theta$, trục dọc là dB):** Giống như **cắt dọc bản đồ radar rồi trải phẳng thành tờ giấy** — cực dễ đọc chính xác các con số **HPBW, FNBW, SLL, F/B**!

### 3.2 Từ điển 7 thuật ngữ giải phẫu đồ thị (ET3280 Ch.2 tr.17–21)
Nhìn trực tiếp lên hình `fig02` (vẽ thực tế từ mảng 10 phần tử $d = 0.25\lambda$ có mặt phản xạ):

1. **Búp chính (Main lobe / Major lobe):** Cánh sóng **to nhất, mạnh nhất** chứa hướng bức xạ cực đại ($0\text{ dB}$).
2. **Búp phụ (Side lobe):** Các cánh sóng nhỏ **rò rỉ sang hai bên** (không mong muốn — dễ gây nhiễu cho trạm khác và làm hao phí năng lượng!).
3. **Búp ngược (Back lobe):** Cánh sóng **rò thẳng ra sau lưng** ($\theta = \pm 180^\circ$).
4. **Điểm không (Null):** Góc mà sóng **triệt tiêu hoàn toàn về 0** (trên đồ thị dB rơi sâu xuống đáy). *Mẹo thực chiến: Kỹ sư radar/5G thường hướng điểm null về phía nguồn nhiễu để "điếc" trước nhiễu!*
5. **HPBW (Half-Power Beamwidth — Độ rộng búp sóng nửa công suất):** Khoảng góc của búp chính đo giữa hai điểm có công suất giảm còn **một nửa ($0.5$)** so với đỉnh — tương ứng **$-3\text{ dB}$** và biên độ điện trường còn **$\dfrac{1}{\sqrt{2}} \approx 0.707$**! *(Trên `fig02`: $\text{HPBW} = 20.3^\circ$.)*
6. **FNBW (First-Null Beamwidth — Độ rộng giữa 2 điểm không đầu tiên):** Khoảng góc giữa **2 điểm null đầu tiên** kẹp lấy búp chính. *(Thường $\text{FNBW} \approx 2 \times \text{HPBW}$. Trên `fig02`: $\text{FNBW} = 47.2^\circ$.)*
7. **SLL (Side Lobe Level — Mức búp phụ)** & **F/B Ratio (Front-to-Back Ratio — Tỷ số trước/sau):**
   - **SLL:** Chênh lệch từ đỉnh búp chính ($0\text{ dB}$) xuống **đỉnh búp phụ cao nhất** (trên `fig02`: $-13.6\text{ dB}$, tức búp phụ yếu hơn búp chính $13.6\text{ dB}$). *SLL càng âm (ví dụ $-20\text{ dB}$, $-30\text{ dB}$) càng tốt!*
   - **F/B ratio:** Tỷ số giữa bức xạ **phía trước** ($0^\circ$) và **phía sau** ($180^\circ$): trên `fig02` là $15.9\text{ dB}$ (*càng lớn càng tốt, đặc biệt với anten trạm gốc Viettel để không bắn nhiễu ra sau lưng!*).

### 3.3 Bí kíp vàng: Tại sao vẽ bằng dB thì đồ thị $|E|$ và $P$ TRÙNG KHÍT 100%?
Trên thang **tuyến tính**, đồ thị công suất $P(\theta) \propto |E(\theta)|^2$ trông **nhọn hơn** đồ thị điện trường $|E(\theta)|$ (ví dụ chỗ nào $|E| = 0.707$ thì $P = 0.707^2 = 0.50$; chỗ $|E| = 0.5$ thì $P = 0.25$).  
Nhưng khi đổi sang **thang decibel (dB)**, theo quy tắc logarit $\log(x^2) = 2\log(x)$:

$$P_{\text{dB}}(\theta) = 10 \log_{10}\!\left(\frac{P(\theta)}{P_{\max}}\right) = 10 \log_{10}\!\left(\frac{|E(\theta)|^2}{|E_{\max}|^2}\right) = 20 \log_{10}\!\left(\frac{|E(\theta)|}{|E_{\max}|}\right) = E_{\text{dB}}(\theta)$$

**Bảng quy đổi nhanh "phải thuộc lòng như bảng cửu chương":**

| Mức dB | Tỷ lệ công suất $P / P_{\max}$ | Tỷ lệ điện trường $\|E\| / \|E_{\max}\|$ | Ý nghĩa thường gặp |
| :---: | :---: | :---: | :--- |
| **$0\text{ dB}$** | $1.000$ ($100\%$) | $1.000$ | Đỉnh búp chính |
| **$-3\text{ dB}$** | **$0.501 \approx 0.5$ ($50\%$)** | **$0.708 \approx 0.707$** | **Mốc HPBW (nửa công suất)** |
| **$-6\text{ dB}$** | $0.251 \approx 0.25$ ($25\%$) | $0.501 \approx 0.5$ | Nửa biên độ điện trường |
| **$-10\text{ dB}$** | $0.100$ ($10\%$) | $0.316$ | Ngưỡng phối hợp $S_{11}$ tốt |
| **$-20\text{ dB}$** | $0.010$ ($1\%$) | $0.100$ | Búp phụ rất sạch! |

*(Hai đường xanh liền và cam gạch đứt trên hình `fig02` mục B chính là bằng chứng sống: chúng đè khít lên nhau đến từng milimét!)*

---

## PHẦN 4: MẬT ĐỘ CÔNG SUẤT $W_{rad}$, CƯỜNG ĐỘ BỨC XẠ $U(\theta,\varphi)$ & TỔNG CÔNG SUẤT $P_{rad}$

### 4.1 Hình dung đời thường (Tấm bìa $1\text{ m}^2$ vs Cái phễu góc $1\text{ sr}$)
Hãy cầm một **đèn pin** chiếu vào hai tấm chắn:
- **$W_{rad}$ (Mật độ công suất, đơn vị $\text{W/m}^2$):** Bạn cầm một **tấm bìa cứng cố định diện tích đúng $1\text{ m}^2$** đứng chắn chùm sáng.
  - Đứng cách đèn $1\text{ m}$: cả chùm sáng lọt gọn trong tấm bìa → **cực sáng!**
  - Lùi ra xa gấp $10$ lần ($10\text{ m}$): chùm sáng loe rộng ra gấp $10^2 = 100$ lần diện tích → tấm bìa $1\text{ m}^2$ chỉ hứng được **$1/100$ năng lượng**! Vậy $W_{rad}$ **giảm tỷ lệ nghịch với $r^2$**.
- **$U(\theta,\varphi)$ (Cường độ bức xạ, đơn vị $\text{W/sr}$):** Bây giờ không dùng tấm bìa cố định nữa, mà bạn **cắt một góc nón cố định $1\text{ sr}$** từ bóng đèn. Dù bạn lùi ra xa $10\text{ m}$ hay $1\text{ km}$, diện tích đáy nón to lên đúng bằng $r^2$ — **đúng bằng mức $W_{rad}$ yếu đi ($1/r^2$)**! Nhân hai thứ lại với nhau, $r^2$ triệt tiêu sạch: **tổng lượng sáng đi trong cái nón đó KHÔNG HỀ ĐỔI theo khoảng cách $r$!**

### 4.2 Bản chất vật lý & Công thức chuẩn (ET3280 Ch.2 tr.25–28)

1. **Mật độ công suất bức xạ trung bình (Poynting vector):**
   $$W_{rad} = \frac{1}{2}\,\text{Re}\!\left(\vec{E} \times \vec{H}^*\right) \xrightarrow{\text{Trường xa}} \frac{|\vec{E}|^2}{2\eta} \qquad [\text{W/m}^2]$$
   *(Trong không khí / chân không: trở kháng sóng $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = 120\pi \approx 377\ \Omega$; số $\frac{1}{2}$ xuất hiện vì $|\vec{E}|$ là biên độ **đỉnh** phasor, còn nếu dùng giá trị hiệu dụng $E_{\text{rms}}$ thì không có số $\frac{1}{2}$!)*

2. **Cường độ bức xạ (Radiation Intensity — đại lượng trường xa):**
   $$U(\theta, \varphi) = r^2 W_{rad}(\theta, \varphi) \qquad [\text{W/sr}]$$
   Vì ở trường xa $|\vec{E}| \propto \dfrac{1}{r} \Rightarrow W_{rad} \propto \dfrac{1}{r^2} \Rightarrow U = r^2 W_{rad}$ **hoàn toàn ĐỘC LẬP với $r$**!

3. **Tổng công suất bức xạ ra toàn bộ không gian:**
   $$P_{rad} = \iint_{S} W_{rad}\, dA = \int_0^{2\pi} \int_0^{\pi} U(\theta, \varphi)\,\sin\theta\, d\theta\, d\varphi \qquad [\text{W}]$$

**Giới hạn áp dụng:**
- Công thức $W_{rad} = |E|^2 / (2\eta)$ và $U$ không phụ thuộc $r$ **CHỈ đúng trong vùng trường xa (Fraunhofer)** và môi trường **không tổn hao** (như chân không/không khí). Nếu đi trong nước biển hay sương mù hấp thụ sóng thì $U$ sẽ suy giảm thêm theo hàm mũ $e^{-2\alpha r}$!

---

## PHẦN 5: GÓC BÚP SÓNG ĐẶC $\Omega_A$, HỆ SỐ ĐỊNH HƯỚNG $D_0$ & CÔNG THỨC GẦN ĐÚNG

### 5.1 Hình dung đời thường
Hãy nhớ lại ví dụ **Bóng đèn tròn vs Đèn pin** (xem nửa trên `fig03` bên dưới):
- **Anten đẳng hướng lý tưởng (Isotropic)** là **bóng đèn tròn** phát đều mọi hướng → $U_{\text{iso}} = \dfrac{P_{rad}}{4\pi}$.
- **Hệ số định hướng $D(\theta,\varphi)$** trả lời đúng 1 câu hỏi ngây ngô: *"Tại hướng $(\theta, \varphi)$, anten của tôi sáng hơn bóng đèn tròn cùng công suất **bao nhiêu lần**?"*
- **Góc búp sóng đặc $\Omega_A$** trả lời câu hỏi: *"Nếu gom toàn bộ công suất $P_{rad}$ đổ đều vào 1 cái phễu có độ sáng bằng đúng độ sáng cực đại $U_{\max}$, thì cái phễu đó rộng bao nhiêu steradian?"* Cái phễu càng nhỏ hẹp → tia sáng càng sắc nhọn → $D_0$ càng cao!

### 5.2 Công thức chuẩn (ET3280 Ch.2 tr.29–35)

1. **Góc búp sóng đặc tương đương (Beam Solid Angle):**
   $$\Omega_A = \frac{P_{rad}}{U_{\max}} = \int_0^{2\pi} \int_0^{\pi} \frac{U(\theta, \varphi)}{U_{\max}}\,\sin\theta\, d\theta\, d\varphi \qquad [\text{sr}]$$

2. **Hệ số định hướng (Directivity):**
   $$D(\theta, \varphi) = \frac{U(\theta, \varphi)}{U_{\text{iso}}} = \frac{4\pi\, U(\theta, \varphi)}{P_{rad}}$$
   Tại hướng cực đại ($U = U_{\max}$):
   $$D_0 = \frac{4\pi\, U_{\max}}{P_{rad}} = \frac{4\pi}{\Omega_A} \quad \text{(lần)} \qquad \Longleftrightarrow \qquad D_0\text{ [dBi]} = 10 \log_{10}(D_0)$$
   *(Chữ **"i"** trong **dBi** nghĩa là so sánh với **i**sotropic — bóng đèn tròn đẳng hướng!)*

3. **Công thức ước lượng nhanh từ 2 góc HPBW đo được ($\theta_{1d}, \theta_{2d}$ tính theo ĐỘ):**
   - **Công thức Kraus (búp nhọn nói chung, 1 búp chính, búp phụ rất nhỏ):**
     $$D_0 \approx \frac{4\pi}{\theta_{1r}\cdot \theta_{2r}} = \frac{41{,}253}{\theta_{1d}\cdot \theta_{2d}}$$
   - **Công thức Tai & Pereira (anten mảng phẳng / hình chữ nhật có búp nhọn, gần đúng chuẩn hơn khi có búp phụ tự nhiên):**
     $$D_0 \approx \frac{32{,}400}{\theta_{1d}\cdot \theta_{2d}}$$

> **⚠️ GIỚI HẠN ÁP DỤNG (bẫy thi đại học & phỏng vấn!):**  
> Công thức $41{,}253 / (\theta_{1d}\theta_{2d})$ chỉ xấp xỉ hình mặt cầu phẳng nhỏ ($\sin\theta \approx \theta$) và giả định **chỉ có 1 búp chính rất hẹp, gần như không có búp phụ**.  
> Nếu anten có **búp sóng rộng** (như Dipole $90^\circ$, bán cầu $120^\circ$) hoặc **có nhiều búp phụ lớn**, công thức này sẽ **sai lệch đáng kể** (có thể sai $25\%–50\%$)! Khi đó muốn chuẩn xác 100%, phải tính **tích phân** $\Omega_A$!

---

## PHẦN 6: PHÂN BIỆT SỐNG CÒN: $D_0$ vs $G_0$ (IEEE GAIN) vs $G_{\text{realized}}$

![Ẩn dụ đèn pin và sơ đồ 3 bậc thang D0, G0, G_realized](./images/fig03_den_pin_Directivity_vs_Gain.png)

Đây là **chỗ hay nhầm nhất** của sinh viên và thậm chí cả kỹ sư mới ra trường! Hãy khắc cốt ghi tâm sơ đồ 3 bậc thang trên hình `fig03`:

| Đại lượng | Tên đầy đủ | Công thức chuẩn | Có trừ nhiệt $R_L$ ($e_{cd}$)? | Có trừ phản xạ $S_{11}$ ($e_r$)? | Ý nghĩa thực tế |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **$D_0$** | **Directivity**<br>*(Hệ số định hướng)* | $D_0 = \dfrac{4\pi U_{\max}}{P_{rad}} = \dfrac{4\pi}{\Omega_A}$ | ❌ Không | ❌ Không | **Chỉ xét hình dáng búp sóng** (như thiết kế hình dạng chóa đèn pin). |
| **$G_0$** | **IEEE Gain**<br>*(Độ lợi / Tăng ích IEEE)* | $G_0 = e_{cd}\, D_0 = \dfrac{4\pi U_{\max}}{P_{in}}$ | ✅ **Có** | ❌ Không | Đã trừ tổn hao nhiệt **bên trong anten** (đồng, đế nhựa FR4/Rogers), nhưng giả sử đã phối hợp hoàn hảo ($S_{11} = -\infty$). |
| **$G_{\text{realized}}$** | **Realized Gain**<br>*(Độ lợi thực tế)* | $G_{\text{realized}} = e_r\, G_0 = e_{cd} e_r\, D_0 = e_0\, D_0$ | ✅ **Có** | ✅ **Có** | **Con số THẬT đo được trong phòng đo câm** (và xuất ra trên HFSS là `RealizedGainTotal`) — đã trừ cả phản xạ $S_{11}$ lẫn tổn hao nhiệt! |

Nhớ nhắc lại liên hệ với Bài 01:
- $e_r = 1 - |\Gamma|^2 = 1 - 10^{S_{11\text{(dB)}} / 10}$ (hiệu suất phối hợp trở kháng).
- $e_{cd} = \dfrac{R_{rad}}{R_{rad} + R_L}$ (hiệu suất bức xạ).
- $e_0 = e_{cd} \cdot e_r$ (hiệu suất tổng).

**Quy tắc vàng (vì $0 \le e_{cd}, e_r \le 1$):**
$$D_0 \ge G_0 \ge G_{\text{realized}}$$
Khi đổi sang **dB**, phép nhân biến thành **phép cộng số âm** (rất tiện tính nhẩm!):
$$G_0\text{ [dBi]} = D_0\text{ [dBi]} + 10\log_{10}(e_{cd})$$
$$G_{\text{realized}}\text{ [dBi]} = G_0\text{ [dBi]} + 10\log_{10}(e_r)$$

### 6.1 Đơn vị hay gặp trong datasheet: `dBi` vs `dBd`
Nhiều datasheet anten trạm gốc hay ghi `dBd` thay vì `dBi`:
- **`dBi`**: so với anten đẳng hướng Isotropic ($D = 1 = 0\text{ dBi}$).
- **`dBd`**: so với **Dipole nửa sóng $\lambda/2$** lý tưởng (vốn có $D_0 = 1.643 \approx \mathbf{2.15\text{ dBi}}$).
- **Quy đổi bắt buộc nhớ:**
  $$G\text{ [dBi]} = G\text{ [dBd]} + 2.15$$
  *(Ví dụ: Anten Yagi ghi $10\text{ dBd}$ tương đương $12.15\text{ dBi}$! Đừng bao giờ để bị sale bán anten lừa khi so sánh `dBd` với `dBi`!)*

> **🚨 CẢNH BÁO TỬ HUYỆT (Câu hỏi phỏng vấn kinh điển):**  
> Anten là thiết bị **thụ động** (không cắm thêm pin khuếch đại). Do đó một anten $D_0 = 20\text{ dBi}$ (100 lần) **KHÔNG BAO GIỜ** biến $1\text{ W}$ thành $100\text{ W}$! Nó chỉ **lấy bớt sóng ở những hướng không cần thiết** rồi **dồn chặt** vào 1 hướng duy nhất để hướng đó mạnh gấp 100 lần bóng đèn tròn, còn **tổng công suất $P_{rad}$** bay ra vẫn **$\le P_0$** (bảo toàn năng lượng)!

---

## PHẦN 7: NGUYÊN LÝ NGHỊCH ĐẢO (RECIPROCITY) & 6 NGUỒN NGUYÊN TỐ (CH.1)

![Hình học vùng phủ VinaSat-2 và đồ thị nguồn nguyên tố Ch.1](./images/fig04_vung_phu_vinasat2_va_6_nguon.png)

### 7.1 Nguyên lý nghịch đảo (Reciprocity Theorem)
- **Hình dung đời thường:** Giữa đỉnh núi A và thung lũng B có một **cái ống tre truyền tiếng nói** thông thoáng. Nếu bạn nói từ A sang B nghe rõ bao nhiêu, thì khi đảo chiều bạn nói từ B về A cũng nghe rõ y hệt bấy nhiêu!
- **Phát biểu chuẩn kỹ sư RF:** Một anten khi chuyển từ chế độ **PHÁT** sang chế độ **THU** có:
  1. **Đồ thị bức xạ GIỐNG HỆT NHAU** (cả búp chính, búp phụ, điểm null, HPBW, phân cực).
  2. **Trở kháng vào $Z_A$ và $S_{11}$ GIỐNG HỆT NHAU**.
  3. **Hệ số định hướng $D_0$ và Tăng ích $G_0$ GIỐNG HỆT NHAU**.
  *(Nhờ nguyên lý này, trong phòng đo câm kỹ sư thích đo ở chiều Phát hay chiều Thu đều ra kết quả y như nhau!)*
- **Giới hạn áp dụng (khi nào Nguyên lý nghịch đảo BỊ PHÁ VỠ?):**  
  Chỉ đúng khi anten và môi trường truyền đều **tuyến tính, thụ động, và đẳng hướng** (bất biến khi đổi chiều). Nó **SAI** nếu trong mạch có:
  - Linh kiện **phi tuyến / tích cực** (bộ khuếch đại PA, LNA, diode chỉnh lưu).
  - Vật liệu **dị hướng từ** đặt trong từ trường tĩnh (như **ferrite trong Circulator / Isolator**, hoặc sóng ngắn đi xuyên tầng điện ly có từ trường Trái Đất).

### 7.2 Bức tranh trực quan 6 nguồn bức xạ nguyên tố (ET3280 Ch.1 tr.27–32)
Nhìn sang nửa phải hình **`fig04`**, ta hiểu ngay vì sao kỹ sư RF có thể tạo ra anten **phát đều hai bên (số 8)** lẫn anten **chỉ bắn về 1 phía (hình trái tim)**:

| STT | Nguồn nguyên tố | Đồ thị bức xạ cực | Hình dạng dễ nhớ | Đặc trưng thực tế |
| :---: | :--- | :---: | :--- | :--- |
| 1 | **Dipol điện** | $\propto \|\sin\theta\|$ | **Hình số 8** | Null dọc trục anten ($0^\circ, 180^\circ$); nền tảng Dipole/Monopole |
| 2 | **Dipol từ** | $\propto \|\sin\theta\|$ | **Hình số 8** *(đổi vai $\vec{E}\leftrightarrow\vec{H}$)* | Mô hình hóa **khe hở (Slot)** khoét trên tấm kim loại |
| 3 | **Vòng điện nhỏ** | $\propto \|\sin\theta\|$ | **Hình số 8** | Anten vòng (Loop), thẻ RFID/NFC |
| 4 | **Vòng từ nhỏ** | $\propto \|\sin\theta\|$ | **Hình số 8** | Mô hình hóa hai rìa bức xạ của **anten mạch in Patch** |
| 5 | **Nguyên tố hỗn hợp** *(Huygens)* | $\propto \dfrac{1 + \cos\theta}{2}$ | **Hình trái tim (Cardioid)** | Kết hợp Dipol điện + Dipol từ vuông góc **đồng pha** → cộng hưởng phía trước ($0^\circ$), **triệt tiêu sạch $= 0$ phía sau ($180^\circ$)**! |
| 6 | **Cặp dipol chữ thập** | Lệch pha $90^\circ$ | Bức xạ **xoay tròn** | Tạo **phân cực tròn (CP)** cho vệ tinh GPS / VinaSat |

---

## PHẦN 8: 3 VÍ DỤ MẪU GIẢI CHI TIẾT (ĐÃ KIỂM CHỨNG 100% BẰNG PYTHON)

### Ví dụ 1 (Siêu dễ — Chứng minh trực quan $W_{rad}$ giảm theo $1/r^2$ còn $U$ đứng yên!)
Một anten phát sóng trong không khí ($\eta_0 = 120\pi \approx 377\ \Omega$). Ở vùng trường xa:
- Tại khoảng cách $r_1 = 100\text{ m}$, người ta đo được biên độ đỉnh điện trường $|E_1| = 0.5\text{ V/m}$.
- Tại khoảng cách $r_2 = 1{,}000\text{ m}$ (xa gấp 10 lần), biên độ đỉnh điện trường còn $|E_2| = 0.05\text{ V/m}$ (yếu đi 10 lần).

**Tính $W_{rad}$ và $U$ tại hai vị trí:**
- **Tại $r_1 = 100\text{ m}$:**
  $$W_{rad,1} = \frac{|E_1|^2}{2\eta_0} = \frac{0.5^2}{2 \times 120\pi} \approx \mathbf{3.32 \times 10^{-4}\text{ W/m}^2}$$
  $$U_1 = r_1^2 \cdot W_{rad,1} = 100^2 \times 3.3157 \times 10^{-4} \approx \mathbf{3.32\text{ W/sr}}$$
- **Tại $r_2 = 1{,}000\text{ m}$:**
  $$W_{rad,2} = \frac{|E_2|^2}{2\eta_0} = \frac{0.05^2}{2 \times 120\pi} \approx \mathbf{3.32 \times 10^{-6}\text{ W/m}^2} \quad (\text{giảm đúng } \mathbf{100\text{ lần}}!)$$
  $$U_2 = r_2^2 \cdot W_{rad,2} = 1000^2 \times 3.3157 \times 10^{-6} \approx \mathbf{3.32\text{ W/sr}} \quad (\text{KHÔNG ĐỔI}!)$$

> **Chốt nhanh:** Nhớ luôn phải kiểm tra đề cho $|E|$ là **biên độ đỉnh** (dùng $\frac{|E|^2}{2\eta}$) hay **hiệu dụng $E_{\text{rms}}$** (dùng $\frac{E_{\text{rms}}^2}{\eta}$)!

---

### Ví dụ 2 (Trung bình — Bài mẫu Slide ET3280 Ch.2 tr.33: $U = B_0 \cos\theta$)
Một anten chỉ bức xạ ở **nửa không gian phía trên** ($0 \le \theta \le \pi/2$, $0 \le \varphi \le 2\pi$) với cường độ bức xạ:
$$U(\theta, \varphi) = B_0 \cos\theta \qquad (B_0 > 0)$$
*(Nửa không gian dưới $\pi/2 < \theta \le \pi$ có $U = 0$.)*

**Giải chi tiết từng bước:**
1. **Tìm $U_{\max}$:** Vì $\cos\theta$ lớn nhất bằng $1$ tại $\theta = 0^\circ$ → **$U_{\max} = B_0$**.
2. **Tính tổng công suất bức xạ $P_{rad}$:**  
   Nhớ cận tích phân $\theta$ chỉ chạy từ **$0$ đến $\pi/2$** (không phải $\pi$!):
   $$P_{rad} = \int_0^{2\pi} \int_0^{\pi/2} (B_0 \cos\theta)\,\sin\theta\, d\theta\, d\varphi$$
   - Tích phân theo $\varphi$: $\int_0^{2\pi} d\varphi = 2\pi$.
   - Tích phân theo $\theta$: dùng công thức $\sin\theta\cos\theta = \frac{1}{2}\sin(2\theta)$:
     $$\int_0^{\pi/2} \frac{1}{2}\sin(2\theta)\,d\theta = \left[-\frac{1}{4}\cos(2\theta)\right]_0^{\pi/2} = -\frac{1}{4}(\cos\pi - \cos 0) = -\frac{1}{4}(-1 - 1) = \frac{1}{2}$$
   - Ghép lại:
     $$P_{rad} = 2\pi \cdot B_0 \cdot \frac{1}{2} = \mathbf{\pi B_0\text{ [W]}}$$
3. **Tính góc búp sóng đặc $\Omega_A$:**
   $$\Omega_A = \frac{P_{rad}}{U_{\max}} = \frac{\pi B_0}{B_0} = \mathbf{\pi \approx 3.1416\text{ sr}}$$
4. **Tính hệ số định hướng cực đại $D_0$:**
   $$D_0 = \frac{4\pi}{\Omega_A} = \frac{4\pi}{\pi} = \mathbf{4\text{ lần}}$$
   $$D_0\text{ [dBi]} = 10\log_{10}(4) \approx \mathbf{6.02\text{ dBi}}$$
5. **Thử kiểm chéo bằng công thức gần đúng Kraus (để thấy rõ GIỚI HẠN!):**  
   Tìm HPBW (chỗ $U$ giảm còn nửa, tức $\cos\theta = 0.5 \Rightarrow \theta = 60^\circ$): do đối xứng quanh trục $z$, $\theta_{1d} = \theta_{2d} = 2 \times 60^\circ = 120^\circ$.  
   $$D_{0,\text{Kraus}} = \frac{41{,}253}{120 \times 120} \approx \mathbf{2.86\text{ lần}}$$
   → **Lệch rất xa số đúng $4.0$!** Lý do: Búp sóng rộng tới $120^\circ$ nên giả thiết búp hẹp ($\sin\theta \approx \theta$) bị phá vỡ hoàn toàn!  
   *(Gợi ý tự luyện nhanh: Nếu $U = B_0 \cos^2\theta$ trên nửa trên $0 \le \theta \le \pi/2$, bạn sẽ tính ra $\Omega_A = 2\pi/3\text{ sr}$, $D_0 = 6 = 7.78\text{ dBi}$!)*

---

### Ví dụ 3 (Thực chiến / Phỏng vấn Viettel — Anten mảng trạm 5G n78)
Một anten mảng phẳng hoạt động tại băng tần 5G n78 **$f = 3.5\text{ GHz}$** có kích thước lớn nhất **$D = 0.6\text{ m}$**. Thông số thiết kế/đo đạc:
- Độ rộng búp sóng nửa công suất: **$\theta_{1d} = 20^\circ$**, **$\theta_{2d} = 25^\circ$** (búp hẹp, búp phụ thấp).
- Hiệu suất bức xạ: **$e_{cd} = 80\%$**.
- Hệ số phản xạ tại cổng vào: **$|S_{11}| = -12\text{ dB}$**.

**Giải từng bước chuẩn kỹ sư RF:**
1. **Bước sóng $\lambda$ và 3 vùng trường:**
   $$\lambda = \frac{c}{f} = \frac{3 \times 10^8}{3.5 \times 10^9} \approx \mathbf{0.08571\text{ m} = 85.71\text{ mm}}$$
   $$R_1 = 0.62 \sqrt{\frac{D^3}{\lambda}} = 0.62 \sqrt{\frac{0.6^3}{0.08571}} \approx \mathbf{0.98\text{ m}}$$
   $$R_{far} = \frac{2D^2}{\lambda} = \frac{2 \times 0.6^2}{0.08571} = \mathbf{8.40\text{ m}}$$
   *(Muốn đo đồ thị chuẩn cho anten trạm này, phòng đo câm phải dài ít nhất **$8.4\text{ m}$**!)*

2. **Hệ số định hướng $D_0$ (ước lượng theo công thức búp nhọn):**
   $$D_0 \approx \frac{41{,}253}{\theta_{1d}\cdot\theta_{2d}} = \frac{41{,}253}{20 \times 25} = \mathbf{82.51\text{ lần}} \implies 10\log_{10}(82.51) = \mathbf{19.16\text{ dBi}}$$
   *(Nếu dùng công thức mảng phẳng $32{,}400 / (20 \times 25) = 64.80 \approx 18.12\text{ dBi}$ — thấp hơn khoảng $1\text{ dB}$ do tính thêm phần năng lượng rò vào búp phụ! Đề thi cần nói rõ dùng công thức nào; mặc định không nói mảng phẳng thì dùng $41{,}253$.)*

3. **Hiệu suất phối hợp $e_r$ và hiệu suất tổng $e_0$:**
   $$|\Gamma|^2 = 10^{S_{11\text{(dB)}} / 10} = 10^{-12/10} = 10^{-1.2} \approx 0.0631$$
   $$e_r = 1 - |\Gamma|^2 = 1 - 0.0631 = \mathbf{0.9369}\ (93.69\%) \implies 10\log_{10}(0.9369) = \mathbf{-0.28\text{ dB}}$$
   $$e_{cd} = \mathbf{0.8000}\ (80.0\%) \implies 10\log_{10}(0.80) = \mathbf{-0.97\text{ dB}}$$
   $$e_0 = e_{cd}\cdot e_r = 0.80 \times 0.9369 = \mathbf{0.7495}\ (74.95\%) \implies -0.97 + (-0.28) = \mathbf{-1.25\text{ dB}}$$

4. **Tính $G_0$ (IEEE Gain) và $G_{\text{realized}}$ (kiểm chéo 2 cách):**
   - **Cách 1 (Nhân theo số lần):**
     - $G_0 = e_{cd} \cdot D_0 = 0.80 \times 82.51 = \mathbf{66.00\text{ lần}} \implies 10\log_{10}(66.00) = \mathbf{18.20\text{ dBi}}$
     - $G_{\text{realized}} = e_0 \cdot D_0 = 0.7495 \times 82.51 = \mathbf{61.84\text{ lần}} \implies 10\log_{10}(61.84) = \mathbf{17.91\text{ dBi}}$
   - **Cách 2 (Cộng/trừ theo dB):**
     - $G_0 = 19.16 + (-0.97) = \mathbf{18.19 \approx 18.20\text{ dBi}}$ *(lệch $0.01$ do làm tròn!)*
     - $G_{\text{realized}} = 18.20 + (-0.28) = \mathbf{17.92 \approx 17.91\text{ dBi}}$ ✅ **KHỚP!**
   - **Kiểm tra quy tắc vàng:** $19.16\text{ dBi}\ (D_0) \ge 18.20\text{ dBi}\ (G_0) \ge 17.91\text{ dBi}\ (G_{\text{realized}})$ ✅!

---

## PHẦN 9: SỔ TAY CÔNG THỨC & BẪY ĐỔI ĐƠN VỊ PHẢI NHỚ

| Hạng mục | Công thức cốt lõi | Bẫy hay sai chết người |
| :--- | :--- | :--- |
| Bước sóng | $\lambda = c / f$ ($c = 3\times 10^8\text{ m/s}$) | Đổi nhầm **GHz** ($10^9$) và **MHz** ($10^6$); đổi **cm/mm** sang **m** |
| Trường xa Fraunhofer | $R_{far} = \dfrac{2D^2}{\lambda}$ | Quên bình phương $D$, hoặc quên điều kiện $r \gg D, r \gg \lambda$ |
| Mật độ & Cường độ | $W_{rad} = \dfrac{|E|^2}{2\eta}$, $U = r^2 W_{rad}$ | Nhầm $E$ đỉnh vs $E_{\text{rms}}$; nhầm `W/m²` vs `W/sr` |
| Góc đặc & Định hướng | $\Omega_A = \dfrac{P_{rad}}{U_{\max}}$, $D_0 = \dfrac{4\pi}{\Omega_A}$ | Quên nhân $\sin\theta$ trong tích phân; quên cận đúng ($\pi/2$ vs $\pi$) |
| Công thức gần đúng | $D_0 \approx \dfrac{41{,}253}{\theta_{1d}\theta_{2d}}$ (chung) / $\dfrac{32{,}400}{\theta_{1d}\theta_{2d}}$ (mảng) | Thay **radian** vào công thức dùng **độ**; dùng cho búp **rộng** |
| Tam giác $D_0 - G_0 - G_{\text{real}}$ | $G_0 = e_{cd} D_0$, $G_{\text{real}} = e_r G_0 = e_0 D_0$ | Cộng `e` thẳng vào `dBi` thay vì cộng **`10 log₁₀(e)`**! |
| Đơn vị Gain | $G[\text{dBi}] = G[\text{dBd}] + 2.15$ | Nhầm `dBd` với `dBi` |
| Phối hợp $S_{11}$ | $e_r = 1 - 10^{S_{11\text{(dB)}}/10}$ | Dùng nhầm mẫu `/20` (của $|\Gamma|$) thay vì `/10` (của $|\Gamma|^2$)! |

---

## 10. 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến Viettel (Sửa 3 lỗ hổng Vòng 1)

![Gỡ rối thực chiến Viettel: Phòng đo CATR, quy tắc +3 dB và búp lý tưởng vs búp thật](./images/fix02_phong_do_CATR_va_3dB_phat1chieu.png)

> *Sau khi chấm bài Vòng 1 (**8.50/10**), phần tính toán cơ bản của bạn đã **đúng 100%**! Tuy nhiên, để đạt chuẩn **10/10 Kỹ sư RF/Anten Viettel (20 triệu)**, ta cần băm nhỏ và khắc cốt ghi tâm **3 vũ khí thực chiến** dưới đây:*

### 10.1 Gỡ rối #1: Tự kiểm tra điều kiện phụ & 2 cách đo anten lớn khi phòng đo không đủ dài
- **Bước 1 — Đừng chỉ tính mỗi `R_far = 2D²/λ`:**  
  Khi bạn giải ra một khoảng cách đo $R$ (ví dụ khi giảm tần số xuống $1.41\text{ GHz} \Rightarrow \lambda = 21.3\text{ cm}$ để $R_{far} = 6\text{ m}$), kỹ sư RF luôn phải **tự kiểm tra đủ 3 điều kiện trường xa**:
  1. $R \ge \dfrac{2D^2}{\lambda}$ (đảm bảo sai lệch pha $\le 22.5^\circ$).
  2. $R \gg D$ (ở ví dụ trên: $6 / 0.8 = 7.5$ — tạm ổn nhưng sát ngưỡng!).
  3. $R \gg \lambda$ (ở ví dụ trên: $6 / 0.213 = 28.1$ — đạt tốt!).
- **Bước 2 — Tư duy công nghiệp (tuyệt đối CẤM bảo khách hàng hạ tần số!):**  
  Trong thực tế ở Viettel, radar băng X hoạt động ở $10\text{ GHz}$ mà phòng đo câm chỉ dài $6\text{ m}$ (trong khi $R_{far} = 42.7\text{ m}$) → bạn **không thể** bảo khách hàng hạ xuống $1.4\text{ GHz}$! Thay vào đó, kỹ sư dùng **2 hệ thống đo công nghiệp** (xem nửa trái hình `fix02`):
  1. **Quét trường gần + Biến đổi sang trường xa (Near-Field to Far-Field / FFT):** Cho một đầu dò nhỏ (*Probe*) quét sát mặt anten (chỉ cách $3\text{–}5\lambda$) để đo chính xác cả **biên độ và pha**, sau đó máy tính chạy thuật toán **FFT (Fast Fourier Transform)** để tính ngược ra đồ thị trường xa chuẩn xác 100%!
  2. **Buồng đo thu gọn CATR (Compact Antenna Test Range):** Lắp một **tấm gương parabol chuẩn trực cực lớn** trong phòng đo. Loa *Feed* chiếu chùm tia phân kỳ vào gương → gương hắt lại thành **mặt sóng phẳng TEM** (*vùng yên tĩnh — quiet zone*) ngay trong chiều dài phòng chỉ **$5\text{–}6\text{ m}$**, đo trực tiếp anten $10\text{ GHz}$ như thể đang ở cách xa $42.7\text{ m}$!

### 10.2 Gỡ rối #2: Búp phẳng lý tưởng vs Búp thật (`-3 dB` + búp phụ) & Quy tắc nhẩm `+3 dB`
- **A. Vì sao anten thật luôn cho $D_0$ thấp hơn mô hình hộp chữ nhật phẳng (Flat-top)?**  
  Nhìn ô **3** trên hình `fix02`:
  - **Mô hình lý tưởng đỉnh phẳng (Flat-top):** Giả sử $100\%$ năng lượng nằm gọn trong vùng phủ, bên ngoài $= 0$ → cho $D_0 = \dfrac{4\pi}{\Omega_A}$. Ví dụ với **VinaSat-2** ($H = 35{,}800\text{ km}$, elip $2500 \times 1500\text{ km}$) ta ra **$37.38\text{ dBi}$** ($5{,}468$ lần).
  - **Anten thật (đường cong cam):** Vùng $2500 \times 1500\text{ km}$ thường là đường đồng mức **$-3\text{ dB}$** (công suất còn nửa). Thực tế luôn có **năng lượng tràn ra ngoài rìa $-3\text{ dB}$** và **rò vào các búp phụ** → làm góc búp sóng đặc thật lớn hơn → **$D_0$ giảm xuống!** Dùng công thức mảng phẳng $D_0 \approx \dfrac{32{,}400}{\theta_{1d}\theta_{2d}}$ cho VinaSat-2:
    $$D_{0,\text{thật}} \approx \frac{32{,}400}{4.00^\circ \times 2.40^\circ} \approx 3{,}373 \approx \mathbf{35.28\text{ dBi}} \quad (\text{thấp hơn } \mathbf{\sim 2.1\text{ dB}} \text{ so với } 37.38\text{ dBi}!)$$
- **B. Quy tắc nhẩm cực mạnh `+3 dB` (Phát 2 chiều → Phát 1 chiều, liên hệ bài Liang 2015):**  
  Nhìn ô **2** trên hình `fix02`:
  - Giả sử một anten phẳng như **Liang 2015** (ở $2.4\text{ GHz}$) phát **đối xứng 2 chiều** trước và sau (bi-directional) có góc búp sóng đặc là $\Omega_A \Rightarrow D_0 = \dfrac{4\pi}{\Omega_A}$.
  - Khi bạn đặt thêm **1 mặt phẳng phản xạ kim loại (GND reflector)** phía sau cách anten $\approx \lambda/4$ để chặn và hắt ngược toàn bộ sóng phía sau về phía trước → anten chỉ còn **phát 1 chiều** (uni-directional)!
  - **Bước suy luận 1 dòng:** Góc đặc $\Omega_A$ **giảm đi 2 lần** ($\Omega_A' = \Omega_A / 2$) $\Rightarrow$ Hệ số định hướng $D_0' = 2 \cdot D_0$ $\Rightarrow$ tăng đúng **$10\log_{10}(2) \approx +3.01\text{ dB}$ (nhẩm nhanh `+3 dB`)**! *(Và nếu $e_{cd}, S_{11}$ không đổi thì $G_0$ và $G_{\text{realized}}$ cũng tăng đúng **$+3\text{ dB}$**!)*

### 10.3 Gỡ rối #3: Kiểm tra nhanh Nguyên lý nghịch đảo bị phá vỡ & Đổi `dBi ↔ dBd`
- **Tách rạch ròi "khối anten thụ động" và "cả cụm thu-phát tích cực":**
  - Xét **riêng bản thân chiếc anten kim loại thụ động** (chỉ đồng, đế FR4/Rogers, không khí): luôn tuyến tính, thụ động, đẳng hướng → **Đồ thị phát = Đồ thị thu** (**ĐÚNG** theo Nguyên lý nghịch đảo!).
  - Xét **cả cụm RF gồm `Anten + Ferrite Circulator + PA / LNA`**: **KHÔNG CÒN** nghịch đảo nữa! Lý do có 2 thủ phạm:
    1. **Bộ tuần hoàn từ tính (Ferrite Circulator):** dùng vật liệu ferrite đặt trong từ trường tĩnh nên có tính **dị hướng (không đối xứng chiều truyền)** — sóng từ cổng `PA` chỉ đi ra `Anten`, còn sóng thu từ `Anten` chỉ đi sang `LNA`!
    2. **PA (khuếch đại phát) và LNA (khuếch đại thu):** là linh kiện **tích cực / phi tuyến một chiều**, hệ số truyền tải chiều đi và chiều về hoàn toàn khác nhau!
- **Bí kíp đổi đơn vị `dBi ↔ dBd` không bao giờ nhầm:**  
  - Dipole nửa sóng $\lambda/2$ lý tưởng có $D_0 = 1.643 \approx 2.15\text{ dBi}$.
  - Vì chuẩn `dBi` dùng mốc **nhỏ hơn** (`0 dBi` < `2.15 dBi`), nên **cùng 1 anten thì con số `dBi` luôn LỚN HƠN `dBd` đúng `2.15 dB`!**
    $$G\text{ [dBi]} = G\text{ [dBd]} + 2.15 \qquad \Longleftrightarrow \qquad G\text{ [dBd]} = G\text{ [dBi]} - 2.15$$

### 10.4 Bài tập mồi tự khởi động (Dễ → Khá) trước khi làm Vòng 2
1. *(Siêu dễ)* Một anten trạm gốc ghi trên vỏ hộp **`8 dBd`**. Nó tương đương bao nhiêu **`dBi`**? *(Tự tính: $8 + 2.15 = 10.15\text{ dBi}$.)*
2. *(Dễ)* Một anten phát 2 chiều đo được $G_{\text{realized}} = 1.5\text{ dBi}$. Nếu thêm tấm phản xạ lý tưởng phía sau để gom sạch năng lượng về 1 chiều (giữ nguyên tổn hao & $S_{11}$), độ lợi thực tế mới xấp xỉ bao nhiêu `dBi`? *(Tự tính: $1.5 + 3.01 \approx 4.51\text{ dBi}$.)*
3. *(Khá)* Trong một buổi đo anten chảo vệ tinh kích thước $D = 2\text{ m}$ ở băng Ku ($f = 12\text{ GHz}$), tại sao người ta **bắt buộc** dùng **CATR** hoặc **Near-Field Scanner** thay vì phòng đo xa thông thường? *(Gợi ý: thử tính $R_{far} = 2D^2/\lambda$ xem dài gấp mấy lần sân bóng đá!)*

---

> **Sẵn sàng phục thù Vòng 2!** Hãy mở [`Bai_02_DeKiemTra_Vong2.md`](./Bai_02_DeKiemTra_Vong2.md) (4 câu hoàn toàn mới, thang 10.0 điểm) và chinh phục **10/10** để mở khóa Bài 03!
