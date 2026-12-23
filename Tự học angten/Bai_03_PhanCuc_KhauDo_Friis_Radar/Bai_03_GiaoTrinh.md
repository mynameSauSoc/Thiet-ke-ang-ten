# BÀI 03: PHÂN CỰC (LP/CP/AR/PLF), BĂNG THÔNG, CHIỀU DÀI & KHẨU ĐỘ HIỆU DỤNG, PHƯƠNG TRÌNH FRIIS & RADAR

> **Mục tiêu bài học (Chuẩn kỹ sư RF/Anten Viettel):**
> - Hiểu trực quan bằng hình ảnh 3 kiểu phân cực sóng điện từ (Thẳng – Tròn – Elip), quy tắc bàn tay phải IEEE và tỷ số trục **Axial Ratio (AR)**.
> - Tính chính xác **Hệ số tổn hao phân cực (PLF)** bằng cả góc lệch lẫn vectơ đơn vị phức, tránh tuyệt đối bẫy đổi chiều truyền sóng của anten thu.
> - Đọc thành thạo đồ thị và tính **Băng thông hiệu dụng tổng hợp (Overlapped / Usable BW)** như trong các bài báo thiết kế anten hiện đại (Liang 2015, Ka-band).
> - Hiểu sâu **chiều dài hiệu dụng $l_e$** và **khẩu độ hiệu dụng $A_e$** (ẩn dụ *"cái lưới bắt sóng"*) — giải thích được tận gốc vì sao trong chân không tuyệt đối sóng tần số cao vẫn bị suy hao mạnh hơn!
> - Thành thạo **Phương trình Friis** (1 chiều, $1/R^2$) và **Phương trình Radar** (2 chiều, $1/R^4$) ở cả dạng tuyến tính lẫn dạng dB thực chiến.
>
> **Nguồn bám sát:** Slide ET3280 (ĐHBKHN) — Chương 2 (tr. 39–59) & Chương 7 (tr. 34, 38–39); C. A. Balanis, *Antenna Theory*.

---

