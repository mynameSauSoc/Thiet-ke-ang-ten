# BÀI 04: LÀM CHỦ ĐỒ THỊ SMITH (SMITH CHART) & PHỐI HỢP TRỞ KHÁNG THỰC CHIẾN
*(Mạng chữ L, Biến áp $\lambda_g/4$, Mạng chữ $\Pi$ 3 pad 0402 — "Vũ khí phỏng vấn số 1" của Kỹ sư RF Viettel)*

> **Nguồn kiến thức:** Bổ sung chuyên sâu Pozar *Microwave Engineering* Ch.2 & Ch.5 cho Chương 2 Slide ET3280 (ĐHBKHN), kết hợp thực tế thiết kế PCB RF & case study anten Liang 2015.  
> **Mục tiêu sau bài này:** Bạn nhìn vào màn hình máy VNA hoặc HFSS hiện hình tròn Smith Chart là **đọc ngay được anten đang "lệch" về phía nào, cần hàn thêm Cuộn cảm $L$ hay Tụ điện $C$ nối tiếp/song song, tính ra chuẩn xác từng nH và pF** — và trả lời trôi chảy mọi câu hỏi Smith Chart trong vòng phỏng vấn kỹ sư RF lương 20 triệu tại Viettel!

---

## MỤC LỤC BÀI HỌC
1. [Tại sao người ta phát minh ra Đồ thị Smith?](#1-tai-sao-nguoi-ta-phat-minh-ra-do-thi-smith)
2. [Giải phẫu bản đồ Smith Chart trong 5 giây](#2-giai-phau-ban-do-smith-chart-trong-5-giay)
3. [La bàn 4 hướng di chuyển trên Smith Chart (Học 1 lần nhớ cả đời!)](#3-la-ban-4-huong-di-chuyen-tren-smith-chart)
4. [Ba vũ khí Phối hợp Trở kháng thực chiến](#4-ba-vu-khi-phoi-hop-tro-khang-thuc-chien)
   - 4.1. Mạng chữ L (2 linh kiện $L, C$) — Quy tắc chọn nhánh bất bại
   - 4.2. Biến áp phần tư bước sóng ($\lambda_g/4$ Transformer)
   - 4.3. Mạng chữ $\Pi$ (3 pad 0402 "bảo bối" trên mọi bo mạch PCB RF)
5. [Thực chiến case study: Kéo anten Liang 2015 về tâm $50\ \Omega$](#5-thuc-chien-case-study-liang-2015)
6. [Ba ví dụ mẫu giải chi tiết từng bước (Kiểm chứng 100% bằng Python)](#6-ba-vi-du-mau-giai-chi-tiet-tung-buoc)
7. [Bảng tra nhanh lỗi sai, bẫy đổi đơn vị & mẹo phỏng vấn Viettel](#7-bang-tra-nhanh-loi-sai-bay-doi-don-vi--meo-phong-van-viettel)

---

## 1. Tại sao người ta phát minh ra Đồ thị Smith?

### (a) Hình dung đời thường
Hãy tưởng tượng bạn đang lái xe đi tìm nhà ở Hà Nội mà **không có Google Maps**, chỉ có tờ giấy ghi tọa độ kiểu *"cách gốc 1.24 km theo hướng Đông Bắc, cộng thêm trở kháng vô cùng xa"*. Muốn vẽ một cái bản đồ chứa tất cả mọi ngôi nhà có thể có trên mặt đất (từ $0\ \Omega$ đến $+\infty\ \Omega$), tờ giấy thẳng bình thường phải **rộng vô hạn** — không tài nào in ra hay nhìn được trên màn hình!

Năm 1939, kỹ sư Phillip H. Smith nghĩ ra một phép "uốn cong kỳ diệu" (giống như chụp ảnh cả Trái Đất bằng ống kính mắt cá): **gói toàn bộ nửa mặt phẳng trở kháng vô hạn ($R \ge 0,\ X \in (-\infty, +\infty)$) vào gọn lỏn trong MỘT HÌNH TRÒN DUY NHẤT bán kính bằng 1!**

Trên tấm "bản đồ GPS tròn" đó:
- **Tâm hình tròn ($50\ \Omega$)** chính là **NHÀ** (nơi sóng truyền đi 100%, không bị dội ngược).
- **Vị trí hiện tại của anten** là chấm bạn đang đứng.
- **Khoảng cách từ chấm tới tâm** cho biết ngay sóng bị phản xạ nhiều hay ít.
- **Mắc thêm cuộn cảm $L$, tụ điện $C$ hay nối thêm dây** chính là **bẻ lái** chấm đó chạy dần về đúng tâm $50\ \Omega$!

### (b) Bản chất vật lý & Công thức chuẩn kỹ sư
Để dùng chung 1 tấm bản đồ cho mọi hệ thống ($50\ \Omega$, $75\ \Omega$, $100\ \Omega$...), ta luôn đi qua **2 bước biến đổi**:

**Bước 1 — Chuẩn hóa trở kháng** (chia cho trở kháng đặc tính đường truyền $Z_0$, thường $Z_0 = 50\ \Omega$):
$$z = \frac{Z}{Z_0} = \frac{R + jX}{Z_0} = r + jx$$
- $z$: trở kháng chuẩn hóa *(không đơn vị)*.
- $r = R/Z_0$: điện trở chuẩn hóa *(không đơn vị, với linh kiện thụ động luôn có $r \ge 0$)*.
- $x = X/Z_0$: điện kháng chuẩn hóa *(không đơn vị, $x > 0$ là tính cảm, $x < 0$ là tính dung)*.

**Bước 2 — Ánh xạ sang mặt phẳng hệ số phản xạ phức $\Gamma$:**
$$\Gamma = \frac{Z - Z_0}{Z + Z_0} = \frac{z - 1}{z + 1} = \Gamma_r + j\Gamma_i$$
- $\Gamma$: hệ số phản xạ điện áp phức *(không đơn vị)*.
- Khi $r \ge 0$ (mạch thụ động, không tự phát năng lượng), toán học chứng minh được **$|\Gamma| \le 1$** — tức MỌI giá trị trở kháng từ $0$ đến $\infty$ đều nằm gọn **bên trong hình tròn đơn vị**!

**Độ dài từ tâm tới điểm đo liên hệ trực tiếp với $S_{11}$ và $VSWR$:**
$$|S_{11}|_{\text{dB}} = 20\log_{10}(|\Gamma|), \qquad VSWR = \frac{1 + |\Gamma|}{1 - |\Gamma|}$$

> **Giới hạn áp dụng:** Đồ thị Smith tròn chuẩn ($|\Gamma| \le 1$) chỉ áp dụng cho tải thụ động ($R \ge 0$). Với mạch khuếch đại chủ động có thể có $R < 0$ (dao động/bất ổn), $|\Gamma|$ sẽ vượt ra ngoài vòng tròn bán kính 1 (Expanded Smith Chart).

---

## 2. Giải phẫu bản đồ Smith Chart trong 5 giây

![Giải phẫu đồ thị Smith Chart](./images/fig01_giai_phau_smith_chart.png)

### (a) Hình dung đời thường
Hãy coi tấm bản đồ Smith Chart như một quả địa cầu nhìn ngang:
- **Đường xích đạo ở giữa** là nơi "cân bằng lý tưởng" — không bị kéo lên (cảm) cũng không bị kéo xuống (dung), chỉ còn thuần điện trở ($x = 0$, tức **cộng hưởng!**).
- **Nửa bán cầu Bắc (trên xích đạo)** là **"Xứ sở Cuộn cảm"** ($+jx > 0$).
- **Nửa bán cầu Nam (dưới xích đạo)** là **"Xứ sở Tụ điện"** ($-jx < 0$).
- **Vòng tròn xanh lá ở giữa** là **"Vùng An Toàn"** ($|S_{11}| \le -10\text{ dB}$): miễn là bạn lái được chấm chui lọt vào trong cái vòng xanh này là sản phẩm đạt chuẩn công nghiệp!

### (b) 4 điểm mốc & 2 họ đường lưới phải thuộc nằm lòng

| Vị trí trên Smith Chart | Trở kháng chuẩn hóa $z$ | Trở kháng thực ($Z_0 = 50\ \Omega$) | Hệ số phản xạ $\Gamma$ | Ý nghĩa vật lý |
| :--- | :---: | :---: | :---: | :--- |
| **Tâm bản đồ** | $1 + j0$ | $50\ \Omega$ | $0$ | Khớp hoàn hảo ($S_{11} = -\infty\text{ dB}$, $VSWR = 1$) |
| **Mép trái ngoài cùng** | $0 + j0$ | $0\ \Omega$ | $-1$ | Ngắn mạch (Short) — phản xạ 100%, ngược pha $180^\circ$ |
| **Mép phải ngoài cùng** | $\infty$ | $\infty\ \Omega$ | $+1$ | Hở mạch (Open) — phản xạ 100%, cùng pha $0^\circ$ |
| **Đường xích đạo** | $r + j0$ | $R + j0\ \Omega$ | Thuần thực | Thuần trở / **Cộng hưởng** ($X_L = X_C$) |
| **Biên ngoài cùng** | $0 + jx$ | $0 + jX\ \Omega$ | $|\Gamma| = 1$ | Thuần kháng (không tiêu tán/bức xạ công suất) |

**Bảng quy đổi chuẩn $|Γ| \leftrightarrow VSWR \leftrightarrow |S_{11}|$ (cực hay bị hỏi phỏng vấn!):**
- $|\Gamma| = 0.00 \iff VSWR = 1.00 \iff |S_{11}| = -\infty\text{ dB}$ (Lý tưởng)
- $|\Gamma| = 0.10 \iff VSWR = 1.22 \iff |S_{11}| = -20.0\text{ dB}$ (Rất tốt)
- **$|\Gamma| = 0.316 \iff VSWR = 1.925 \iff |S_{11}| = -10.0\text{ dB}$** *(Chuẩn anten thông thường!)*
- **$|\Gamma| = 0.333 \iff VSWR = 2.00 \iff |S_{11}| = -9.54\text{ dB}$** *(Lưu ý kỹ: $VSWR = 2$ thực ra hơi kém $-10\text{ dB}$ khoảng $0.46\text{ dB}$ — nhiều người hay làm tròn nhầm là bằng nhau!)*
- $|\Gamma| = 1.00 \iff VSWR = \infty \iff |S_{11}| = 0\text{ dB}$ (Phản xạ toàn bộ)

**Đặc điểm 2 họ đường tròn trên đồ thị Smith:**
1. **Họ vòng tròn $r = \text{hằng số}$ (màu ĐỎ — tâm lệch sang PHẢI):** có tâm tại $\left(\frac{r}{r+1}, 0\right)$ và bán kính $\frac{1}{r+1}$. Tất cả đều tiếp xúc nhau tại mép phải $(\infty)$. **Vòng tròn đặc biệt $r = 1$ ($R = 50\ \Omega$)** đi xuyên qua ĐÚNG TÂM $(0, 0)$!
2. **Họ cung tròn $x = \text{hằng số}$ (cũng màu ĐỎ — tỏa ra từ mép phải):** phía trên dương ($+jx$), phía dưới âm ($-jx$).
3. **Họ vòng tròn $g = \text{hằng số}$ (màu XANH — tâm lệch sang TRÁI):** là **bản soi gương trái–phải** của vòng $r$, biểu diễn **Dẫn nạp chuẩn hóa** $y = 1/z = g + jb$ ($g = G \cdot Z_0$, $b = B \cdot Z_0$). **Vòng tròn đặc biệt $g = 1$ ($G = 20\text{ mS}$)** cũng đi xuyên qua ĐÚNG TÂM $(0, 0)$!

---

## 3. La bàn 4 hướng di chuyển trên Smith Chart

![La bàn 4 hướng di chuyển trên đồ thị Smith kép](./images/fig02_la_ban_4_huong_smith_chart.png)

### (a) Hình dung đời thường
Hãy nhớ đúng **1 quy tắc sống còn**:
- **Mắc NỐI TIẾP** (cắm linh kiện nằm **dọc theo** đường dây): **cộng Trở kháng ($Z$)** $\implies$ bạn **CHỈ được đi trên đường ray MÀU ĐỎ** (vòng $r$, lệch phải).
- **Mắc SONG SONG** (cắm linh kiện **từ đường dây rẽ xuống đất GND**): **cộng Dẫn nạp ($Y = 1/Z$)** $\implies$ bạn **CHỈ được đi trên đường ray MÀU XANH** (vòng $g$, lệch trái).

Vì sao tụ điện $C$ song song lại đi **XUỐNG DƯỚI** trên bản đồ Smith? Hãy nhớ rất dễ:
- Trên bản đồ trở kháng $Z$, **Hở mạch** ở mép phải $(+1, 0)$ và **Ngắn mạch** ở mép trái $(-1, 0)$.
- Với **Tụ điện $C$** càng to ($C \to \infty$, hoặc tần số rất cao): tụ trở nên như một **dây nối tắt (ngắn mạch)**.
  - Nếu **mắc SONG SONG** xuống đất $\implies$ kéo cả mạch chập xuống **Ngắn mạch $(-1, 0)$**! Vì $y = g + j\omega C Z_0$ có $b > 0$ nằm ở nửa dưới của mặt phẳng $\Gamma_Z$, nên nó chạy theo vòng xanh $g$ **XUỐNG DƯỚI (thuận chiều kim đồng hồ — CW)** về mép trái $(-1, 0)$!
- Với **Cuộn cảm $L$** càng to ($L \to \infty$): cuộn cảm trở nên như **hở mạch**.
  - Nếu **mắc NỐI TIẾP** $\implies$ chặn đứng dòng điện $\implies$ kéo cả mạch về **Hở mạch $(+1, 0)$**! Nó chạy theo vòng đỏ $r$ **LÊN TRÊN (thuận chiều kim đồng hồ — CW)** về mép phải $(+1, 0)$!

### (b) Bảng công thức & Chiều mũi tên kiểm chứng 100% bằng toán học

*(Kiểm chứng toán học trên mặt phẳng $\Gamma_Z = \frac{z-1}{z+1} = \frac{1-y}{1+y}$:)*

| Thao tác lắp mạch | Công thức cộng | Bám theo đường nào? | Hướng đi (theo mặt phẳng $Z$-Chart) | Điểm đích khi giá trị $\to \infty$ |
| :--- | :--- | :--- | :--- | :--- |
| **① Cuộn cảm $L$ NỐI TIẾP** | $z_{\text{mới}} = z + j\dfrac{\omega L}{Z_0}$ | Vòng **$r$ (ĐỎ, lệch phải)** | **Thuận KĐH (CW)** — đi lên phía trên | Hở mạch $(+1, 0)$ |
| **② Tụ điện $C$ NỐI TIẾP** | $z_{\text{mới}} = z - j\dfrac{1}{\omega C Z_0}$ | Vòng **$r$ (ĐỎ, lệch phải)** | **Ngược KĐH (CCW)** — đi xuống phía dưới | *(khi $C \to 0$: Hở mạch $+1,0$; khi $C \to \infty$: đứng yên tại $z$)* |
| **③ Tụ điện $C$ SONG SONG** | $y_{\text{mới}} = y + j(\omega C Z_0)$ | Vòng **$g$ (XANH, lệch trái)** | **Thuận KĐH (CW)** — đi xuống nửa dưới | Ngắn mạch $(-1, 0)$ |
| **④ Cuộn cảm $L$ SONG SONG** | $y_{\text{mới}} = y - j\dfrac{Z_0}{\omega L}$ | Vòng **$g$ (XANH, lệch trái)** | **Ngược KĐH (CCW)** — đi lên nửa trên | *(khi $L \to 0$: Ngắn mạch $-1,0$; khi $L \to \infty$: đứng yên tại $y$)* |
| **⑤ Đường truyền dài $l$ (về phía nguồn)** | $\Gamma(l) = \Gamma_L e^{-j 2\beta l}$ | Vòng tròn **đồng tâm** ($|\Gamma|$ không đổi) | **Thuận KĐH (CW)** *(ngược lại nếu đi về phía tải)* | 1 vòng $360^\circ = \mathbf{0.5\lambda_g}$; nửa vòng $180^\circ = \mathbf{0.25\lambda_g}$ |

**Một phép màu cực kỳ quan trọng của đường truyền dài $\lambda_g/4$ (xoay đúng $180^\circ$):**
- $\Gamma(l = \lambda_g/4) = \Gamma_L e^{-j\pi} = -\Gamma_L$ $\implies$ **Điểm mới nằm đối xứng qua đúng TÂM!**
- Về mặt trở kháng:
  $$Z_{\text{in}} = \frac{Z_0^2}{Z_L} \iff z_{\text{in}} = \frac{1}{z_L} = y_L$$
- Nghĩa là **đoạn dây $\lambda_g/4$ biến Ngắn mạch ($0\ \Omega$) thành Hở mạch ($\infty\ \Omega$), biến Hở mạch thành Ngắn mạch, và biến điểm $z$ thành đúng dẫn nạp $y$ của nó!** *(Trong mạch RF, kỹ sư dùng đúng tính chất này để tạo đường cấp nguồn DC "RF Choke" bằng dây $\lambda/4$ mà không làm ngắn mạch tín hiệu RF!)*

---

## 4. Ba vũ khí Phối hợp Trở kháng thực chiến

### 4.1. Mạng chữ L (2 linh kiện $L, C$) — Quy tắc chọn nhánh bất bại

#### (a) Hình dung đời thường
Hãy tưởng tượng trên bản đồ có **hai đường cao tốc đi thẳng vào "Nhà" (tâm $50\ \Omega$)**:
- Đường cao tốc **màu đỏ** ($r = 1$) — muốn chạy trên đường này, bạn phải dùng linh kiện **NỐI TIẾP**.
- Đường cao tốc **màu xanh** ($g = 1$) — muốn chạy trên đường này, bạn phải dùng linh kiện **SONG SONG**.

Muốn đi từ điểm anten bất kỳ về tâm $50\ \Omega$ bằng **đúng 2 bước nhảy** (1 song song + 1 nối tiếp):
1. **Bước nhảy 1** dùng để **nhảy từ chỗ đứng đáp trúng 1 trong 2 đường cao tốc ($r = 1$ hoặc $g = 1$)**.
2. **Bước nhảy 2** dùng để **chạy thẳng trên đường cao tốc đó về đúng tâm $50\ \Omega$!**

#### (b) Quy tắc vàng chọn thứ tự Nối tiếp trước hay Song song trước (Pozar Ch.5)
Nhìn vị trí điểm tải chuẩn hóa $z_L = r_L + jx_L$:
- **Trường hợp 1 — $z_L$ nằm BÊN TRONG vòng $r = 1$** (tức **$r_L > 1 \iff R_L > Z_0$**, thường gặp ở anten vá/dipole mép cạnh):
  - Phải mắc **SONG SONG trước** (sát phía anten) để đi theo vòng $g$ đáp trúng vòng **$r = 1$**, sau đó mắc **NỐI TIẾP** (phía nguồn $50\ \Omega$) để chạy về tâm!
- **Trường hợp 2 — $z_L$ nằm BÊN TRONG vòng $g = 1$** (tức **$g_L > 1$**, hoặc đơn giản với tải thuần trở **$R_L < Z_0$**, như monopole $20\text{–}36\ \Omega$):
  - Phải mắc **NỐI TIẾP trước** (sát phía anten) để đi theo vòng $r$ đáp trúng vòng **$g = 1$**, sau đó mắc **SONG SONG** (phía nguồn $50\ \Omega$) để chạy về tâm!
- *(Nếu điểm nằm trong "vùng cấm" ở giữa — không trong $r=1$ cũng không trong $g=1$, cả 2 cách đều dùng được và có tới 4 nghiệm!)*

**Tóm tắt cực dễ nhớ (với tải thuần trở $R_L$):**
> **Linh kiện SONG SONG luôn quay về phía điện trở LỚN ($R_{\text{lớn}}$); linh kiện NỐI TIẾP luôn quay về phía điện trở NHỎ ($R_{\text{nhỏ}}$)!**

#### (c) Công thức giải tích nhanh cho tải thuần trở $R_L \leftrightarrow Z_0$
Đặt $R_{\text{lớn}} = \max(R_L, Z_0)$ và $R_{\text{nhỏ}} = \min(R_L, Z_0)$:
1. **Hệ số phẩm chất (bậc phối hợp) $Q$:**
   $$Q = \sqrt{\frac{R_{\text{lớn}}}{R_{\text{nhỏ}}} - 1}$$
2. **Độ lớn điện kháng nối tiếp $X_s$ (phía $R_{\text{nhỏ}}$):**
   $$|X_s| = Q \cdot R_{\text{nhỏ}} \quad (\Omega)$$
3. **Độ lớn điện kháng/điện nạp song song $X_p, B_p$ (phía $R_{\text{lớn}}$):**
   $$|X_p| = \frac{R_{\text{lớn}}}{Q} \quad (\Omega), \qquad |B_p| = \frac{1}{|X_p|} = \frac{Q}{R_{\text{lớn}}} \quad (\text{S})$$
4. **Chọn 1 trong 2 cặp linh kiện ngược dấu nhau:**
   - **Cấu hình Thông thấp (Low-Pass — được ưa chuộng nhất trên PCB vì lọc bớt hài bậc cao từ bộ khuếch đại PA!):** **$L$ nối tiếp** ($L = \dfrac{|X_s|}{2\pi f}$) + **$C$ song song** ($C = \dfrac{|B_p|}{2\pi f}$).
   - **Cấu hình Thông cao (High-Pass — hay dùng khi cần chặn dòng DC):** **$C$ nối tiếp** ($C = \dfrac{1}{2\pi f |X_s|}$) + **$L$ song song** ($L = \dfrac{|X_p|}{2\pi f}$).

> **Giới hạn áp dụng:** Mạng chữ L chỉ khớp hoàn hảo tại **1 tần số điểm $f_0$** và bạn **không tự chọn được hệ số $Q$** (băng thông bị khóa cứng bởi tỷ số $R_{\text{lớn}}/R_{\text{nhỏ}}$). Khi $R_{\text{lớn}}/R_{\text{nhỏ}}$ quá lớn (ví dụ $500\ \Omega \to 5\ \Omega$), $Q$ rất cao làm băng thông hẹp tí hon và tổn hao cuộn cảm SMT tăng mạnh!

---

### 4.2. Biến áp phần tư bước sóng ($\lambda_g/4$ Transformer)

![Biến áp lambda/4 và mạng Pi 3 pad 0402](./images/fig04_bien_ap_lambda4_va_mang_Pi_PCB.png)

#### (a) Hình dung đời thường
Giống như một "cái bậc thang chuyển tiếp" giữa hai ống nước to và nhỏ: nếu bạn nối đột ngột ống nước đường kính lớn vào ống nhỏ, nước sẽ dội ngược. Nếu chèn ở giữa một đoạn ống cỡ trung bình dài đúng **1/4 bước sóng**, sóng phản xạ ở đầu vào và sóng phản xạ ở đầu ra sẽ **lệch pha nhau đúng $180^\circ$ ($\lambda/4$ đi + $\lambda/4$ về = $\lambda/2$)** nên **tự triệt tiêu hoàn toàn nhau!**

#### (b) Công thức & Điều kiện áp dụng
Để khớp tải **thuần trở** $R_L$ vào đường truyền $Z_0$, ta chèn đoạn đường truyền có:
- **Trở kháng đặc tính (trung bình nhân):**
  $$Z_q = \sqrt{Z_0 \cdot R_L} \quad (\Omega)$$
- **Chiều dài vật lý trên mạch in PCB (bắt buộc chia $\sqrt{\varepsilon_{reff}}$!):**
  $$\lambda_0 = \frac{c}{f_0}, \qquad \lambda_g = \frac{\lambda_0}{\sqrt{\varepsilon_{reff}}}, \qquad l = \frac{\lambda_g}{4}$$
  - $c \approx 3 \times 10^8\text{ m/s}$: vận tốc ánh sáng trong chân không.
  - $\varepsilon_{reff}$: hằng số điện môi hiệu dụng của đường microstrip *(không đơn vị)*.

*(Trên đồ thị Smith chuẩn hóa theo $Z_q$, đoạn dây $\lambda_g/4$ quay đúng một **nửa vòng $180^\circ$ thuận chiều kim đồng hồ** từ $z_q = R_L/Z_q$ về $z_q = Z_0/Z_q$ — xem hình A2 ở trên!)*

> **Ứng dụng thực chiến:** Cực kỳ phổ biến ở bộ chia công suất Wilkinson và **mạng cấp nguồn cho mảng anten Patch** (sẽ học kỹ ở Bài 06–07)!  
> **Giới hạn áp dụng:** Chỉ dùng được cho **tải thuần trở** ($R_L + j0$, hoặc phải nối dài tải một đoạn để khử phần ảo trước) và **băng thông hẹp** (vì chỉ dài đúng $\lambda_g/4$ tại $f_0$). Muốn băng thông rộng, kỹ sư ghép nối tiếp **nhiều bậc $\lambda_g/4$** (biến áp Nhị thức/Binomial hoặc Chebyshev).

---

### 4.3. Mạng chữ $\Pi$ (3 pad 0402 "bảo bối" trên mọi bo mạch PCB RF)

#### (a) Tại sao 99% bo mạch PCB RF tại Viettel luôn đặt sẵn 3 pad 0402 hình chữ $\Pi$?
Khi bạn mô phỏng trên HFSS, anten nằm trơ trọi trong không khí lý tưởng nên có thể ra $|S_{11}| = -20\text{ dB}$. Nhưng khi **sản xuất thật ngoài đời**:
- Anten bị nhốt sát **vỏ nhựa, pin Lithium, màn hình kim loại, bàn tay người cầm**.
- Bo mạch FR-4 thật có **sai số $\varepsilon_r$ ($\pm 5\text{–}10\%$)**, sai số ăn mòn đồng, điện dung ký sinh chân linh kiện và đầu nối SMA/U.FL.
- Kết quả: trở kháng bị **trôi văng khỏi vòng $-10\text{ dB}$!**

Nếu không chừa sẵn 3 pad 0402 (cỡ $1.0 \times 0.5\text{ mm}$) tạo thành hình chữ $\Pi$ (pad $Z_1$ song song phía nguồn — pad $Z_2$ nối tiếp ở giữa — pad $Z_3$ song song phía anten), bạn sẽ phải **bỏ nguyên lô PCB chờ 2 tuần đặt mạch mới**!

#### (b) Sức mạnh biến hóa 4-trong-1 trên CÙNG 1 footprint (chỉ tốn $2 \times 3\text{ mm}$ PCB!)
1. **Nối thẳng (mặc định lần test đầu):** $Z_1 = \text{DNP}$ (bỏ trống), $Z_2 = 0\ \Omega$ (hoặc tụ chặn DC), $Z_3 = \text{DNP}$ $\to$ đo $S_{11}$ thật bằng máy VNA.
2. **Mạng L-xuôi (khi $R_A > 50\ \Omega$):** $Z_1 = \text{DNP}$, lắp $Z_3$ (song song phía anten) + $Z_2$ (nối tiếp phía nguồn).
3. **Mạng L-ngược (khi $R_A < 50\ \Omega$):** lắp $Z_2$ (nối tiếp phía anten) + $Z_1$ (song song phía nguồn), $Z_3 = \text{DNP}$.
4. **Mạng $\Pi$ đầy đủ (3 linh kiện):** cho phép **tự do chọn hệ số $Q$** để vừa điều chỉnh độ rộng băng thông, vừa tạo mạch **lọc thông thấp chặn hài bậc 2, bậc 3** (rất cần để vượt bài đo phát xạ giả EMC/FCC/QCVN!).

---

## 5. Thực chiến case study: Kéo anten Liang 2015 về tâm $50\ \Omega$

![Thực chiến phối hợp trở kháng anten Liang 2015](./images/fig03_vi_du_phoi_hop_mang_L_va_Liang2015.png)

Xét kết quả mô phỏng **anten Liang 2015** tại tần số $f_0 = 2.41\text{ GHz}$:
$$Z_L = 54.9 - j38.8\ \Omega \implies z_L = \frac{Z_L}{50} = 1.098 - j0.776$$
- Kiểm tra ban đầu: $|\Gamma| = 0.350 \implies |S_{11}| = \mathbf{-9.13\text{ dB}}$ ($VSWR = 2.08$) $\to$ **VỪA TRƯỢT chuẩn $-10\text{ dB}$!**
- Vì $r_L = 1.098 > 1$, điểm $z_L$ nằm **TRONG vòng đỏ $r = 1$** (nhưng **ngoài vòng xanh $g = 1$**).

**So sánh 2 cách xử lý thực tế như kỹ sư Viettel:**

1. **Cách 1 — Rút gọn 1 linh kiện (mẹo thực chiến cực gọn!):**
   - Thấy phần thực $R_L = 54.9\ \Omega$ đã **rất sát $50\ \Omega$**, chỉ bị lệch phần ảo $-j38.8\ \Omega$ (tính dung).
   - Mắc **1 cuộn cảm nối tiếp** có cảm kháng $+j38.8\ \Omega$:
     $$L = \frac{38.8}{2\pi \times 2.41 \times 10^9} = \mathbf{2.56\text{ nH}}$$
   - Trở kháng sau bù: $Z_{\text{in}} = 54.9 + j0\ \Omega \implies |S_{11}| = \mathbf{-26.6\text{ dB}}$ ($VSWR = 1.10$). *Chỉ tốn đúng 1 linh kiện rẻ tiền!*

2. **Cách 2 — Mạng chữ L chuẩn xác (về ĐÚNG tâm $50.0 + j0\ \Omega$):**
   - Vì $r_L = 1.098 > 1$, bắt buộc phải **mắc SONG SONG trước ở phía anten** (đi theo vòng $g_L = \text{Re}(1/z_L) = 0.6074$, phần ảo ban đầu $b_L = +0.4293$).
   - Để đáp trúng vòng $r = 1$, cần $\dfrac{g_L}{g_L^2 + b_{\text{mid}}^2} = 1 \implies b_{\text{mid}} = \pm\sqrt{g_L - g_L^2} = \pm 0.4883$.
     - *Nghiệm trên ($b_{\text{mid}} = +0.4883$):* cần tụ song song rất nhỏ $\Delta b = +0.0591 \implies C_p = 0.078\text{ pF}$ (quá nhỏ so với điện dung ký sinh của pad 0402 $\sim 0.1\text{–}0.2\text{ pF}$, khó hàn chuẩn ngoài thực tế!).
     - *Nghiệm dưới ($b_{\text{mid}} = -0.4883$, **vẽ trên hình `fig03`**):* cần cuộn cảm song song $\Delta b = -0.4883 - 0.4293 = -0.9176$:
       $$L_p = \frac{Z_0}{|\Delta b|\cdot 2\pi f_0} = \frac{50}{0.9176 \times 2\pi \times 2.41 \times 10^9} = \mathbf{3.60\text{ nH}}$$
     - Điểm trung gian lúc này chạm đúng vòng $r = 1$: $z_{\text{mid}} = 1 / (0.6074 - j0.4883) = 1.000 + j0.8040$.
     - Bước cuối: mắc **tụ điện nối tiếp** để khử $+j0.8040$ ($X_C = -0.8040 \times 50 = -40.2\ \Omega$):
       $$C_s = \frac{1}{2\pi \times 2.41 \times 10^9 \times 40.2} = \mathbf{1.64\text{ pF}}$$
   - **Kiểm chứng ngược:** $Z_{\text{in}} = (Z_L \parallel j\omega L_p) + \frac{1}{j\omega C_s} = \mathbf{50.00 + j0.00\ \Omega}$! *(Cả $L_p = 3.6\text{ nH}$ và $C_s = 1.6\text{–}1.64\text{ pF}$ đều là trị số thương mại E24 sẵn có của Murata/TDK!)*

---

## 6. Ba ví dụ mẫu giải chi tiết từng bước

### Ví dụ 1 (Cơ bản — Đọc Smith Chart & xoay đường truyền)
Cho tải $Z_L = 50 + j50\ \Omega$ nối vào đường truyền $Z_0 = 50\ \Omega$.  
**(a)** Tính $z_L$, $\Gamma_L$, $|S_{11}|$ (dB) và $VSWR$.  
**(b)** Nếu nối thêm đoạn cáp $50\ \Omega$ dài $l = \lambda_g/8$ về phía nguồn, $Z_{\text{in}}$ bằng bao nhiêu? Nếu dài $l = \lambda_g/4$ thì sao?

**Lời giải từng bước:**
- **(a)** Chuẩn hóa: $z_L = \frac{50 + j50}{50} = \mathbf{1 + j1}$.
  - Hệ số phản xạ:
    $$\Gamma_L = \frac{(1+j1)-1}{(1+j1)+1} = \frac{j1}{2+j1} = \frac{j(2-j)}{4+1} = \mathbf{0.2 + j0.4}$$
  - Độ lớn: $|\Gamma_L| = \sqrt{0.2^2 + 0.4^2} = \sqrt{0.20} = \mathbf{0.4472}$, góc pha $\angle\Gamma_L = \arctan(0.4/0.2) = +63.43^\circ$.
  - Hệ số phản xạ dB: $|S_{11}| = 20\log_{10}(0.4472) = \mathbf{-6.99\text{ dB}}$ *(trượt chuẩn $-10\text{ dB}$!)*.
  - $VSWR = \frac{1 + 0.4472}{1 - 0.4472} = \mathbf{2.62}$.
- **(b)** Xoay về phía nguồn (**thuận KĐH**, góc trừ đi $2\beta l$):
  - Với $l = \lambda_g/8$: góc quay $= -360^\circ \times \frac{0.125}{0.5} = -90^\circ$ (nhân với $e^{-j90^\circ} = -j$):
    $$\Gamma_{\text{in}} = (0.2 + j0.4)(-j) = 0.4 - j0.2$$
    $$z_{\text{in}} = \frac{1 + \Gamma_{\text{in}}}{1 - \Gamma_{\text{in}}} = \frac{1.4 - j0.2}{0.6 + j0.2} = 2 - j1 \implies Z_{\text{in}} = \mathbf{100 - j50\ \Omega}$$
  - Với $l = \lambda_g/4$: quay đúng $-180^\circ$ ($\Gamma_{\text{in}} = -\Gamma_L$):
    $$Z_{\text{in}} = \frac{Z_0^2}{Z_L} = \frac{50^2}{50 + j50} = \frac{2500(50 - j50)}{50^2 + 50^2} = \mathbf{25 - j25\ \Omega}$$
    *(Chú ý: $z_{\text{in}} = 0.5 - j0.5$ đúng bằng $y_L = 1/(1+j1)$!)*

---

### Ví dụ 2 (Trung bình — Thiết kế mạng chữ L hoàn chỉnh từ A đến Z)
Thiết kế mạng chữ L thông thấp (Low-pass) để khớp hoàn hảo một anten đơn cực có $Z_A = 20 + j0\ \Omega$ vào đường truyền $Z_0 = 50\ \Omega$ tại $f = 2.4\text{ GHz}$.

**Lời giải từng bước:**
- **Bước 1 — Chọn cấu hình:** Vì $R_A = 20\ \Omega < Z_0 = 50\ \Omega$, nhánh **nối tiếp đặt phía anten ($20\ \Omega$)**, nhánh **song song đặt phía nguồn ($50\ \Omega$)**.
  - Để được mạch **Thông thấp (Low-pass)**: dùng **$L$ nối tiếp** (phía anten) + **$C$ song song** (phía nguồn).
- **Bước 2 — Tính hệ số $Q$:**
  $$Q = \sqrt{\frac{R_{\text{lớn}}}{R_{\text{nhỏ}}} - 1} = \sqrt{\frac{50}{20} - 1} = \sqrt{1.5} = \mathbf{1.2247}$$
- **Bước 3 — Tính điện kháng/điện nạp:**
  $$X_s = Q \cdot R_{\text{nhỏ}} = 1.2247 \times 20 = \mathbf{24.49\ \Omega}$$
  $$B_p = \frac{Q}{R_{\text{lớn}}} = \frac{1.2247}{50} = \mathbf{0.02449\text{ S} = 24.49\text{ mS}} \quad \left(\text{tương đương } X_p = \frac{1}{B_p} = 40.82\ \Omega\right)$$
- **Bước 4 — Đổi sang $L$ (nH) và $C$ (pF) tại $f = 2.4\text{ GHz}$:** *(Nhắc: $2\pi f = 2\pi \times 2.4 \times 10^9 = 1.50796 \times 10^{10}\text{ rad/s}$!)*
  $$L = \frac{X_s}{2\pi f} = \frac{24.49}{1.50796 \times 10^{10}} = 1.624 \times 10^{-9}\text{ H} = \mathbf{1.62\text{ nH}}$$
  $$C = \frac{B_p}{2\pi f} = \frac{0.02449}{1.50796 \times 10^{10}} = 1.624 \times 10^{-12}\text{ F} = \mathbf{1.62\text{ pF}}$$
  *(Sự trùng hợp thú vị: khi $Z_0 = 50\ \Omega$, $R_A = 20\ \Omega$ thì $R_A \cdot Z_0 = 1000$, nên $L/\text{nH} = C/\text{pF} = 1.62$!)*
  *(Cũng có nghiệm Thông cao đối xứng: $C_s = 2.71\text{ pF}$ nối tiếp + $L_p = 2.71\text{ nH}$ song song.)*
- **Bước 5 — Kiểm chứng ngược lại (thói quen sống còn của kỹ sư!):**
  - Sau khi thêm $L$ nối tiếp: $Z_{\text{mid}} = 20 + j24.49\ \Omega \implies Y_{\text{mid}} = \frac{1}{20 + j24.49} = \frac{20 - j24.49}{400 + 600} = 0.020 - j0.02449\text{ S}$.
  - Cộng thêm $C$ song song ($+j0.02449\text{ S}$): $Y_{\text{in}} = 0.020 + j0\text{ S}$.
  - Nghịch đảo ra trở kháng: $Z_{\text{in}} = \frac{1}{0.020} = \mathbf{50.00 + j0.00\ \Omega}$! *(Đúng tuyệt đối 100%!)*

---

### Ví dụ 3 (Thực chiến PCB — Thiết kế biến áp $\lambda_g/4$ cho nhánh mảng anten)
Một nhánh anten Patch có trở kháng $R_L = 100\ \Omega$ tại $f_0 = 2.4\text{ GHz}$, đặt trên đế PCB có $\varepsilon_{reff} = 3.2$. Hãy thiết kế đoạn biến áp $\lambda_g/4$ khớp về $Z_0 = 50\ \Omega$.

**Lời giải từng bước:**
1. **Kiểm tra khi chưa phối hợp:** $|\Gamma| = \frac{100-50}{100+50} = 0.333 \implies |S_{11}| = -9.54\text{ dB}$ ($VSWR = 2.00$) $\to$ chưa đạt chuẩn $-10\text{ dB}$.
2. **Trở kháng đặc tính đoạn biến áp:**
   $$Z_q = \sqrt{Z_0 \cdot R_L} = \sqrt{50 \times 100} = \sqrt{5000} = \mathbf{70.71\ \Omega}$$
3. **Bước sóng chân không & bước sóng dẫn sóng:**
   $$\lambda_0 = \frac{3 \times 10^8}{2.4 \times 10^9} = 0.125\text{ m} = 125.0\text{ mm}$$
   $$\lambda_g = \frac{\lambda_0}{\sqrt{\varepsilon_{reff}}} = \frac{125.0}{\sqrt{3.2}} = \mathbf{69.88\text{ mm}}$$
4. **Chiều dài vật lý đoạn microstrip $70.71\ \Omega$:**
   $$l = \frac{\lambda_g}{4} = \frac{69.88}{4} = \mathbf{17.47\text{ mm}}$$
   *(Kiểm chứng hình vẽ: nhìn lại phần A1 trong `fig04` ở trên — độ rộng đường $70.7\ \Omega$ nằm giữa đường $50\ \Omega$ rộng và đường $100\ \Omega$ hẹp!)*

---

## 7. Bảng tra nhanh lỗi sai, bẫy đổi đơn vị & mẹo phỏng vấn Viettel

| Bẫy hay mắc nhất | Hậu quả | Cách tránh tuyệt đối |
| :--- | :--- | :--- |
| **Quên chuẩn hóa $Z_0$** trước khi tra Smith Chart | Tra sai hoàn toàn vị trí vòng $r, g$ | Luôn chia $z = Z/Z_0$ ngay bước 1! |
| **Nhầm chiều tụ/cuộn cảm song song** trên $Z$-Chart | Vẽ ngược mũi tên, bị đánh rớt phỏng vấn | Dùng đúng bảng La bàn Mục 3: **L nối tiếp = CW (về Hở), C song song = CW (về Ngắn)**. |
| **Quên chia $2\pi$** khi đổi $X \leftrightarrow L, C$ | Sai kết quả đúng $6.28$ lần! | Nhớ: $L = X/\omega$, $C = B/\omega$ với $\omega = 2\pi f$. |
| **Nhầm đơn vị GHz, nH, pF** | Lệch $10^3$ lần | Quy đổi chuẩn SI: $\text{GHz} = 10^9$, $\text{nH} = 10^{-9}$, $\text{pF} = 10^{-12}$, $\text{mS} = 10^{-3}$. |
| **Lấy nhầm $\lambda_0/4$ thay vì $\lambda_g/4$ trên PCB** | Lệch tần số cộng hưởng gần gấp đôi! | Trên mạch in FR-4 ($\varepsilon_{reff} \approx 3.2\text{–}3.6$), dây luôn ngắn hơn không khí gần $\sqrt{\varepsilon_{reff}} \approx 1.8$ lần. |
| **Tưởng 1 linh kiện nối tiếp khớp được MỌI anten** | Kẹt mãi ở ngoài vòng $-10\text{ dB}$ | Nếu vòng $r$ của anten **không cắt vào vùng xanh $|\Gamma| \le 0.316$** (tức $R_A < 26\ \Omega$ hoặc $R_A > 96.3\ \Omega$), 1 linh kiện nối tiếp **KHÔNG BAO GIỜ** kéo nổi vào $-10\text{ dB}$ — bắt buộc dùng mạng 2 linh kiện! |
| **Làm tròn $VSWR = 2 \iff -10\text{ dB}$** | Kỹ sư khó tính sẽ vặn ngay! | Nhớ chính xác: $-10\text{ dB} \iff VSWR = 1.925$; $VSWR = 2.00 \iff -9.54\text{ dB}$. |

---

## 8. 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến RF (Tải phức Absorption, Single-Stub & Low-pass vs High-pass)

> *Mục này được bổ sung trực tiếp sau Đánh giá Vòng 1 (8.50/10.0) để bít kín **3 lỗ hổng thực chiến** khiến nhiều ứng viên rớt vòng phỏng vấn cuối tại Viettel: (1) phối hợp tải phức bằng kỹ thuật Hấp thụ (Absorption), (2) phối hợp bằng Dây chêm mạch in (Single-Stub) ở dải > 5 GHz, và (3) chọn đúng Low-pass vs High-pass & bẫy băng thông $Q$.*

![Gỡ rối Vòng 2: Kỹ thuật Hấp thụ tải phức, Single-Stub và Low-pass vs High-pass](./images/fix04_tai_phuc_absorption_va_single_stub.png)

---

### 8.1. Kỹ thuật Hấp thụ (Absorption) — Phối hợp TẢI PHỨC chỉ dùng ĐÚNG 2 linh kiện!

#### (a) Hình dung đời thường
Giả sử bạn cần bắc một cái cầu cao đúng **23 m** để qua sông, nhưng bờ đất bên phía anten đã **nhô sẵn lên cao 25 m** rồi!
- **Người mới làm (ngây thơ — tốn 3 linh kiện):** Đập bằng hết 25 m xuống mặt đất (linh kiện 1) $\to$ xây lại từ 0 lên đúng 23 m (linh kiện 2) $\to$ lắp linh kiện song song kéo về $50\ \Omega$ (linh kiện 3). Vừa tốn tiền BOM, vừa tốn diện tích PCB, vừa tăng suy hao nhiệt!
- **Kỹ sư RF Viettel (thông minh — CHỈ 2 linh kiện):** **Hấp thụ (gộp)** luôn 23 m vào 25 m có sẵn, rồi chỉ **gọt bớt đúng 2 m dư** ($23 - 25 = -2\text{ m}$)! Hoặc nếu bờ đất mới cao 10 m thì chỉ **đắp thêm đúng 13 m** ($23 - 10 = +13\text{ m}$)!

#### (b) Quy trình 4 bước siêu nhỏ cho tải phức $Z_A = R_A + jX_A$ (khi $R_A < Z_0$)
1. **Bước 1 — Coi như tạm quên $X_A$, tính $Q$ chỉ theo phần thực $R_A$:**
   $$Q = \sqrt{\frac{Z_0}{R_A} - 1}$$
2. **Bước 2 — Tính TỔNG điện kháng nối tiếp yêu cầu** để nhảy từ vòng $r_A$ sang chạm đúng vòng $g = 1$:
   $$X_{s,\text{tổng}} = \pm Q \cdot R_A \quad (\Omega)$$
   *(Chọn dấu **$+$** nếu muốn bước 2 dùng **tụ song song $C_p$**; chọn dấu **$-$** nếu muốn bước 2 dùng **cuộn cảm song song $L_p$**).*
3. **Bước 3 — "Hấp thụ" phần ảo $X_A$ có sẵn của anten:**
   $$X_{\text{thêm}} = X_{s,\text{tổng}} - X_A \quad (\Omega)$$
   - Nếu $X_{\text{thêm}} > 0$: mắc thêm **cuộn cảm $L$ nối tiếp** ($L = \dfrac{X_{\text{thêm}}}{2\pi f}$).
   - Nếu $X_{\text{thêm}} < 0$: mắc thêm **tụ điện $C$ nối tiếp** ($C = \dfrac{1}{2\pi f |X_{\text{thêm}}|}$).
4. **Bước 4 — Tính nhánh song song phía nguồn $Z_0 = 50\ \Omega$:**
   $$|B_p| = \frac{Q}{Z_0} \quad (\text{S})$$
   - Nếu bước 2 chọn $+Q R_A$: mắc **tụ điện $C_p = \dfrac{|B_p|}{2\pi f}$ song song**.
   - Nếu bước 2 chọn $-Q R_A$: mắc **cuộn cảm $L_p = \dfrac{1}{2\pi f |B_p|}$ song song**.

*(Ghi chú tương tự khi $R_A > Z_0$: chuyển sang dẫn nạp $Y_A = G_A + jB_A$, tính $Q = \sqrt{R_A/Z_0 - 1}$ — hoặc chính xác hơn $Q = \sqrt{\frac{1}{G_A Z_0} - 1}$ — rồi **hấp thụ $B_A$ vào nhánh song song phía anten**!)*

#### Ví dụ mẫu 8.1 — Kiểm chứng 100% bằng Python (`Z_A = 15 + j25 Ω @ 2.4 GHz`)
Một anten có trở kháng phức $Z_A = 15 + j25\ \Omega$ tại $f = 2.4\text{ GHz}$ ($S_{11} = -4.19\text{ dB}$, quá tệ!). Hãy khớp về $50\ \Omega$ chỉ bằng **2 linh kiện** (theo nhánh $X_{s,\text{tổng}} > 0$).

- **Bước 1:** $Q = \sqrt{\frac{50}{15} - 1} = \sqrt{2.3333} = \mathbf{1.5275}$.
- **Bước 2:** $X_{s,\text{tổng}} = +Q \cdot R_A = +1.5275 \times 15 = \mathbf{+22.91\ \Omega}$.
- **Bước 3 (Hấp thụ):** Vì anten đã có sẵn $+j25\ \Omega$:
  $$X_{\text{thêm}} = 22.91 - 25 = \mathbf{-2.09\ \Omega} \quad (< 0 \implies \text{TỤ ĐIỆN nối tiếp!})$$
  $$C_s = \frac{1}{2\pi \times 2.4 \times 10^9 \times 2.087} = \mathbf{31.77\text{ pF}}$$
- **Bước 4 (Song song phía nguồn $50\ \Omega$):**
  $$B_p = \frac{Q}{50} = \frac{1.5275}{50} = \mathbf{30.55\text{ mS}} \implies C_p = \frac{0.03055}{2\pi \times 2.4 \times 10^9} = \mathbf{2.03\text{ pF}}$$
- **Kiểm chứng ngược:**
  - $Z_{\text{mid}} = (15 + j25) - j2.09 = 15 + j22.91\ \Omega$.
  - $Y_{\text{mid}} = \frac{1}{15 + j22.91} = \frac{15 - j22.91}{15^2 + 22.91^2} = \frac{15 - j22.91}{750} = 0.020 - j0.03055\text{ S}$.
  - Cộng $C_p$ ($+j0.03055\text{ S}$): $Y_{\text{in}} = 0.020 + j0\text{ S} \implies Z_{\text{in}} = \mathbf{50.00 + j0.00\ \Omega}$!
- **Lưu ý thực chiến kỹ sư:** Trị số $C_s = 31.8\text{ pF}$ ở $2.4\text{ GHz}$ khá lớn — cần kiểm tra datasheet tụ 0402 xem tần số tự cộng hưởng **SRF** có cao hơn $2.4\text{ GHz}$ không (thường tụ 0402 trên $20\text{ pF}$ dễ chạm SRF quanh $1.5\text{–}2.5\text{ GHz}$!). Nếu chạm SRF, ta chọn nghiệm đối xứng **High-pass** ($C_s = 1.38\text{ pF}$ nối tiếp + $L_p = 2.17\text{ nH}$ song song — rất sạch ở $2.4\text{ GHz}$!).

---

### 8.2. Phối hợp bằng Dây chêm mạch in (Single Shunt Stub) cho dải cao tần (> 5 GHz)

#### (a) Tại sao lên 5.8 – 28 GHz (Radar/5G) phải bỏ linh kiện dán 0402?
Mọi linh kiện dán SMT (tụ, cuộn cảm 0402) ngoài đời đều mang **ký sinh**:
- Một **tụ điện thực** = tụ lý tưởng + cuộn cảm chân hàn nối tiếp ($L_{\text{ESL}}$). Khi tần số tăng đến **SRF (Self-Resonant Frequency — Tần số tự cộng hưởng)**, $\omega L_{\text{ESL}} = \frac{1}{\omega C}$ $\implies$ vượt qua SRF, **cái tụ điện "biến hình" thành CUỘN CẢM!**
- Một **cuộn cảm thực** = cuộn cảm lý tưởng + điện dung giữa các vòng dây ($C_{\text{par}}$) + điện trở dây ($R_s$). Ở $10\text{ GHz}$, **hệ số phẩm chất $Q$ tụt thảm hại**, tín hiệu RF bị biến thành nhiệt nóng trên bo mạch!

**Giải pháp siêu rẻ & siêu chuẩn của kỹ sư Radar/5G Viettel:** Bỏ hẳn $L, C$ dán, **vẽ luôn 1 nhánh đường đồng chữ T (Shunt Stub)** ngay trên mạch in PCB (xem nửa phải hình `fix04`)!

#### (b) Nguyên lý 2 bước trên Smith Chart & công thức
Mục tiêu vẫn là kéo $y \to 1 + j0$ (tâm $50\ \Omega$):
1. **Bước 1 (Đi đoạn truyền dẫn chính dài $d$ về phía nguồn):** Xoay **thuận KĐH** theo vòng tròn đồng tâm $|\Gamma| = |\Gamma_L|$ cho tới khi **chạm đúng vòng dẫn nạp $g = 1$** tại $y_1 = 1 + jb_1$.
2. **Bước 2 (Nối song song dây chêm có dẫn nạp $y_{\text{stub}} = -jb_1$):** Nhánh dây chêm sẽ triệt tiêu đúng $+jb_1$ để kéo thẳng dọc vòng $g = 1$ vào tâm $y = 1 + j0$!

**Công thức dẫn nạp chuẩn hóa của dây chêm không tổn hao trở kháng $Z_0$ ($\beta = 2\pi / \lambda_g$):**
- **Dây chêm hở mạch (Open Stub — dễ chế tạo nhất trên microstrip vì KHÔNG cần khoan lỗ via!):**
  $$y_{\text{open}} = +j\tan(\beta l_s)$$
- **Dây chêm ngắn mạch (Short Stub — cần via xuống GND, ít bức xạ ký sinh hơn ở cực cao tần):**
  $$y_{\text{short}} = -j\cot(\beta l_s)$$

> **Mẹo chống sai dấu góc âm khi bấm máy tính:** Chiều dài vật lý $l_s$ **luôn phải dương ($l_s > 0$)**! Nếu $\arctan(b_{\text{stub}})$ cho góc âm (nằm trong khoảng $(-\pi/2, 0)$), hãy **cộng thêm $\pi$ rad ($180^\circ$)** vì hàm $\tan(\theta)$ lặp lại theo chu kỳ $\pi$ (tức $0.5\lambda_g$)!

#### Ví dụ mẫu 8.2 — Kiểm chứng 100% bằng Python (`Z_L = 60 - j80 Ω @ 5.8 GHz`)
Một tải anten $Z_L = 60 - j80\ \Omega$ ở $f = 5.8\text{ GHz}$ đặt trên đế có $\varepsilon_{reff} = 3.0$ ($Z_0 = 50\ \Omega$). Thiết kế **Single Shunt Open-Stub** ngắn nhất!

- **Bước 0 — Tính bước sóng dẫn sóng:**
  $$\lambda_0 = \frac{3 \times 10^8}{5.8 \times 10^9} = 51.72\text{ mm}, \qquad \lambda_g = \frac{51.72}{\sqrt{3.0}} = \mathbf{29.86\text{ mm}}$$
- **Bước 1 — Tìm điểm chạm vòng $g = 1$:**
  - $z_L = \frac{60 - j80}{50} = 1.2 - j1.6 \implies |\Gamma_L| = \mathbf{0.5927}$ ($S_{11} = -4.54\text{ dB}$).
  - Trên vòng $g = 1$ ($y_1 = 1 + jb_1$), ta có $|\Gamma|^2 = \frac{b_1^2}{4 + b_1^2} \implies b_1 = \pm\sqrt{\frac{4|\Gamma_L|^2}{1 - |\Gamma_L|^2}} = \mathbf{\pm 1.4720}$.
  - Chọn giao điểm gần nhất khi xoay **thuận KĐH** từ $z_L$: $y_1 = 1 + j1.4720$ (góc quay $\Delta\theta = 79.50^\circ$):
    $$d = \frac{79.50^\circ}{360^\circ} \times 0.5\lambda_g = 0.1104\lambda_g = \mathbf{3.30\text{ mm}}$$
- **Bước 2 — Tính chiều dài dây chêm hở mạch ($y_{\text{stub}} = -j1.4720$):**
  $$\tan(\beta l_s) = -1.4720 \implies \beta l_s = \arctan(-1.4720) + \pi = -55.81^\circ + 180^\circ = 124.19^\circ$$
  $$l_s = \frac{124.19^\circ}{360^\circ}\lambda_g = 0.3450\lambda_g = \mathbf{10.30\text{ mm}}$$
- **Kiểm chứng:** $y_{\text{in}} = y_1 + y_{\text{stub}} = (1 + j1.4720) + (-j1.4720) = 1 + j0 \implies Z_{\text{in}} = \mathbf{50.00 + j0.00\ \Omega}$! *(Đúng tuyệt đối như vẽ trên nửa phải hình `fix04`!)*

---

### 8.3. Phân biệt Low-pass vs High-pass & Bẫy $Q \leftrightarrow$ Băng thông

| Tiêu chí kỹ sư thực chiến | Mạng L Thông thấp (**Low-Pass**) | Mạng L Thông cao (**High-Pass**) |
| :--- | :--- | :--- |
| **Cấu tạo** | **$L$ nối tiếp** + **$C$ song song** | **$C$ nối tiếp** + **$L$ song song** |
| **Điểm mạnh "ăn tiền" nhất** | **Chặn hài bậc 2, bậc 3** phát ra từ bộ khuếch đại công suất PA (giúp vượt bài đo EMC/FCC/QCVN dễ dàng!) | **Tụ chặn dòng DC** không cho chảy ngược vào anten/PA + **Cuộn cảm xả tĩnh điện ESD** thẳng xuống GND bảo vệ chip RF! |
| **Khi nào chọn?** | Ưu tiên số 1 cho mạch phát TX Wi-Fi/BLE/4G/5G | Khi anten nằm gần nguồn DC bias hoặc vỏ máy dễ bị giật tĩnh điện ESD khi tay người chạm vào |

**Quy luật vàng về Hệ số phẩm chất $Q$ và Băng thông phối hợp:**
$$Q = \sqrt{\frac{R_{\text{lớn}}}{R_{\text{nhỏ}}} - 1}, \qquad \mathbf{FBW \propto \frac{1}{Q}}$$
- Tỷ số chênh lệch trở kháng $R_{\text{lớn}}/R_{\text{nhỏ}}$ **càng lớn** $\implies$ hệ số **$Q$ càng cao** $\implies$ **băng thông phối hợp càng HẸP** (chỉ cần anten lệch tần số $1\text{–}2\%$ do vỏ nhựa hoặc tay cầm là $|S_{11}|$ vọt ngay khỏi $-10\text{ dB}$!) và **tổn hao đồng trong cuộn cảm SMT càng lớn**.
- **Hệ quả thiết kế:** Luôn cố gắng thiết kế bản thân anten có trở kháng càng gần $50\ \Omega$ càng tốt (như $R_A = 25\text{–}100\ \Omega \implies Q \le 1.0$) trước khi nghĩ tới dùng mạng phối hợp trở kháng!

---
*Chúc bạn làm chủ trọn vẹn cả 3 vũ khí nâng cao: Absorption, Single-Stub & lựa chọn Low-pass/High-pass! Hãy mở ngay `Bai_04_DeKiemTra_Vong2.md` để chinh phục điểm **10/10** chuẩn Kỹ sư RF Viettel.*