## MỤC LỤC NHANH
1. [Phân cực sóng điện từ (LP, CP, EP), quy tắc IEEE & Axial Ratio](#1-phân-cực-sóng-điện-từ-lp-cp-ep-quy-tắc-ieee--axial-ratio)
2. [Hệ số tổn hao phân cực (PLF) & Bẫy chết người khi ghép Tx–Rx](#2-hệ-số-tổn-hao-phân-cực-plf--bẫy-chết-người-khi-ghép-txrx)
3. [Băng thông (Bandwidth) & Băng thông hiệu dụng tổng hợp (Overlapped BW)](#3-băng-thông-bandwidth--băng-thông-hiệu-dụng-tổng-hợp-overlapped-bw)
4. [Chiều dài hiệu dụng ($l_e$) & Khẩu độ hiệu dụng ($A_e$) — "Cái lưới bắt sóng"](#4-chiều-dài-hiệu-dụng-l_e--khẩu-độ-hiệu-dụng-a_e--cái-lưới-bắt-sóng)
5. [Phương trình truyền sóng Friis (1 chiều: $1/R^2$)](#5-phương-trình-truyền-sóng-friis-1-chiều-1r2)
6. [Phương trình Radar (2 chiều: $1/R^4$) — Monostatic & Bistatic](#6-phương-trình-radar-2-chiều-1r4--monostatic--bistatic)
7. [Ba ví dụ mẫu từng bước (đã kiểm chứng bằng Python)](#7-ba-ví-dụ-mẫu-từng-bước-đã-kiểm-chứng-bằng-python)
8. [Bảng tóm tắt công thức bỏ túi](#8-bảng-tóm-tắt-công-thức-bỏ-túi)

---

## 1. Phân cực sóng điện từ (LP, CP, EP), quy tắc IEEE & Axial Ratio

![Phân cực LP CP EP và thang đo Axial Ratio](images/fig01_phan_cuc_LP_CP_EP_va_AR.png)

### 1.1. Hình dung đời thường (như chưa biết gì về điện)
Hãy tưởng tượng bạn cầm một đầu sợi dây thừng dài nối đến tường, rồi lắc tay để tạo sóng chạy đi:
- **Lắc thẳng đứng lên – xuống (hoặc ngang trái – phải):** Mỗi điểm trên dây chỉ dao động trên **1 đường thẳng** → đó là **phân cực thẳng (Linear Polarization – LP)**.
- **Quay tay đều thành hình tròn hoàn hảo:** Đầu mút sợi dây vạch nên **vòng tròn đều** (nhìn dọc theo dây thì thấy lò xo xoắn đều) → đó là **phân cực tròn (Circular Polarization – CP)**.
- **Quay tay hơi méo thành hình bầu dục:** Một chiều lắc rộng, một chiều lắc hẹp → đó là **phân cực elip (Elliptical Polarization – EP)**.

> **💡 Mẹo nhớ:** Thực ra **LP** và **CP** chỉ là 2 trường hợp đặc biệt cực đẹp của **EP**! (Elip tròn xoe = CP; Elip dẹt lép thành que = LP).

### 1.2. Bản chất vật lý & Công thức chuẩn (ET3280 Ch.2 tr.39–44)
Trong không gian tự do (vùng trường xa), sóng phẳng điện từ truyền theo trục $+z$ có vec-tơ điện trường tức thời $\vec{E}(z,t)$ nằm hoàn toàn trong mặt phẳng vuông góc $xy$:
$$\vec{E}(z,t) = \hat{x}\,E_{x0}\cos(\omega t - kz) + \hat{y}\,E_{y0}\cos(\omega t - kz + \Delta\Phi)$$

Trong đó:
- $E_{x0}, E_{y0}$ **[V/m]**: Biên độ cực đại của thành phần điện trường theo trục $x$ và $y$ ($\ge 0$).
- $\omega = 2\pi f$ **[rad/s]**: Tần số góc; $k = 2\pi/\lambda$ **[rad/m]**: Số sóng.
- $\Delta\Phi = \Phi_y - \Phi_x$ **[rad hoặc độ]**: Độ lệch pha giữa thành phần $y$ và thành phần $x$.

**Định nghĩa chuẩn:** **Phân cực của sóng** là **hình dạng quỹ đạo** (và chiều quay) do **đầu mút vec-tơ $\vec{E}(z,t)$** vạch ra theo thời gian tại một điểm cố định trong không gian. Phân cực của **anten** được xác định theo phân cực của sóng mà anten đó **bức xạ ra** (ở chế độ phát) trên hướng chính (hoặc hướng đang xét).

| Loại phân cực | Điều kiện biên độ & pha | Hình dạng quỹ đạo | Ví dụ thực tế |
|---|---|---|---|
| **Thẳng (LP)** | Một thành phần $=0$, **hoặc** $\Delta\Phi = 0^\circ, \pm 180^\circ$ | Đoạn thẳng | Dipole $\lambda/2$, Wi-Fi router, ăng-ten râu ô tô |
| **Tròn (CP)** | **$E_{x0} = E_{y0}$** **VÀ** **$\Delta\Phi = \pm 90^\circ$** | Đường tròn | GPS/GNSS, vệ tinh, RFID, radar thời tiết |
| **Elip (EP)** | Các trường hợp còn lại | Hình elip | Anten CP bị méo ngoài thực tế, sóng phản xạ |

#### Quy tắc bàn tay chuẩn IEEE (Đừng bao giờ nhầm với Quang học!)
Để xác định chiều quay **RHCP** (Right-Hand CP – phân cực tròn phải) hay **LHCP** (Left-Hand CP – phân cực tròn trái) theo **chuẩn IEEE (dùng trong toàn bộ ngành Anten/RF/Viettel)**:
1. Đặt anten ở **chế độ PHÁT**.
2. Đưa **ngón cái** chỉ theo **chiều sóng truyền đi XA ra khỏi mắt mình** (vào trong trang giấy $\otimes$).
3. Khum các ngón tay còn lại lại — chiều khum chính là chiều quay của đầu mút vec-tơ $\vec{E}(t)$:
   - **Bàn tay phải** khớp (quay **thuận chiều kim đồng hồ** khi nhìn theo chiều sóng đi xa) → **RHCP**. (Ứng với $\Delta\Phi = \Phi_y - \Phi_x = -90^\circ$ trong hệ trục thuận $xyz$).
   - **Bàn tay trái** khớp (quay **ngược chiều kim đồng hồ** khi nhìn theo chiều sóng đi xa) → **LHCP**. (Ứng với $\Delta\Phi = +90^\circ$).

> **⚠️ Cảnh báo bẫy học thuật:** Sách **Quang học (Vật lý đại cương)** lại nhìn **ngược chiều sóng** (nhìn sóng bay thẳng vào mặt mình), nên gọi tên **ngược lại hoàn toàn** với chuẩn IEEE! Kỹ sư Anten/Viettel **LUÔN** dùng chuẩn IEEE.

### 1.3. Tỷ số trục Axial Ratio ($AR$) — Thước đo "độ tròn" của sóng
Vì ngoài đời thực không thể chế tạo anten tròn tuyệt đối 100%, kỹ sư đo mức độ "méo" của elip bằng **tỷ số trục (Axial Ratio – AR)**:
$$AR = \frac{\text{Bán trục lớn } OA}{\text{Bán trục nhỏ } OB} \ge 1 \qquad (\text{không thứ nguyên})$$
Đổi sang thang dB (nhớ hệ số **20** vì $OA, OB$ là biên độ điện trường $\vec{E}$, KHÔNG phải công suất!):
$$AR_{\text{dB}} = 20\log_{10}\!\left(\frac{OA}{OB}\right) \ge 0\text{ dB}$$

- $AR = 1 \Leftrightarrow AR_{\text{dB}} = 0\text{ dB}$: **Tròn hoàn hảo** ($OA = OB$).
- **$AR_{\text{dB}} \le 3\text{ dB}$** ($OA/OB \le 10^{3/20} \approx \mathbf{1.413}$): **Mốc chuẩn thực tế của ngành Anten** — sóng vẫn được công nhận là **phân cực tròn (CP) đạt chuẩn!** (Tại $AR = 3\text{ dB}$, trục dài chỉ gấp khoảng $\sqrt{2}$ lần trục ngắn).
- $AR \to \infty \Leftrightarrow AR_{\text{dB}} \to \infty$: **Phân cực thẳng (LP)** ($OB = 0$).
- Góc nghiêng **$\tau$** (tilt angle): Góc giữa trục lớn $OA$ và trục chuẩn (thường là trục $x$).

> **Giới hạn áp dụng:** Phân cực được định nghĩa chuẩn cho **sóng phẳng ở vùng trường xa ($R > 2D^2/\lambda$)**. Ở vùng trường gần, $\vec{E}$ có cả thành phần dọc trục truyền nên không thể mô tả bằng elip phẳng đơn giản.

---

## 2. Hệ số tổn hao phân cực (PLF) & Bẫy chết người khi ghép Tx–Rx

![Bảng trực quan PLF và đồ thị Giao băng thông](images/fig02_PLF_va_giao_bang_thong.png)

### 2.1. Hình dung đời thường
Hãy tưởng tượng sóng là chiếc **gậy** bay tới, còn anten thu là **khe cửa**:
- Gậy **dọc**, khe cửa **dọc** ($\psi_p = 0^\circ$): lọt qua **100%**!
- Gậy **dọc**, khe cửa **ngang** ($\psi_p = 90^\circ$): bị chắn đứng, lọt qua **0%** (điếc hoàn toàn)!
- Gậy **dọc**, khe cửa nghiêng **$45^\circ$**: chỉ còn một nửa năng lượng lọt qua (**50% = −3.01 dB**).
- Còn nếu **sóng quay vòng tròn (CP)** đập vào **khe cửa thẳng (LP)** thì sao? Vì sóng tròn lúc nào cũng chia đều năng lượng thành 50% dọc + 50% ngang, nên dù bạn có xoay khe cửa thẳng kiểu gì đi nữa, nó **LUÔN CHỈ BẮT ĐƯỢC ĐÚNG 50% (−3.01 dB)**!

### 2.2. Bản chất vật lý & Công thức chuẩn (ET3280 Ch.2 tr.45–46)
**Hệ số tổn hao phân cực (Polarization Loss Factor – PLF)** hay **hiệu suất phân cực $e_p$** là tỷ lệ công suất sóng tới mà anten thu **thực sự bắt được** do sự khớp/lệch phân cực giữa sóng tới ($\hat{\rho}_w$) và anten thu ($\hat{\rho}_a$):
$$PLF = e_p = \left|\hat{\rho}_w \cdot \hat{\rho}_a\right|^2 \qquad (0 \le PLF \le 1)$$
Dạng dB (luôn $\le 0\text{ dB}$):
$$PLF_{\text{dB}} = 10\log_{10}(PLF) = 20\log_{10}\left|\hat{\rho}_w \cdot \hat{\rho}_a\right|$$

Trong đó $\hat{\rho}_w, \hat{\rho}_a$ là **vec-tơ đơn vị phân cực** (đã chuẩn hóa $|\hat{\rho}_w| = |\hat{\rho}_a| = 1$) của sóng tới và của anten thu, **cùng được biểu diễn trong một hệ tọa độ chung**.

- **Trường hợp 2 anten phân cực thẳng (LP–LP) lệch nhau góc $\psi_p$:**
  $$PLF = \cos^2\psi_p$$
  - $\psi_p = 0^\circ \Rightarrow PLF = 1$ (**0 dB** — khớp hoàn hảo).
  - $\psi_p = 45^\circ \Rightarrow PLF = 0.5$ (**−3.01 dB** — mất một nửa công suất).
  - $\psi_p = 90^\circ \Rightarrow PLF = 0$ (**−∞ dB** — mất sạch tín hiệu).

### 2.3. ⚠️ Bẫy chết người: Ghép 2 anten phân cực tròn (Slide ET3280 Ch.2 tr.46)
Rất nhiều sinh viên mới học mắc bẫy này và bị trượt phỏng vấn!

Giả sử **anten phát (Tx)** đặt ở gốc tọa độ, phát sóng **RHCP** bay theo chiều **$+z$**. Trong hệ trục chuẩn $(x, y, z)$, vec-tơ đơn vị của sóng tới là:
$$\hat{\rho}_w = \hat{\rho}_t = \frac{\hat{x} - j\hat{y}}{\sqrt{2}}$$
Bây giờ ta đặt **anten thu (Rx)** đối diện, **quay mặt về $-z$** để đón sóng. Vì quy tắc chuẩn IEEE luôn nhìn anten ở **chế độ phát của chính nó** (tức Rx phát theo chiều **$-z$**):
- **Nếu Rx cũng là RHCP** (giống hệt Tx): Khi Rx tự phát theo $-z$, trong hệ trục $(x, y, z)$ của sóng tới, trục $y$ của Rx đảo dấu ($x'=x, y'=-y, z'=-z$), nên vec-tơ của Rx viết theo hệ gốc là:
  $$\hat{\rho}_r = \frac{\hat{x} + j\hat{y}}{\sqrt{2}}$$
  Lấy tích vô hướng **không liên hợp** (theo Balanis):
  $$PLF = \left|\hat{\rho}_w \cdot \hat{\rho}_r\right|^2 = \left|\frac{(\hat{x}-j\hat{y})\cdot(\hat{x}+j\hat{y})}{2}\right|^2 = \left|\frac{1 - j^2}{2}\right|^2 = \left|\frac{2}{2}\right|^2 = \mathbf{1}\;(\mathbf{0\text{ dB}})$$
  **→ RHCP ↔ RHCP khớp 100%!** *(Hãy nghĩ thực tế: một ốc vít ren phải vặn vào đai ốc ren phải thì vừa khít; nhìn từ 2 đầu ngược nhau thì chiều xoắn khớp nhau!)*
- **Nếu Rx là LHCP** (ngược tay với Tx): $\hat{\rho}_r = \frac{\hat{x} - j\hat{y}}{\sqrt{2}}$ trong hệ gốc:
  $$PLF = \left|\frac{(\hat{x}-j\hat{y})\cdot(\hat{x}-j\hat{y})}{2}\right|^2 = \left|\frac{1 + j^2}{2}\right|^2 = \left|\frac{0}{2}\right|^2 = \mathbf{0}\;(\mathbf{-\infty\text{ dB}})$$
  **→ RHCP ↔ LHCP lệch tuyệt đối, mất sạch 100%!**
- **Nếu sóng CP đập vào tường/mặt đất phản xạ thẳng góc:** Sóng tới bị **đổi chiều truyền**, nên **RHCP bị phản xạ biến thành LHCP**! Nhờ vậy anten thu RHCP tự nhiên **loại bỏ sóng phản xạ bậc 1 (chống multipath)** rất tốt!
- **Nếu 1 đầu LP (thẳng góc $\psi$ bất kỳ) và 1 đầu CP (RHCP hoặc LHCP):**
  $$\hat{\rho}_{LP} = \hat{x}\cos\psi + \hat{y}\sin\psi \implies \hat{\rho}_w \cdot \hat{\rho}_{LP} = \frac{\cos\psi - j\sin\psi}{\sqrt{2}} = \frac{e^{-j\psi}}{\sqrt{2}}$$
  $$PLF = \left|\frac{e^{-j\psi}}{\sqrt{2}}\right|^2 = \frac{1}{2} = \mathbf{0.5}\;(\mathbf{-3.01\text{ dB}}) \quad \textbf{VỚI MỌI GÓC }\psi!$$

> **✅ Tại sao vệ tinh và RFID thích dùng CP?** Vì vệ tinh/thẻ RFID quay lung tung trong không gian, không thể canh góc thẳng. Dùng CP↔CP thì xoay kiểu gì cũng khớp 0 dB; còn nếu đầu kia chỉ có anten LP giá rẻ thì mất cố định 3 dB chứ **không bao giờ bị mất sạch −∞ dB** như cặp LP↔LP lệch $90^\circ$!

---

## 3. Băng thông (Bandwidth) & Băng thông hiệu dụng tổng hợp (Overlapped BW)

### 3.1. Hình dung đời thường
Hãy coi anten như một **ca sĩ**:
- **Băng thông (BW)** là dải nốt nhạc từ nốt thấp nhất $f_L$ đến nốt cao nhất $f_H$ mà ca sĩ hát **đạt chuẩn** (không bị khàn giọng, không bị lệch tông).
- **Băng thông hiệu dụng tổng hợp (Overlapped / Usable BW)** giống như tuyển chọn vừa phải **hát hay** (Gain cao) **VỪA phải nhảy đẹp** (AR thấp) **VỪA đúng nhịp** ($S_{11} \le -10\text{ dB}$). Dải nào ca sĩ đáp ứng **đồng thời tất cả yêu cầu** mới được tính! Chỉ cần trượt 1 tiêu chí là loại đoạn đó ngay!

### 3.2. Công thức chuẩn (ET3280 Ch.2 tr.47–48)
Gọi $f_L$ là tần số biên dưới, $f_H$ là tần số biên trên, và **tần số trung tâm** $f_0$:
$$f_0 = \frac{f_H + f_L}{2}$$
- **Băng thông tuyệt đối:** $BW = f_H - f_L$ **[Hz, MHz, hoặc GHz]**.
- **Anten băng hẹp (Narrowband)** — thường dùng **băng thông tương đối (Fractional Bandwidth – FBW %)**:
  $$FBW(\%) = \frac{f_H - f_L}{f_0} \times 100\%$$
  *(Ví dụ: `5%`, `16.07%`).*
- **Anten băng rộng / siêu rộng (Broadband / UWB)** — thường biểu diễn theo **tỷ số tần số**:
  $$BW = f_H : f_L \qquad \text{(ví dụ: } 2:1,\; 10:1\text{)}$$
  *(Lưu ý theo chuẩn thực hành: khi $FBW \ge 20\%$ hoặc $f_H/f_L \ge 2$, anten thường được xem là băng rộng; UWB chuẩn FCC là $3.1\text{–}10.6\text{ GHz}$ với $FBW \approx 109.5\%$).*

### 3.3. Cách lấy Giao băng thông (Overlapped / Usable BW)
Trong các bài báo IEEE (như bài **Liang 2015**: lấy giao `IMBW ∩ 3-dB ARBW`, hay ví dụ Ka-band trong Slide ET3280 Ch.2 tr.48):
- Giả sử chỉ tiêu 1 (vd: $S_{11} \le -10\text{ dB}$ hoặc $AR \le 3\text{ dB}$) đạt trên đoạn $[f_{1L},\; f_{1H}]$.
- Chỉ tiêu 2 (vd: $G_{\text{realized}} \ge G_{\min}$) đạt trên đoạn $[f_{2L},\; f_{2H}]$.
- **Băng thông hiệu dụng chung** là **phép GIAO ($\cap$)** của tất cả các đoạn:
  $$f_{L,\text{ov}} = \max(f_{1L}, f_{2L}, \dots), \qquad f_{H,\text{ov}} = \min(f_{1H}, f_{2H}, \dots)$$
  *(Nếu $f_{L,\text{ov}} \ge f_{H,\text{ov}}$ → không có giao, anten không dùng được!)*

Hãy xem nửa phải của **Hình 2** (`fig02_PLF_va_giao_bang_thong.png`):
- Tiêu chí 1 ($AR \le 3\text{ dB}$): đoạn **$[4.95,\; 6.05]\text{ GHz}$** (ARBW = 1.10 GHz).
- Tiêu chí 2 ($G_{\text{real}} \ge 12\text{ dBic}$): đoạn **$[5.15,\; 6.20]\text{ GHz}$** (Gain BW = 1.05 GHz).
- Lấy **phần giao xanh lá**: $f_{L,\text{ov}} = \max(4.95, 5.15) = 5.15\text{ GHz}$, $f_{H,\text{ov}} = \min(6.05, 6.20) = 6.05\text{ GHz}$.
- Vậy $BW_{\text{ov}} = 0.90\text{ GHz}$, $f_0 = 5.60\text{ GHz}$, $FBW = \frac{0.90}{5.60}\times 100\% = \mathbf{16.07\%}$.

> **Giới hạn áp dụng:** Khi báo cáo với sếp hoặc reviewer IEEE, nếu 1 dải có 2 đoạn rời nhau thì phải tách riêng từng đoạn; và **tuyệt đối không** dùng $f_0$ của riêng dải AR đi chia cho $BW$ giao chung!

---

## 4. Chiều dài hiệu dụng ($l_e$) & Khẩu độ hiệu dụng ($A_e$) — "Cái lưới bắt sóng"

![Khẩu độ hiệu dụng Ae và Sơ đồ Friis](images/fig03_khau_do_hieu_dung_Ae_va_Friis.png)

### 4.1. Hình dung đời thường
Hãy tưởng tượng trời đang **mưa sóng điện từ** với mật độ công suất $W_i$ **[W/m²]** (như lượng nước mưa rơi xuống 1 mét vuông mỗi giây).
- Anten thu giống như **cái lưới / cái chảo hứng mưa**. Dù cái chảo sắt to đùng diện tích thật là $A_p$ (diện tích vật lý), nhưng không phải giọt mưa nào rơi vào chảo cũng chảy về bình thu — có giọt bị bắn văng ra ngoài (tán xạ), có giọt thấm mất do gỉ sét (tổn hao).
- Diện tích **"hứng sạch sẽ đổ đúng vào máy thu"** gọi là **Khẩu độ hiệu dụng $A_e$ [m²]**.

### 4.2. Chiều dài hiệu dụng $l_e$ (ET3280 Ch.2 tr.49–50)
Dùng cho **anten dây** (như dipole, monopole) để quy đổi điện trường sóng tới $\vec{E}_i$ **[V/m]** thành điện áp hở mạch $V_{oc}$ **[V]** trên hai cực anten thu:
$$V_{oc} = \vec{E}_i \cdot \vec{l}_e \qquad \text{(khi khớp phân cực: } |V_{oc}| = E_i \, l_e\text{)}$$
Trong đó $\vec{l}_e$ **[m]** là **chiều dài hiệu dụng vectơ** (với dipole mảnh ngắn $\ll \lambda$: $l_e = l/2$; với dipole nửa sóng $\lambda/2$: $l_e = \frac{\lambda}{\pi} \approx 0.637\,(\lambda/2)$ — vì dòng điện không đều mà hình sin ở hai đầu về 0!).

### 4.3. Khẩu độ hiệu dụng $A_e$, Hiệu suất khẩu độ $e_{ap}$ & Phân biệt $A_c$ (ET3280 Ch.2 tr.51–55)
Với mọi anten thu đặt trong trường phẳng có mật độ công suất sóng tới $W_i$ **[W/m²]**, công suất giao tới tải phối hợp $P_R$ **[W]** định nghĩa **diện tích/khẩu độ hiệu dụng $A_e$ [m²]**:
$$A_e = \frac{P_R}{W_i} \quad \Longleftrightarrow \quad P_R = W_i \cdot A_e$$

**Mối liên hệ vàng giữa khẩu độ hiệu dụng cực đại $A_{em}$ và độ định hướng $D_0$:**
- **Trường hợp lý tưởng** (không tổn hao, phối hợp trở kháng hoàn hảo, khớp phân cực 100%):
  $$A_{em} = \frac{\lambda^2}{4\pi}\,D_0 \qquad [\text{m}^2]$$
- **Trường hợp tổng quát thực tế** (có hiệu suất dẫn–điện môi $e_{cd}$, phản xạ $|\Gamma|$, và phân cực $PLF$):
  $$A_{em} = e_{cd}\left(1 - |\Gamma|^2\right)\frac{\lambda^2}{4\pi}\,D_0 \cdot |\hat{\rho}_w \cdot \hat{\rho}_a|^2 = e_0\,\frac{\lambda^2}{4\pi}\,D_0 \cdot PLF$$
  *(Nhớ rằng $e_0 = e_{cd}(1 - |\Gamma|^2)$ và $G_{\text{real}} = e_0 D_0$, nên cũng viết gọn được: $A_{em} = \frac{\lambda^2}{4\pi}\,G_{\text{real}}\cdot PLF$).*

**Hiệu suất khẩu độ (Aperture Efficiency – $e_{ap}$):**
$$e_{ap} = \frac{A_{em}}{A_p} \le 1$$
Trong đó $A_p$ **[m²]** là diện tích mặt mở vật lý của anten (vd: mặt tròn đĩa parabol $A_p = \pi d^2/4$).
- Anten **khẩu độ lý tưởng** (phân bố trường đều): $e_{ap} = 100\%$.
- Anten **chảo parabol thực tế**: $e_{ap} \approx \mathbf{55\% \text{ – } 70\%}$ (vì phần rìa chảo chiếu yếu hơn tâm để giảm búp phụ, cộng thêm bóng che của bộ feed và thanh đỡ!).
- Anten **kèn (horn)**: $e_{ap} \approx 50\% \text{ – } 65\%$.

**Phân biệt 4 loại diện tích (Slide ET3280 Ch.2 tr.52):**
Tổng diện tích **thu nhận** (Capturing Area – $A_c$) từ sóng tới gồm 3 phần:
$$A_c = A_{em} + A_s + A_L$$
- **$A_{em}$ (Effective Area):** Phần năng lượng thực sự chui vào **tải máy thu** (phần có ích!).
- **$A_s$ (Scattering Area):** Phần năng lượng bị anten **tán xạ / bức xạ ngược lại** không gian.
- **$A_L$ (Loss Area):** Phần năng lượng biến thành **nhiệt** trong điện trở dẫn & điện môi của anten.
*(Lưu ý thú vị: với dipole $\lambda/2$ lý tưởng không tổn hao khi phối hợp trở kháng liên hợp $Z_L = Z_A^*$, công suất hấp thụ đúng bằng công suất tái bức xạ nên $A_s = A_{em}$, tức $A_c = 2A_{em}$!)*

> **💡 Điểm sáng tư duy cực lớn (xem nửa trên Hình 3):**
> Giữ nguyên **Gain/Directivity $D_0 = 10\text{ dBi}$**, nếu tăng tần số từ **$1\text{ GHz}$** ($\lambda = 30\text{ cm}$) lên **$5\text{ GHz}$** ($\lambda = 6\text{ cm}$, giảm 5 lần), thì **"cái lưới bắt sóng" $A_{em} = \frac{\lambda^2}{4\pi}D_0$** co nhỏ lại tới **$5^2 = 25$ lần** (từ $716\text{ cm}^2$ tụt xuống chỉ còn $28.6\text{ cm}^2$)! Đó chính là **bí mật vật lý** đứng sau hiện tượng suy hao FSPL tăng theo $f^2$ ngay cả trong chân không!

> **Giới hạn áp dụng:** Công thức $A_{em} = \frac{\lambda^2}{4\pi}D_0$ đúng cho **mọi anten ở trường xa** (kể cả anten dây mảnh không có "diện tích vật lý" rõ ràng như dipole — lúc này $A_{em}$ vẫn xác định bình thường!). Với anten chảo/khẩu độ lớn, $e_{ap} \le 1$ nhưng với anten siêu định hướng (superdirective) hoặc dipole điện ngắn, khái niệm $e_{ap}$ theo $A_p$ có thể không có ý nghĩa vật lý.

---

## 5. Phương trình truyền sóng Friis (1 chiều: $1/R^2$)

### 5.1. Hình dung đời thường
Hãy nghĩ tới một **bóng đèn pin/bóng đèn tròn** công suất $P_t$ phát sáng ở giữa phòng tối:
1. Công suất tỏa đều lên mặt cầu bán kính $R$ có diện tích $4\pi R^2$ → **càng đi xa $R$, ánh sáng càng loãng theo $1/R^2$**.
2. Nhờ có chao đèn (anten phát độ lợi $G_t$), ánh sáng được gom về phía người xem gấp $G_t$ lần.
3. Ở phía kia, mắt người xem / cái lưới (anten thu khẩu độ hiệu dụng $A_{em,r}$) hứng phần ánh sáng đó: $P_r = W_i \cdot A_{em,r}$.

Nhân 3 ý trên lại, **không cần học vẹt**, ta tự chứng minh ra Phương trình Friis trong 2 dòng:
$$W_i = \frac{P_t \, G_t}{4\pi R^2}, \qquad A_{em,r} = \frac{\lambda^2}{4\pi} G_r \implies \frac{P_r}{P_t} = G_t G_r \left(\frac{\lambda}{4\pi R}\right)^2$$

### 5.2. Công thức tổng quát chuẩn ET3280 (Ch.2 tr.56–57)
Kể đầy đủ mọi tổn hao dẫn–điện môi ($e_{cd}$), tổn hao phản xạ do phối hợp trở kháng ($1-|\Gamma|^2$), và tổn hao phân cực ($PLF = |\hat{\rho}_t \cdot \hat{\rho}_r|^2$):
$$\frac{P_r}{P_t} = e_{cdt}\,e_{cdr}\left(1-|\Gamma_t|^2\right)\left(1-|\Gamma_r|^2\right)\left(\frac{\lambda}{4\pi R}\right)^2 D_t D_r \left|\hat{\rho}_t \cdot \hat{\rho}_r\right|^2$$

*(Nhắc lại: $\Gamma = S_{11}$ là hệ số phản xạ điện áp; nếu đề cho $|S_{11}|_{\text{dB}} = -10\text{ dB}$ thì $|\Gamma|^2 = 10^{-10/10} = 0.1$, nên hệ số truyền qua $1 - |\Gamma|^2 = 0.9$!)*

#### Dạng dB thực chiến (kỹ sư RF dùng hàng ngày!)
$$P_r(\text{dBm}) = P_t(\text{dBm}) + G_{t,\text{real}}(\text{dBi}) + G_{r,\text{real}}(\text{dBi}) - FSPL(\text{dB}) + 10\log_{10}(PLF)$$
Trong đó:
- $G_{t,\text{real}} = 10\log_{10}\!\left[e_{cdt}(1-|\Gamma_t|^2)D_t\right]$ **[dBi]** (Realized Gain).
- **Suy hao đường truyền không gian tự do (Free-Space Path Loss – FSPL):**
  $$FSPL(\text{dB}) = 20\log_{10}\!\left(\frac{4\pi R}{\lambda}\right) = 20\log_{10}(f_{\text{GHz}}) + 20\log_{10}(R_{\text{km}}) + \mathbf{92.45}$$
  *(Mẹo kiểm chứng hằng số: với $c = 2.99792458\times 10^8\text{ m/s}$, $20\log_{10}\!\left(\frac{4\pi\cdot 10^{12}}{c}\right) = 92.448 \approx 92.45\text{ dB}$. Nếu dùng $c = 3\times 10^8\text{ m/s}$ sẽ ra $92.442\text{ dB}$ — lệch chỉ $0.006\text{ dB}$, hoàn toàn chấp nhận được!)*
- Đổi đơn vị công suất nhanh:
  $$P(\text{dBm}) = 10\log_{10}\!\left(\frac{P(\text{W})}{1\text{ mW}}\right) = 10\log_{10}\!\left(P(\text{mW})\right) = 10\log_{10}\!\left(P(\text{W})\right) + 30$$

### 5.3. Quy tắc vàng & Bẫy đổi đơn vị
- **Suy giảm theo $1/R^2$:** Tăng khoảng cách $R$ lên **2 lần** $\Rightarrow$ công suất thu giảm **4 lần** (**−6.02 dB**); tăng $R$ lên **10 lần** $\Rightarrow$ giảm **100 lần** (**−20 dB**).
- **Tăng tần số $f$ lên 2 lần** (giữ nguyên Gain $G_t, G_r$) $\Rightarrow$ giảm **4 lần** (**−6.02 dB**).
- **Điều kiện giới hạn áp dụng (CỰC KỲ QUAN TRỌNG):**
  1. Hai anten phải nằm trong **vùng trường xa** của nhau: $R > \frac{2D^2}{\lambda}$ (với $D$ là kích thước lớn nhất của anten).
  2. Môi trường **không gian tự do** (không bị che chắn, không phản xạ đất/tòa nhà, không mưa bão/hấp thụ khí quyển).
  3. **Hai anten hướng búp chính thẳng vào nhau** (nếu lệch hướng phải dùng $D_t(\theta_t,\phi_t)$ và $D_r(\theta_r,\phi_r)$ thay vì cực đại).
- **Bẫy đổi đơn vị:** Quên đổi $f$ sang **GHz** và $R$ sang **km** khi dùng hằng số `92.45`! (Nếu dùng `f_MHz` và `R_km` thì hằng số là `32.45`; nếu dùng `f_Hz` và `R_m` thì hằng số là `-147.55`).

---

## 6. Phương trình Radar (2 chiều: $1/R^4$) — Monostatic & Bistatic

![Sơ đồ phương trình Radar và so sánh suy hao 1/R^2 vs 1/R^4](images/fig04_phuong_trinh_Radar_1_R4.png)

### 6.1. Hình dung đời thường
Hãy tưởng tượng bạn đứng giữa đêm tối cầm **đèn pin** chiếu tìm một **chiếc UAV** (máy bay không người lái):
- **Liên lạc vi ba (Friis)** là bạn chiếu đèn thẳng vào mắt bạn của mình ở khoảng cách $R$: ánh sáng chỉ đi **1 chặng** → yếu đi theo **$1/R^2$**.
- **Radar** là bạn chiếu đèn vào chiếc UAV, ánh sáng đập vào UAV rồi **tán xạ ngược trở lại** mắt bạn: ánh sáng phải vượt **2 chặng đầy gian nan**!
  - Chặng đi (Tx → UAV): loãng đi **$1/R_1^2$**.
  - UAV giống như một **tấm gương giả tương đương có diện tích $\sigma$ [m²]** (gọi là **tiết diện phản xạ radar – RCS**), hứng lấy công suất $P_{\text{tán xạ}} = W_1 \cdot \sigma$ rồi phát tán xạ đẳng hướng ngược ra mọi phía.
  - Chặng về (UAV → Rx): tiếp tục loãng đi **$1/R_2^2$**.
- Nhân cả hai chặng: **$1/R_1^2 \times 1/R_2^2 = 1/(R_1 R_2)^2$**. Khi Tx và Rx ở chung một chỗ ($R_1 = R_2 = R$, **Radar Monostatic**), suy hao tỷ lệ nghịch với **LŨY THỪA BẬC 4 CỦA KHOẢNG CÁCH: $1/R^4$**!

### 6.2. Công thức chuẩn ET3280 (Ch.2 tr.58–59)
**Dạng tổng quát (Bistatic Radar — anten phát và thu tách rời, $R_1 \neq R_2$):**
$$\frac{P_r}{P_t} = e_{cdt}\,e_{cdr}\left(1-|\Gamma_t|^2\right)\left(1-|\Gamma_r|^2\right)\,\sigma\,\frac{D_t D_r}{4\pi}\left(\frac{\lambda}{4\pi R_1 R_2}\right)^2 \left|\hat{\rho}_w \cdot \hat{\rho}_r\right|^2$$

Trong đó:
- $R_1$ **[m]**: Khoảng cách từ Radar phát (Tx) → Mục tiêu.
- $R_2$ **[m]**: Khoảng cách từ Mục tiêu → Radar thu (Rx).
- **$\sigma$ [m²]**: **Tiết diện phản xạ radar (Radar Cross Section – RCS)** của mục tiêu (chú ý: $\sigma$ **không** phải diện tích hình học thật! Máy bay tàng hình rất to nhưng $\sigma \approx 0.001\text{–}0.01\text{ m}^2$; chim nhỏ $\sigma \approx 0.001\text{ m}^2$; UAV nhỏ $\sigma \approx 0.1\text{–}1\text{ m}^2$; tàu thủy/máy bay dân dụng $\sigma \approx 10\text{–}1000\text{ m}^2$).
- $\hat{\rho}_w$: Phân cực của **sóng tán xạ quay về** tới anten thu (lưu ý: mặt kim loại phản xạ có thể **đảo chiều CP**!).

**Dạng rút gọn cực hay gặp — Radar Monostatic lý tưởng** ($R_1 = R_2 = R$, dùng chung 1 anten $G_t = G_r = G$, khớp hoàn hảo):
$$P_r = \frac{P_t \, G^2 \, \lambda^2 \, \sigma}{(4\pi)^3 \, R^4} \quad \Longleftrightarrow \quad R_{\max} = \left[\frac{P_t \, G^2 \, \lambda^2 \, \sigma}{(4\pi)^3 \, P_{r,\min}}\right]^{1/4}$$

### 6.3. 🔥 Quy tắc thực chiến sống còn của kỹ sư Radar Viettel
Vì $P_r \propto 1/R^4$:
- **Tăng khoảng cách $R$ lên 2 lần** $\Rightarrow$ công suất thu giảm **$2^4 = 16$ lần ($-12.04\text{ dB}$)**!
- **Tăng khoảng cách $R$ lên 10 lần** $\Rightarrow$ công suất thu giảm **$10^4 = 10\,000$ lần ($-40\text{ dB}$)**!
- **Muốn tăng tầm phát hiện radar $R_{\max}$ lên 2 lần** (giữ nguyên anten, mục tiêu, độ nhạy máy thu $P_{r,\min}$):
  $$\text{Phải tăng công suất phát } P_t \text{ lên } 2^4 = \mathbf{16\text{ lần!}}$$
  *(Đây là lý do ngoài đời các kỹ sư radar Viettel luôn tìm cách tăng **độ lợi anten $G$**, dùng anten **mảng pha** và **xử lý tín hiệu nén xung/tích lũy**, thay vì cứ cố nhồi công suất phát khổng lồ vừa đắt vừa nóng chảy thiết bị!)*

---

## 7. Ba ví dụ mẫu từng bước (đã kiểm chứng bằng Python)

### Ví dụ 1 (Siêu dễ → Hiểu bản chất): Tính PLF bằng vectơ đơn vị phức
Một anten phát truyền sóng **RHCP** theo chiều $+z$: $\hat{\rho}_w = \frac{\hat{x} - j\hat{y}}{\sqrt{2}}$. Tính `PLF` (số thập phân và dB) khi anten thu (quay mặt về $-z$ để đón sóng) lần lượt là:
- **(a)** Anten **RHCP** (giống hệt anten phát).
- **(b)** Anten **LHCP**.
- **(c)** Anten **phân cực thẳng (LP)** nghiêng góc $37^\circ$ so với trục $x$.

**Lời giải từng bước:**
1. **(a) Thu RHCP (phát theo $-z$):** Trong hệ trục chuẩn hóa của sóng tới, $\hat{\rho}_a = \frac{\hat{x} + j\hat{y}}{\sqrt{2}}$.
   $$PLF = \left|\frac{(\hat{x}-j\hat{y})\cdot(\hat{x}+j\hat{y})}{2}\right|^2 = \left|\frac{1 - j^2}{2}\right|^2 = \left|\frac{2}{2}\right|^2 = \mathbf{1.0000} = \mathbf{0.00\text{ dB}}$$
   *(Khớp hoàn hảo 100%!)*
2. **(b) Thu LHCP (phát theo $-z$):** Trong hệ trục gốc, $\hat{\rho}_a = \frac{\hat{x} - j\hat{y}}{\sqrt{2}}$.
   $$PLF = \left|\frac{(\hat{x}-j\hat{y})\cdot(\hat{x}-j\hat{y})}{2}\right|^2 = \left|\frac{1 + j^2}{2}\right|^2 = 0 = \mathbf{0.0000} = \mathbf{-\infty\text{ dB}}$$
   *(Mất sạch 100%!)*
3. **(c) Thu LP góc $37^\circ$:** $\hat{\rho}_a = \cos 37^\circ\,\hat{x} + \sin 37^\circ\,\hat{y}$.
   $$\hat{\rho}_w \cdot \hat{\rho}_a = \frac{\cos 37^\circ - j\sin 37^\circ}{\sqrt{2}} = \frac{e^{-j37^\circ}}{\sqrt{2}}$$
   $$PLF = \left|\frac{e^{-j37^\circ}}{\sqrt{2}}\right|^2 = \frac{1}{2} = \mathbf{0.5000} = \mathbf{-3.01\text{ dB}}$$
   *(Góc $37^\circ$ hoàn toàn biến mất khi lấy mô-đun! LP ↔ CP luôn mất đúng 3.01 dB.)*

---

### Ví dụ 2 (Trung bình → Thực chiến): Tuyến Wi-Fi 2.4 GHz (Friis đầy đủ + kiểm chéo dB)
Một bộ phát Wi-Fi ở **$f = 2.4\text{ GHz}$** phát công suất $P_t = 100\text{ mW}$ ($20\text{ dBm}$) qua anten dipole nửa sóng có $D_t = 2.15\text{ dBi}$, $e_{cdt} = 90\%$, $|S_{11t}| = -15\text{ dB}$. Thiết bị thu cách **$R = 100\text{ m}$** dùng anten thẳng cùng phương ($PLF = 1$) có $D_r = 5.0\text{ dBi}$, $e_{cdr} = 95\%$, $|S_{11r}| = -12\text{ dB}$. Tính $A_{em}$, $FSPL$ và công suất thu $P_r$ (W, µW, dBm).

**Lời giải từng bước:**
- **Bước 1 — Bước sóng & Khẩu độ hiệu dụng (SI: m, Hz):**
  $$\lambda = \frac{c}{f} = \frac{3\times 10^8}{2.4\times 10^9} = 0.125\text{ m} = 12.5\text{ cm}$$
  $$D_t = 10^{2.15/10} = 1.6406, \qquad D_r = 10^{5.0/10} = 3.1623$$
  $$A_{em,t} = \frac{0.125^2}{4\pi}\times 1.6406 = 2.040\times 10^{-3}\text{ m}^2 = \mathbf{20.40\text{ cm}^2}$$
  $$A_{em,r} = \frac{0.125^2}{4\pi}\times 3.1623 = 3.932\times 10^{-3}\text{ m}^2 = \mathbf{39.32\text{ cm}^2}$$
- **Bước 2 — Hệ số truyền qua do phối hợp trở kháng (nhắc bẫy $|S_{11}|$!):**
  $$1 - |\Gamma_t|^2 = 1 - 10^{-15/10} = 1 - 0.03162 = \mathbf{0.9684}\;(-0.140\text{ dB})$$
  $$1 - |\Gamma_r|^2 = 1 - 10^{-12/10} = 1 - 0.06310 = \mathbf{0.9369}\;(-0.283\text{ dB})$$
- **Bước 3 — Tính $FSPL$ (chú ý đơn vị: $R = 0.1\text{ km}$, $f = 2.4\text{ GHz}$):**
  - Cách 1 (chính xác): $FSPL = 20\log_{10}\!\left(\frac{4\pi\times 100}{0.125}\right) = \mathbf{80.046\text{ dB}}$.
  - Cách 2 (nhẩm nhanh): $20\log_{10}(2.4) + 20\log_{10}(0.1) + 92.45 = 7.604 - 20 + 92.45 = \mathbf{80.054\text{ dB}}$ (khớp!).
- **Bước 4 — Tính $P_r$ theo 2 cách để kiểm chéo:**
  - *Cách tuyến tính (SI):*
    $$P_r = 0.1 \times (0.90\times 0.95) \times (0.9684\times 0.9369) \times (1.6406\times 3.1623) \times \left(\frac{0.125}{4\pi\times 100}\right)^2 \times 1$$
    $$P_r = \mathbf{3.982\times 10^{-9}\text{ W}} = \mathbf{0.0040\;\mu\text{W}}$$
    $$P_r(\text{dBm}) = 10\log_{10}(3.982\times 10^{-9}\times 10^3) = \mathbf{-54.00\text{ dBm}}$$
  - *Cách cộng trừ dB (thực chiến):*
    - $G_{t,\text{real}} = 2.15 + 10\log_{10}(0.90) + 10\log_{10}(0.9684) = 2.15 - 0.458 - 0.140 = \mathbf{1.553\text{ dBi}}$.
    - $G_{r,\text{real}} = 5.00 + 10\log_{10}(0.95) + 10\log_{10}(0.9369) = 5.00 - 0.223 - 0.283 = \mathbf{4.494\text{ dBi}}$.
    - $P_r(\text{dBm}) = 20 + 1.553 + 4.494 - 80.046 + 0 = \mathbf{-54.00\text{ dBm}}$ ✅ *(Khớp tuyệt đối!)*
- **Câu hỏi mở rộng để hiểu sâu:**
  - Nếu đổi anten thu sang **phân cực tròn (CP)** → $PLF = 0.5\ (-3.01\text{ dB})$ → $P_r = \mathbf{-57.01\text{ dBm}}$.
  - Nếu dời thiết bị thu ra **$R = 200\text{ m}$ (gấp 2)** → $FSPL$ tăng thêm $+6.02\text{ dB}$ thành **$86.07\text{ dB}$**.

---

### Ví dụ 3 (Thực chiến Radar): Hệ thống Radar S-band Monostatic
Một trạm Radar Monostatic băng S (**$f = 3\text{ GHz}$**) phát **$P_t = 50\text{ kW}$**, dùng chung 1 anten độ lợi **$G = 25\text{ dBi}$** (lý tưởng: $e = 1, \Gamma = 0, PLF = 1$). Mục tiêu có RCS **$\sigma = 1.0\text{ m}^2$** ở khoảng cách **$R = 10\text{ km}$**.
- **(a)** Tính công suất thu được $P_r$ (W và dBm) bằng cả chuỗi vật lý từng chặng lẫn công thức gọn.
- **(b)** Nếu mục tiêu bay xa gấp đôi (**$20\text{ km}$**), $P_r$ còn lại bao nhiêu? Muốn giữ nguyên $P_r$ ở $20\text{ km}$ thì cần tăng $P_t$ lên bao nhiêu kW?

**Lời giải từng bước:**
- **Bước 1 — Đổi đơn vị SI chuẩn:**
  $$\lambda = \frac{3\times 10^8}{3\times 10^9} = 0.1\text{ m} = 10\text{ cm}, \quad R = 10^4\text{ m}, \quad P_t = 5\times 10^4\text{ W}, \quad G = 10^{25/10} = 316.23$$
- **Bước 2 — Tính theo từng chặng vật lý (để thấy rõ bản chất $1/R^4$!):**
  1. Mật độ công suất đập tới mục tiêu: $W_1 = \frac{P_t G}{4\pi R^2} = \frac{5\times 10^4 \times 316.23}{4\pi (10^4)^2} = 1.258\times 10^{-2}\text{ W/m}^2$.
  2. Công suất mục tiêu tán xạ lại: $P_{\text{scat}} = W_1 \cdot \sigma = 1.258\times 10^{-2} \times 1.0 = 1.258\times 10^{-2}\text{ W}$.
  3. Mật độ công suất quay về tới trạm Radar: $W_2 = \frac{P_{\text{scat}}}{4\pi R^2} = \frac{1.258\times 10^{-2}}{4\pi (10^4)^2} = 1.001\times 10^{-11}\text{ W/m}^2$.
  4. Diện tích lưới thu của anten Radar: $A_{em} = \frac{\lambda^2}{4\pi} G = \frac{0.1^2}{4\pi}\times 316.23 = 0.2516\text{ m}^2$.
  5. Công suất thu được: $P_r = W_2 \cdot A_{em} = 1.001\times 10^{-11}\times 0.2516 = \mathbf{2.520\times 10^{-12}\text{ W}} = \mathbf{-85.99\text{ dBm}}$.
- **Kiểm chéo công thức gọn Monostatic:**
  $$P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4} = \frac{5\times 10^4 \times (316.23)^2 \times 0.1^2 \times 1.0}{(4\pi)^3 \times (10^4)^4} = \mathbf{2.520\times 10^{-12}\text{ W}}\quad\checkmark$$
- **(b) Khi $R$ tăng gấp đôi lên $20\text{ km}$:**
  - Vì $P_r \propto 1/R^4$, công suất thu giảm **$2^4 = 16$ lần ($-12.04\text{ dB}$)**:
    $$P_r(20\text{ km}) = \frac{2.520\times 10^{-12}}{16} = \mathbf{1.575\times 10^{-13}\text{ W}} = \mathbf{-98.03\text{ dBm}}$$
  - Muốn giữ nguyên $P_r = -85.99\text{ dBm}$ tại $20\text{ km}$, phải tăng công suất phát lên **16 lần**:
    $$P_{t,\text{mới}} = 50\text{ kW} \times 16 = \mathbf{800\text{ kW!}}$$

---

## 8. Bảng tóm tắt công thức bỏ túi

| Khái niệm | Công thức chính | Đơn vị & Lưu ý sống còn |
|---|---|---|
| **Axial Ratio** | $AR = OA/OB \ge 1$; $AR_{\text{dB}} = 20\log_{10}(OA/OB)$ | Hệ số **20**; CP đạt chuẩn: **$AR_{\text{dB}} \le 3\text{ dB}$** |
| **PLF (tổng quát)** | $PLF = e_p = \|\hat{\rho}_w \cdot \hat{\rho}_a\|^2$ | LP–LP: $\cos^2\psi_p$; **LP–CP: luôn $0.5$ (−3.01 dB)**; **RHCP–RHCP: 1**; **RHCP–LHCP: 0** |
| **Băng thông** | $FBW(\%) = \frac{f_H-f_L}{f_0}\times 100\%$; $f_0 = \frac{f_H+f_L}{2}$ | Băng rộng dùng $f_H:f_L$; **Giao BW** = $\max(f_{L}) \to \min(f_H)$ |
| **Chiều dài hiệu dụng** | $V_{oc} = \vec{E}_i \cdot \vec{l}_e$ | $l_e$ [m], $E_i$ [V/m], $V_{oc}$ [V] |
| **Khẩu độ hiệu dụng** | $A_{em} = \frac{\lambda^2}{4\pi}D_0$; $e_{ap} = A_{em}/A_p$ | Parabol thực tế: $e_{ap} \approx 55\text{–}70\%$; $A_c = A_{em} + A_s + A_L$ |
| **Friis (1 chiều)** | $\frac{P_r}{P_t} = e_{cdt}e_{cdr}(1-\|\Gamma_t\|^2)(1-\|\Gamma_r\|^2)\left(\frac{\lambda}{4\pi R}\right)^2 D_t D_r PLF$ | **$1/R^2$** ($\times 2 R \Rightarrow -6\text{ dB}$); ĐK: $R > 2D^2/\lambda$ |
| **FSPL (dB)** | $20\log_{10}f_{\text{GHz}} + 20\log_{10}R_{\text{km}} + 92.45$ | Bắt buộc dùng **GHz** và **km** |
| **Radar (2 chiều)** | $\frac{P_r}{P_t} = e_{cdt}e_{cdr}(1-\|\Gamma_t\|^2)(1-\|\Gamma_r\|^2)\sigma\frac{D_t D_r}{4\pi}\left(\frac{\lambda}{4\pi R_1 R_2}\right)^2 PLF$ | **$1/R^4$** ($\times 2 R \Rightarrow -12\text{ dB}$, cần **×16 $P_t$**!) |

---

## 9. 🩹 Góc Gỡ Rối & 3 Bẫy Phỏng Vấn Cực Sâu Viettel (Nâng cấp sau Vòng 1)

![Gỡ rối 3 bẫy phỏng vấn Viettel: đảo tay CP, XPD, cố định chảo và mạch thu RF](./images/fix03_dao_tay_CP_va_chao_co_dinh_f2.png)

> **Bối cảnh nâng cấp:** Sau Vòng 1 (8.50/10), học sinh đã làm chắc nền tảng cơ bản nhưng còn **3 lỗ hổng phỏng vấn sâu chuẩn Viettel 20 triệu** dưới đây. Mục này băm nhỏ từng bẫy thành các bước siêu dễ hiểu kèm ví dụ mẫu đã kiểm chứng bằng Python.

### 9.1. Bẫy 1 — Phản xạ đảo tay Phân cực tròn (khử nhiễu mưa Radar) & Chỉ số XPD

#### (a) Tại sao Radar phát RHCP lại "mù" trước cơn mưa?
- **Bước 1 — Sóng đi:** Radar phát sóng **RHCP** bay về phía trước ($+z$) đập vào **giọt mưa hình cầu** hoặc **tấm gương phẳng kim loại**.
- **Bước 2 — Giây phút phản xạ:** Chiều quay **tuyệt đối trong không gian** của đầu mút $\vec{E}$ **giữ nguyên**, nhưng **chiều truyền sóng bị quay ngược lại ($-z$)** bay về phía Radar.
- **Bước 3 — Soi lại quy tắc IEEE:** Đưa ngón cái chỉ về phía Radar ($-z$), các ngón **bàn tay trái** mới khớp chiều quay! Vậy **sóng phản xạ 1 lần đã đổi tay từ RHCP → LHCP!**
- **Bước 4 — Hệ quả thực chiến cực đỉnh:** Anten thu của Radar vẫn là **RHCP**, nên nó **triệt tiêu sóng LHCP** từ hàng tỷ giọt mưa hình cầu ($PLF \approx 0$). Trong khi đó, mục tiêu phức tạp như máy bay/UAV có nhiều góc cạnh phản xạ chẵn lần (góc vuông phản xạ **2 lần**: RHCP → LHCP → **RHCP**) nên vẫn dội lại sóng RHCP rõ nét! *(Đó là lý do Radar thời tiết / Radar phòng không dùng CP để lọc mưa siêu tốt!)*

#### (b) Quy đổi trực tiếp giữa Axial Ratio ($AR$) và Độ phân lập phân cực chéo ($XPD$)
Khi một anten CP không tròn tuyệt đối ($AR > 1$), nó luôn rò ra một phần phân cực chéo (vd: anten RHCP vẫn lẫn chút LHCP). Tỷ số giữa thành phần đồng phân cực (co-pol) và chéo phân cực (cross-pol) gọi là **XPD (Cross-Polarization Discrimination)**:
$$r = 10^{AR_{\text{dB}} / 20} \qquad \Longrightarrow \qquad XPD_{\text{dB}} = 20\log_{10}\!\left(\frac{r + 1}{r - 1}\right)$$

> **Mẹo nhớ 3 mốc vàng từ hình vẽ `fix03`:**
> - $AR = 1.00\text{ dB}$ ($r = 1.122$) $\Leftrightarrow XPD = \mathbf{24.81\text{ dB}}$ (rất sạch!)
> - $AR = 1.73\text{ dB}$ ($r = 1.220$) $\Leftrightarrow XPD = \mathbf{20.06\text{ dB} \approx 20\text{ dB}}$ *(chính là thông số chuẩn trong bài báo **Liang 2015**!)*
> - $AR = 3.00\text{ dB}$ ($r = 1.413$) $\Leftrightarrow XPD = \mathbf{15.34\text{ dB}}$ *(biên công nghiệp của CP!)*

#### Ví dụ mẫu 9.1 (Kiểm chứng Python)
Nếu datasheet ghi anten có $AR_{\text{dB}} = 1.50\text{ dB}$, hãy tính $XPD_{\text{dB}}$:
- Bước 1: $r = 10^{1.50/20} = 1.1885$.
- Bước 2: $XPD_{\text{dB}} = 20\log_{10}\!\left(\frac{1.1885 + 1}{1.1885 - 1}\right) = 20\log_{10}\!\left(\frac{2.1885}{0.1885}\right) = \mathbf{21.30\text{ dB}}$.
*(Càng gần $AR = 0\text{ dB}$ thì mẫu số $r - 1 \to 0$, nên $XPD \to +\infty\text{ dB}$!)*

---

### 9.2. Bẫy 2 — "Cố định Gain ($P_r \propto 1/f^2$)" đối lập với "Cố định Chảo ($P_r \propto f^2$)" & Tối ưu Radar

Đọc kỹ đề bài trước khi trả lời câu hỏi phỏng vấn! Có **2 kịch bản hoàn toàn ngược dấu nhau**:
1. **Kịch bản A — Cố định Gain ($G_t, G_r$ không đổi):**
   $$\frac{P_r}{P_t} = G_t G_r \left(\frac{\lambda}{4\pi R}\right)^2 \propto \lambda^2 \propto \frac{1}{f^2}$$
   → Tăng $f$ gấp 2 lần: **$P_r$ GIẢM 4 lần ($-6.02\text{ dB}$)** vì lưới thu $A_{em} = \frac{\lambda^2}{4\pi}G$ co nhỏ đi 4 lần!
2. **Kịch bản B — Cố định 2 chảo parabol ($A_{et}, A_{er}$ không đổi):**
   Thay $G_t = \frac{4\pi A_{et}}{\lambda^2}$ và $G_r = \frac{4\pi A_{er}}{\lambda^2}$ vào phương trình Friis:
   $$\frac{P_r}{P_t} = \frac{4\pi A_{et}}{\lambda^2}\cdot\frac{4\pi A_{er}}{\lambda^2}\cdot\left(\frac{\lambda}{4\pi R}\right)^2 = \mathbf{\frac{A_{et}\,A_{er}}{\lambda^2\,R^2}} \propto \frac{1}{\lambda^2} \propto \mathbf{f^2!}$$
   → Tăng $f$ gấp 2 lần: **$P_r$ TĂNG 4 lần ($+6.02\text{ dB}$)**! *(Vì mỗi chảo giữ nguyên kích thước vật lý nên càng tăng $f$, búp sóng càng nhọn — Gain mỗi chảo tăng $\times 4$ (+6 dB); hai chảo cộng lại $+12\text{ dB}$, trừ đi FSPL tăng $+6\text{ dB}$, kết quả vẫn LÃI $+6\text{ dB}$!)*

#### Mẹo tối ưu thực chiến cho Radar Monostatic (thay vì tăng $P_t$ gấp 16 lần!)
Từ $P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4}$, khi $P_t$ giữ nguyên và muốn **tăng tầm $R$ gấp 2 lần** (bù suy hao $-12.04\text{ dB}$):
- Vì $P_r \propto G^2$, ta chỉ cần **tăng Gain $G$ của anten lên 4 lần ($+6.02\text{ dB}$)**.
- Mà với anten chảo parabol, $G = e_{ap}\left(\frac{\pi d}{\lambda}\right)^2 \propto d^2 \implies P_r \propto \mathbf{d^4}$!
- Do đó, chỉ cần **tăng đường kính chảo $d$ lên 2 lần** (giữ nguyên $P_t, f, e_{ap}$) là tầm phát hiện $R_{\max}$ **tăng đúng 2 lần**!

#### Ví dụ mẫu 9.2 (Kiểm chứng Python)
Hai chảo parabol giống hệt nhau có đường kính $d = 0.8\text{ m}$, $e_{ap} = 65\%$, cách nhau $R = 15\text{ km}$, phát $P_t = 2\text{ W}$ ($33.01\text{ dBm}$), bỏ qua mọi tổn hao khác.
- Bước 1: $A_p = \frac{\pi (0.8)^2}{4} = 0.5027\text{ m}^2 \implies A_e = 0.65 \times 0.5027 = \mathbf{0.3267\text{ m}^2}$.
- Bước 2 — Ở **$f_1 = 5\text{ GHz}$** ($\lambda_1 = 0.06\text{ m}$):
  $$P_{r1} = 2 \times \frac{(0.3267)^2}{(0.06)^2 (15\,000)^2} = 2.636\times 10^{-7}\text{ W} = \mathbf{-35.79\text{ dBm}} \quad (G_1 = 30.57\text{ dBi})$$
- Bước 3 — Ở **$f_2 = 10\text{ GHz}$** ($\lambda_2 = 0.03\text{ m}$, gấp đôi $f_1$):
  $$P_{r2} = 2 \times \frac{(0.3267)^2}{(0.03)^2 (15\,000)^2} = 1.054\times 10^{-6}\text{ W} = \mathbf{-29.77\text{ dBm}} \quad (G_2 = 36.59\text{ dBi})$$
- Kiểm tra chênh lệch: $-29.77 - (-35.79) = \mathbf{+6.02\text{ dB}}$ (tăng đúng 4 lần)! ✅

---

### 9.3. Bẫy 3 — Liên thông Trường điện từ → Mạch thu RF ($E_i \to l_e \to V_{oc} \to P_T$)

Nhiều người mới học bị "đứt gãy" giữa hai thế giới: sóng điện từ tính bằng $E_i$ **[V/m]**, còn mạch thu RF tính bằng $V_{oc}$ **[V]** và công suất $P_T$ **[W]**. Mạch tương đương Thevenin (Slide ET3280 Ch.2 tr.49–52) nối liền hai thế giới trong đúng **3 bước**:

1. **Bước 1 — Sóng tới cảm ứng điện áp hở mạch đỉnh $V_{oc}$:**
   $$V_{oc} = \vec{E}_i \cdot \vec{l}_e \qquad (\text{đồng phân cực: } |V_{oc}| = |E_i|\,|l_e|\;\text{ [V, biên độ đỉnh]})$$
2. **Bước 2 — Phối hợp trở kháng liên hợp ($Z_T = Z_A^* = R_A - jX_A$) để rút công suất cực đại:**
   - Phần ảo $jX_A$ và $-jX_A$ triệt tiêu hoàn toàn! Tổng trở vòng $= R_A + R_A = 2R_A$.
   - Dòng điện đỉnh qua tải: $|I_m| = \frac{|V_{oc}|}{2R_A}$.
   - **Công suất trung bình thực giao vào tải $P_T$** (nhớ hệ số $\frac{1}{2}$ khi dùng biên độ **ĐỈNH**!):
     $$P_T = \frac{1}{2}|I_m|^2 R_A = \frac{1}{2}\left(\frac{|V_{oc}|}{2R_A}\right)^2 R_A = \mathbf{\frac{|V_{oc}|^2}{8 R_A}}$$
   - Khi anten **không tổn hao** ($R_L = 0$): $R_A = R_{rad} \implies P_T = \dfrac{|V_{oc}|^2}{8 R_{rad}}$.
   > **⚠️ Bẫy kinh điển:** Nếu dùng giá trị **hiệu dụng RMS** ($V_{oc,\text{rms}} = |V_{oc}|/\sqrt{2}$) thì công thức là $P_T = \frac{V_{oc,\text{rms}}^2}{4 R_A}$; còn dùng **biên độ ĐỈNH** (chuẩn giáo trình Balanis / ET3280) thì bắt buộc chia cho **$8 R_A$**!
3. **Bước 3 — Kiểm chéo sang khẩu độ hiệu dụng $A_{em}$ và độ định hướng $D_0$:**
   Mật độ công suất sóng phẳng (với trở kháng sóng chân không $\eta_0 = 120\pi \approx 377\ \Omega$):
   $$W_i = \frac{|E_i|^2}{2\eta_0} \quad [\text{W/m}^2] \qquad \Longrightarrow \qquad A_{em} = \frac{P_T}{W_i} \qquad \Longrightarrow \qquad D_0 = \frac{4\pi A_{em}}{\lambda^2}$$

#### Ví dụ mẫu 9.3 (Kiểm chứng Python — Dipole $\lambda/2$ lý tưởng ở 300 MHz)
Sóng phẳng biên độ đỉnh $|E_i| = 5\text{ mV/m}$ chiếu đồng phân cực vào dipole $\lambda/2$ không tổn hao tại $f = 300\text{ MHz}$ ($\lambda = 1.0\text{ m}$, $l_e = \lambda/\pi = 0.3183\text{ m}$, $R_{rad} = 73\ \Omega$).
- **Bước 1:** $|V_{oc}| = |E_i|\,l_e = 5\times 10^{-3}\times 0.3183 = \mathbf{1.592\text{ mV}}$.
- **Bước 2:** $P_T = \frac{(1.592\times 10^{-3})^2}{8 \times 73} = 4.337\times 10^{-9}\text{ W} = \mathbf{4.337\text{ nW}}$.
- **Bước 3:** $W_i = \frac{(5\times 10^{-3})^2}{2\times 120\pi} = 3.316\times 10^{-8}\text{ W/m}^2$.
- **Bước 4:** $A_{em} = \frac{P_T}{W_i} = \frac{4.337\times 10^{-9}}{3.316\times 10^{-8}} = \mathbf{0.1308\text{ m}^2 = 1308.1\text{ cm}^2}$.
- **Kiểm chéo $D_0$:** $D_0 = \frac{4\pi \times 0.1308}{1.0^2} = \mathbf{1.644\ (2.16\text{ dBi})}$ ✅ *(Trùng khít giá trị sách giáo khoa $D_0 = 1.643 = 2.15\text{ dBi}$ của dipole $\lambda/2$!)*

---
*Chuyển sang file `Bai_03_DeKiemTra.md` (Vòng 1) hoặc `Bai_03_DeKiemTra_Vong2.md` (Vòng 2 — 3 bẫy phỏng vấn sâu) để tự kiểm tra năng lực — KHÔNG xem lại đáp án khi chưa tự giải xong 100%!*
