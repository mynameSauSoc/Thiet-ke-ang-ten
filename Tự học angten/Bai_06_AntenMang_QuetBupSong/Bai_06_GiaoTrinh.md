# BÀI 06: ANTEN MẢNG (ANTENNA ARRAY), NHÂN ĐỒ THỊ, QUÉT BÚP SÓNG, GRATING LOBE, DOLPH–CHEBYSHEV & MẢNG PHA 5G/RADAR
*(Từ "đoàn người vẫy tay & sóng hồ nước" đến trái tim của Trạm gốc 5G Massive MIMO & Radar Viettel)*

> **Nguồn kiến thức gốc:** Bám sát 100% **Slide ET3280 Chương 4 — Anten Mảng** (43 trang, GV Lê Hải Đăng, ĐHBKHN) kết hợp **Bản viết tay `Lý thuyết và bài tập Anten và truyền sóng` tr.8–9** (ví dụ mảng $N=4$ và $N=5$).  
> **Mục tiêu sau bài này:** Bạn nhìn vào bất kỳ anten mảng nào (từ 2 dipole trên nóc nhà đến mảng phẳng 256 phần tử của trạm 5G Viettel 28 GHz) đều **tưởng tượng ra ngay búp sóng sẽ chĩa về đâu, khi nào mọc "búp sóng giả" chết người (Grating Lobe), bấm được chính xác góc lệch pha $\alpha$ từng độ, và trả lời tự tin mọi câu phỏng vấn về Dolph–Chebyshev & kiến trúc Hybrid Phased Array!**

---

## MỤC LỤC BÀI HỌC
1. [Tại sao phải ghép mảng anten? (3 lý do sống còn)](#1-tai-sao-phai-ghep-mang-anten)
2. [Mảng 2 phần tử & Nguyên lý Nhân đồ thị phương hướng](#2-mang-2-phan-tu--nguyen-ly-nhan-do-thi-phuong-huong)
3. [Mảng tuyến tính đều $N$ phần tử (ULA) & Quy tắc đếm búp sóng](#3-mang-tuyen-tinh-deu-n-phan-tu-ula--quy-tac-dem-bup-song)
4. [Quét búp sóng điện tử (Beam Steering) & Cạm bẫy Grating Lobe](#4-quet-bup-song-dien-tu-beam-steering--cam-bay-grating-lobe)
5. [Tiếp điện không đều (Dolph–Chebyshev) & Đánh đổi SLL ↔ HPBW/Gain](#5-tiep-dien-khong-deu-dolphchebyshev--danh-doi-sll--hpbwgain)
6. [Mảng phẳng 2D ($N \times M$) & 3 Kiến trúc Mảng pha 5G/Radar](#6-mang-phang-2d-n--m--3-kien-truc-mang-pha-5gradar)
7. [Ba ví dụ mẫu giải chi tiết từng bước (Kiểm chứng 100% bằng Python)](#7-ba-vi-du-mau-giai-chi-tiet-tung-buoc)
8. [Bảng tra nhanh công thức, bẫy ký hiệu & mẹo phỏng vấn Viettel](#8-bang-tra-nhanh-cong-thuc-bay-ky-hieu--meo-phong-van-viettel)
9. [🩹 Góc Gỡ Rối & 3 Vũ Khí Mảng Pha Thực Chiến Viettel (Giải góc GL, Scan Loss, Beam Squint & TTD)](#9--goc-go-roi--3-vu-khi-mang-pha-thuc-chien-viettel-giai-goc-gl-scan-loss-beam-squint--ttd)

---

## 1. Tại sao phải ghép mảng anten?

### (a) Hình dung đời thường (cho người bắt đầu từ con số 0)
Hãy tưởng tượng bạn đứng giữa sân vận động rộng mênh mông muốn gọi bạn ở tận khán đài đối diện:
- **1 chiếc loa nhỏ (1 anten đơn lẻ):** tiếng kêu tản ra tứ phía, vừa yếu vừa không biết chĩa thẳng tới người cần nghe.
- **Một hàng 8 chiếc loa giống hệt nhau (Anten mảng):**
  1. **Nói to và xa hơn hẳn:** cùng dồn năng lượng vào một hướng hẹp thay vì bắn lung tung lên trời và xuống đất.
  2. **Xoay hướng phát bằng "điện tử", KHÔNG cần mô-tơ!** Chỉ cần ra lệnh cho loa bên trái kêu *trước* loa bên phải một tích tắc (đổi **độ trễ / lệch pha**), âm thanh từ 8 loa sẽ **chồng khít lên nhau ở một hướng chéo** — muốn chĩa sang trái hay sang phải chỉ tốn vài phần triệu giây! Radar quân sự ngày xưa phải quay cả cái chảo sắt nặng hàng tấn bằng mô-tơ; Radar hiện đại của Viettel đứng im re mà vẫn quét sạch bầu trời trong nháy mắt!
  3. **Bịt miệng nhiễu (Null Steering):** giống như thả nhiều viên sỏi xuống mặt hồ — có chỗ gợn sóng **cộng dồn cao vút (Bụng sóng / MAX)**, có chỗ sóng **triệt tiêu phẳng lì (Nút sóng / NULL)**. Kỹ sư có thể cố tình chĩa đúng "điểm mù phẳng lì" đó thẳng vào hướng kẻ địch đang gây nhiễu phá sóng!

### (b) Bản chất vật lý & Công thức chuẩn (ET3280 Ch.4 tr.6–8)
Một **anten mảng (Antenna Array)** là tập hợp nhiều phần tử anten (dipole, patch vi dải, horn...) được sắp xếp theo cấu trúc xác định và cấp tín hiệu (biên độ, pha) có kiểm soát.

3 lý do cốt lõi phải ghép mảng:
1. **Tăng kích thước khẩu độ hiệu dụng $A_{em} \implies$ tăng mạnh hệ số định hướng $D_0$:**
   $$D_0 = \frac{4\pi}{\lambda^2} A_{em}$$
   - Trong đó: $\lambda = c/f$ là bước sóng (m), $A_{em}$ là diện tích hiệu dụng cực đại ($\text{m}^2$). Ghép mảng giúp mở rộng $A_{em}$ mà không cần làm 1 chiếc anten đơn cồng kềnh khó chế tạo.
2. **Quét búp sóng điện tử (Beam Steering):** đổi pha điện tử để lái búp chính theo mọi hướng mong muốn trong không gian (trạm gốc **5G Massive MIMO**, **Radar AESA**).
3. **Định dạng búp sóng (Beam Shaping):** giảm **búp sóng phụ (SLL — Side-Lobe Level)** để chống báo mục tiêu giả, đồng thời đặt **điểm mù (NULL)** vào hướng nhiễu.

**5 tham số điều khiển hình dạng đồ thị bức xạ của mảng** (Ch.4 tr.8):
1. Cấu hình hình học sắp xếp mảng (tuyến tính 1D, phẳng 2D, vòng tròn 3D).
2. Khoảng cách giữa các phần tử ($d$).
3. Biên độ kích thích của từng phần tử ($A_n$).
4. Độ lệch pha kích thích giữa các phần tử ($\alpha_n$).
5. Đồ thị bức xạ của riêng từng phần tử ($E_{\text{phần tử}}$).

---

## 2. Mảng 2 phần tử & Nguyên lý Nhân đồ thị phương hướng

![Nguyên lý Nhân đồ thị phương hướng và 3 cấu hình mảng 2 phần tử kinh điển](images/fig01_nhan_do_thi_va_mang_2_phan_tu.png)

### (a) Hình dung đời thường
Hãy nghĩ đến **một đội đồng diễn vẫy cờ** đứng thành hàng:
- **Bản thân mỗi người cầm cờ** có khả năng vẫy mạnh sang ngang nhưng yếu ở trước mặt/sau lưng — đó chính là **$E_{\text{phần tử}}$** (sức mạnh của 1 cá nhân).
- **Cách xếp hàng và nhịp hô "1–2–1–2"** (đứng cách nhau bao xa, ai giơ tay trước, ai giơ tay sau) — đó chính là **$AF$ (Array Factor — Hệ số mảng)**, chỉ quan tâm đến đội hình chứ coi mỗi người là một chấm tròn như nhau!
- **Ấn tượng khán giả nhìn thấy** = **(Sức mạnh 1 người) × (Hiệu ứng đội hình)**. Nếu 1 cá nhân không vẫy tới hướng nào ($E_{\text{pt}} = 0$), **HOẶC** đội hình triệt tiêu nhau ở hướng nào ($AF = 0$), thì ở hướng đó chắc chắn **bằng 0 (NULL)**!

### (b) Bản chất vật lý & Công thức chuẩn (ET3280 Ch.4 tr.9–22)

> **Định lý Nhân đồ thị phương hướng (Pattern Multiplication — Ch.4 tr.18):**  
> Trường bức xạ tổng ở trường xa của một mảng gồm các phần tử **giống hệt nhau và đặt cùng hướng** bằng tích của trường do 1 phần tử đặt tại gốc tọa độ gây ra với **Hệ số mảng ($AF$)**:
> $$E_{\text{tổng}}(\theta, \phi) = E_{\text{phần tử}}(\theta, \phi) \times AF(\theta, \phi)$$

- **Ký hiệu & đơn vị:**
  - $E_{\text{phần tử}}(\theta, \phi)$: cường độ điện trường (V/m) hoặc đồ thị chuẩn hóa (không thứ nguyên) của 1 phần tử đơn.
  - $AF(\theta, \phi)$: hệ số mảng (không thứ nguyên) khi thay mỗi phần tử bằng **1 nguồn điểm đẳng hướng (isotropic)** cùng biên độ và pha kích thích.
  - $\theta, \phi$: góc nâng (polar angle từ $+z$) và góc phương vị (azimuth trong mặt phẳng $xy$), tính bằng độ hoặc radian.
- **Giới hạn áp dụng (Cực kỳ quan trọng!):**
  - Chỉ đúng ở **trường xa (Far-field)** (các tia sóng $r_1, r_2, \dots$ coi như song song nhau: $r_1 \approx r - \frac{d}{2}\cos\gamma,\; r_2 \approx r + \frac{d}{2}\cos\gamma$).
  - Các phần tử phải **giống nhau và cùng phương phân cực** (nếu phần tử 1 là dipole đứng, phần tử 2 xoay ngang thì **KHÔNG** nhân trực tiếp kiểu này được!).
  - Công thức lý tưởng bỏ qua **hỗ cảm điện từ (mutual coupling)** giữa các phần tử đứng sát nhau ($d < 0.5\lambda$). Trong thực tế thiết kế trên HFSS/CST, hỗ cảm có thể làm lệch trở kháng vào và méo nhẹ đồ thị.

**Xem hàng trên Hình 1:**
- Dipole $\lambda/2$ đặt dọc trục $z$: **$\text{HPBW} = 78.1^\circ$** (bức xạ đều phương ngang $\theta=90^\circ$, điểm mù ở $0^\circ, 180^\circ$).
- Hệ số mảng $AF$ của 2 điểm đẳng hướng cách nhau $d = \lambda/2$, đồng pha ($\alpha = 0^\circ$): **$\text{HPBW} = 60.0^\circ$**.
- Sau khi nhân lại: $E_{\text{tổng}}$ bị **bóp hẹp rõ rệt xuống $\text{HPBW} = 47.8^\circ$**!

### Ba cấu hình mảng 2 phần tử đẳng hướng kinh điển (Hàng dưới Hình 1 — Ch.4 tr.10–14)
Đặt 2 phần tử cùng biên độ dọc trục $z$, cách nhau $d$, lệch pha tương đối $\alpha$ (tính theo công thức tổng quát $\psi = kd\cos\theta + \alpha$, với $k = 2\pi/\lambda$):

| Cấu hình | Thông số $(d, \alpha)$ | Hàm chuẩn hóa $|f(\theta)| = |\cos(\psi/2)|$ | Hướng MAX | Hướng NULL | Đặc điểm ghi nhớ |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **(A) Đồng pha (Broadside)** | $d = \lambda/2,\ \alpha = 0^\circ$ | $\left\|\cos\!\left(\frac{\pi}{2}\cos\theta\right)\right\|$ | $90^\circ, 270^\circ$ | $0^\circ, 180^\circ$ | Bắn **vuông góc** trục mảng (hình số 8 nằm ngang). |
| **(B) Ngược pha (End-fire 2 chiều)** | $d = \lambda/2,\ \alpha = 180^\circ$ | $\left\|\sin\!\left(\frac{\pi}{2}\cos\theta\right)\right\|$ | $0^\circ, 180^\circ$ | $90^\circ, 270^\circ$ | Bắn **dọc trục** mảng về cả 2 đầu (số 8 đứng). |
| **(C) Cardioid (Bắn 1 chiều!)** | $d = \lambda/4,\ \alpha = -90^\circ$ | $\left\|\cos\!\left(\frac{\pi}{4}\cos\theta - \frac{\pi}{4}\right)\right\|$ | **$0^\circ$ ($+z$)** | **$180^\circ$ ($-z$)** | Hình **trái tim**: dồn sóng 1 chiều, triệt tiêu hoàn toàn chiều ngược lại! |

> **Lưu ý về dấu của $\alpha$ (bẫy hay nhầm nhất!):**  
> Ở hàng (C), mảng đặt dọc trục $z$: phần tử #1 ở gốc ($z=0$) có pha $0$, phần tử #2 ở $z=+d$ có pha **$\alpha$**. Sóng từ #2 truyền lên $+z$ đi **ngắn hơn** một đoạn $d\cos\theta$, nên đến trước về mặt đường đi với pha $+kd\cos\theta$. Vì vậy tổng lệch pha là $\psi = kd\cos\theta + \alpha$.  
> - Khi **$\alpha = -90^\circ$** ($-\pi/2$): tại $\theta = 0^\circ$ ($+z$), $\psi = \frac{\pi}{2}(1) - \frac{\pi}{2} = \mathbf{0} \implies$ **MAX ở $+z$**; tại $\theta = 180^\circ$ ($-z$), $\psi = -\frac{\pi}{2} - \frac{\pi}{2} = \mathbf{-\pi} \implies$ **NULL ở $-z$**!  
> - Nếu đảo dấu thành $\alpha = +90^\circ$: búp sóng hình trái tim sẽ **lộn ngược xuống $-z$**!

---

## 3. Mảng tuyến tính đều $N$ phần tử (ULA) & Quy tắc đếm búp sóng

### (a) Hình dung đời thường
Nếu 2 người vẫy cờ tạo ra 2 vệt sóng to rộng, thì khi xếp **hàng $N = 4, 8, 16, 64$ người** cách đều nhau một khoảng $d$, tất cả đồng loạt giơ tay theo nhịp lệch nhau đều đặn $\alpha$:
- Hướng mà mọi người **vô tình "đồng bộ tuyệt đối"** (tất cả sóng tới cùng lúc tại đỉnh) sẽ vọt cao lên gấp $N$ lần về biên độ ($N^2$ lần về công suất!) — tạo thành **Búp chính (Main Lobe)** nhọn hoắt!
- Các hướng hơi lệch đi một chút, người này ở đỉnh thì người kia rơi xuống đáy, nên chúng triệt tiêu gần hết nhau — chỉ còn lăn tăn các **Búp phụ (Side Lobes)** nhỏ thấp hơn nhiều!

### (b) Công thức tổng quát (ET3280 Ch.4 tr.25–30)
Với $N$ phần tử giống nhau, **đồng biên** ($A_0 = A_1 = \dots = A_{N-1}$), cách đều nhau khoảng $d$, lệch pha đều $\alpha$ giữa 2 phần tử liên tiếp (dòng phần tử thứ $n$ là $I_n = A_0 e^{jn\alpha}$):

$$AF = A_0 \sum_{n=0}^{N-1} e^{jn\psi} = A_0 \, e^{j\frac{(N-1)\psi}{2}} \frac{\sin(N\psi/2)}{\sin(\psi/2)}$$

Bỏ hệ số pha chung $e^{j(N-1)\psi/2}$ và **chuẩn hóa** về giá trị cực đại $N \cdot A_0$, ta được công thức "gối đầu giường":
$$\boxed{|f(\psi)| = \frac{1}{N}\left|\frac{\sin(N\psi/2)}{\sin(\psi/2)}\right|, \qquad \psi = kd\cos\gamma + \alpha}$$

Trong đó **$k = \frac{2\pi}{\lambda}$** (rad/m), **$d$** là khoảng cách giữa 2 phần tử liền kề (m), **$\alpha$** là độ lệch pha kích thích (rad), và **$\cos\gamma$** phụ thuộc **trục đặt mảng** (Ch.4 tr.28–30):

| Trục đặt mảng | Giá trị $\cos\gamma = \hat{a}_{\text{trục}} \cdot \hat{a}_r$ | Công thức góc pha tổng $\psi$ |
| :--- | :---: | :---: |
| **Dọc trục $z$** | $\cos\theta$ | $\psi = kd\cos\theta + \alpha$ |
| **Dọc trục $x$** | $\sin\theta\cos\phi$ | $\psi = kd\sin\theta\cos\phi + \alpha$ |
| **Dọc trục $y$** | $\sin\theta\sin\phi$ | $\psi = kd\sin\theta\sin\phi + \alpha$ |

> **CẢNH BÁO BẪY KÝ HIỆU (Slide vs Bản viết tay tr.8!):**
> - **Slide ET3280 Ch.4** viết: $\psi = kd\cos\theta + \alpha$ ($\psi$: pha tổng, $\alpha$: lệch pha cấp điện giữa 2 phần tử).
> - **Bản viết tay tr.8 (Long Đặng)** đổi tên chữ cái: $\alpha = \varphi + kd\cos\theta$ ($\alpha$: pha tổng, $\varphi$: lệch pha cấp điện!).  
> Bản chất vật lý **giống hệt nhau 100%**! Trong toàn bộ giáo trình và đề kiểm tra này, ta thống nhất theo chuẩn **Slide ET3280** ($\psi, \alpha$). Khi xem lại vở chép tay, chỉ cần tự dịch trong đầu: `α (vở) ↔ ψ (Slide)` và `φ (vở) ↔ α (Slide)`!

### Quy tắc đếm búp sóng & tính chất vàng trong 1 chu kỳ $2\pi$ của $\psi$ (Ch.4 tr.31 & Bản viết tay tr.8)
Hàm $|f(\psi)|$ tuần hoàn với chu kỳ $2\pi$ và đối xứng qua $\psi = \pi$. Trong **mỗi chu kỳ $2\pi$** (ví dụ $\psi \in [0, 2\pi]$ hoặc $[-\pi, \pi]$):
1. **Số cực đại chính (Main Lobe):** luôn là **1 búp chính** (nếu tính cả 2 đầu mút $0$ và $2\pi$ của chu kỳ $[0, 2\pi]$ thì mỗi đầu chiếm *một nửa* búp chính, gộp lại đúng 1 búp chính nguyên vẹn có tổng độ rộng $\Delta\psi_{\text{main}} = \mathbf{4\pi/N}$).
2. **Số búp sóng phụ (Side Lobes):** luôn là **$(N - 2)$ búp phụ**, mỗi búp có độ rộng $\Delta\psi_{\text{side}} = \mathbf{2\pi/N}$.
   - *Kiểm tra tổng độ rộng:* $1 \times \frac{4\pi}{N} + (N-2) \times \frac{2\pi}{N} = \frac{2\pi N}{N} = 2\pi$ — **khớp 100%!**
   - *Kiểm tra tổng số búp:* $1 + (N-2) = \mathbf{N-1}$ búp!
   - Ví dụ: $N = 4 \implies 1$ chính + $2$ phụ; $N = 5 \implies 1$ chính + $3$ phụ; $N = 8 \implies 1$ chính + $6$ phụ.
3. **Vị trí các điểm mù (NULL):** tử số $\sin(N\psi/2) = 0$ trong khi mẫu số $\sin(\psi/2) \ne 0$:
   $$\psi_{\text{null}} = \pm \frac{2m\pi}{N}, \qquad m = 1, 2, 3, \dots \quad (\text{nhưng } m \ne kN)$$
4. **Độ cao búp phụ đầu tiên (SLL — Side-Lobe Level):**
   $$SLL = \frac{|\text{đỉnh búp phụ lớn nhất}|}{|\text{đỉnh búp chính}|}, \qquad SLL_{\text{dB}} = 20\log_{10}(SLL)$$
   - Khi **$N$ nhỏ**, SLL hơi cao (ví dụ $N=4$: $-11.30\text{ dB}$; $N=5$: $-12.04\text{ dB}$; $N=16$: $-13.15\text{ dB}$).
   - Khi **$N$ lớn** (mảng đều rất dài), búp phụ đầu tiên **KHÔNG biến mất về 0**, mà luôn dừng lại ở ngưỡng cố định:
     - Đỉnh thực tế (tại $N\psi/2 \approx 1.4303\pi$): $SLL \approx 0.2172 \implies \mathbf{-13.26\text{ dB}}$.
     - Xấp xỉ nhanh giữa hai điểm null (tại $N\psi/2 \approx 3\pi/2$): $SLL \approx \dfrac{2}{3\pi} \approx 0.2122 \implies \mathbf{-13.46\text{ dB}}$.
   - **Bài học thuộc lòng:** Với mảng tiếp điện đều (Uniform), tăng $N$ từ 16 lên 1000 **chỉ làm búp chính nhọn hơn**, chứ **không bao giờ ép được SLL xuống thấp hơn $-13.26\text{ dB}$**! Muốn hạ SLL sâu hơn, bắt buộc phải sang **Mục 5 (Dolph–Chebyshev)**!

---

## 4. Quét búp sóng điện tử (Beam Steering) & Cạm bẫy Grating Lobe

![Quét búp sóng điện tử và thảm họa Grating Lobe](images/fig02_quet_bup_song_va_grating_lobe.png)

### (a) Hình dung đời thường
Hãy nghĩ đến **một hàng đèn pin** hoặc **đoàn lính diễu hành bước đều**:
- Nếu tất cả bấm đèn cùng lúc (**$\alpha = 0$, đồng pha**): vệt sáng cộng dồn bắn thẳng ra phía trước vuông góc với hàng người (**Broadside**).
- Nếu người bên trái bật sớm hơn người bên phải một chút (**$\alpha < 0$**): sóng bên trái kịp chạy đi xa hơn một đoạn để "đợi" sóng bên phải, nên mặt phẳng đồng pha **bị nghiêng sang bên phải** — cả chùm sáng bẻ lái mượt mà sang phải mà không ai phải quay người!
- **Nhưng còn thảm họa GRATING LOBE là gì?** Hãy tưởng tượng các đèn pin đứng **quá xa nhau** ($d > \lambda$)! Khi đó không chỉ hướng $+30^\circ$ có các gợn sóng trùng nhau 100%, mà ở tận hướng $-19.5^\circ$ sóng đèn bên cạnh bị **trễ đúng tròn 1 bước sóng ($2\pi$ / $360^\circ$)** lại **trùng khớp hoàn hảo lần thứ hai!** Kết quả: đèn pha bắn ra **2 tia sáng mạnh y hệt nhau** về 2 hướng khác nhau! Với Radar Viettel, đó là **thảm họa sống còn**: máy bay địch ở $+30^\circ$ nhưng màn hình radar lại báo có thêm một "máy bay ma" thật 100% ở $-19.5^\circ$!

### (b) Công thức Quét búp sóng (ET3280 Ch.4 tr.32–36)
Cực đại chính xuất hiện khi $\psi = 0$. Muốn chĩa búp chính về góc $\gamma_0$ so với trục mảng:
$$\psi = kd\cos\gamma_0 + \alpha = 0 \implies \boxed{\alpha = -kd\cos\gamma_0 = -\frac{2\pi d}{\lambda}\cos\gamma_0}$$

| Kiểu phát / Quét | Góc $\gamma_0$ (đo từ trục mảng) | Góc lệch pha $\alpha$ | Ghi chú |
| :--- | :---: | :---: | :--- |
| **Broadside** (vuông góc mảng) | $\gamma_0 = 90^\circ$ | **$\alpha = 0$** | Đồng pha hoàn toàn. |
| **End-fire về $+z$ / $+x$** | $\gamma_0 = 0^\circ$ | **$\alpha = -kd$** | Bắn dọc theo chiều dương của trục mảng. |
| **End-fire về $-z$ / $-x$** | $\gamma_0 = 180^\circ$ | **$\alpha = +kd$** | Bắn dọc theo chiều âm của trục mảng. |
| **Quét góc $\theta_0$ đo từ pháp tuyến** (như 5G/Radar) | $\gamma_0 = 90^\circ - \theta_0$ | **$\alpha = -kd\sin\theta_0$** | Vì $\cos(90^\circ - \theta_0) = \sin\theta_0$! |

> **Quan sát thú vị trên Hình 2 (bên trái):**  
> Với mảng $N = 8$, $d = 0.5\lambda$, khi quét búp sóng ra xa pháp tuyến, **búp sóng chính bị nở rộng dần** (tính chính xác bằng Python):
> - $\theta_0 = 0^\circ$: $\text{HPBW} = \mathbf{12.80^\circ}$
> - $\theta_0 = +30^\circ$: $\text{HPBW} = \mathbf{14.84^\circ}$ ($\approx 12.80^\circ / \cos 30^\circ$)
> - $\theta_0 = +60^\circ$: $\text{HPBW} = \mathbf{28.84^\circ}$ (rộng hơn gấp đôi so với nhìn thẳng vì mặt mảng bị "nhìn xiên", khẩu độ chiếu giảm theo $\cos\theta_0$!).

### (c) Điều kiện vàng CHỐNG Grating Lobe (Vùng nhìn thấy Visible Region)
Khi góc thật quét khắp không gian ($\cos\gamma \in [-1, +1]$), pha tổng $\psi = kd\cos\gamma + \alpha$ sẽ quét trên đoạn:
$$\psi \in [\alpha - kd,\; \alpha + kd] \quad \text{(tổng độ rộng } 2kd \text{)}$$
Nếu đoạn này đủ dài để **chạm vào mốc $\pm 2\pi$** (hoặc $\pm 4\pi, \dots$), búp giả Grating Lobe cao bằng $0\text{ dB}$ (100% búp chính) sẽ mọc ra!
- Để **tuyệt đối không có Grating Lobe** khi quét tối đa $\pm \theta_{\max}$ quanh pháp tuyến Broadside (tức $\alpha = \pm kd\sin\theta_{\max}$):
  $$kd(1 + \sin\theta_{\max}) < 2\pi \implies \boxed{d < \frac{\lambda}{1 + \sin\theta_{\max}}}$$

| Phạm vi quét tối đa | $\sin\theta_{\max}$ | Khoảng cách giới hạn $d_{\max}$ | Thực tế kỹ sư chọn |
| :--- | :---: | :---: | :--- |
| Không quét — chỉ **Broadside** ($\theta_{\max} = 0^\circ$) | $0$ | **$d < \lambda$** | $0.5\lambda \text{ đến } 0.8\lambda$ |
| Quét **$\pm 30^\circ$** | $0.500$ | **$d < 0.667\lambda$** | $\sim 0.6\lambda$ |
| Quét **$\pm 45^\circ$** | $0.707$ | **$d < 0.586\lambda$** | $0.5\lambda \text{ đến } 0.55\lambda$ |
| Quét **$\pm 60^\circ$** (chuẩn trạm gốc 5G sector!) | $0.866$ | **$d < 0.536\lambda$** | **$d = 0.5\lambda$!** |
| Quét toàn phần / **End-fire** ($\theta_{\max} = 90^\circ$) | $1.000$ | **$d < 0.5\lambda$** | $0.25\lambda \text{ đến } 0.45\lambda$ |

> **Tại sao trên Hình 2 (bên phải) lại xuất hiện thảm họa?**  
> Với $d = 1.2\lambda$ và $\theta_0 = +30^\circ$, mốc $\psi = -2\pi$ thỏa mãn:
> $$\sin\theta_{\text{GL}} = \sin\theta_0 - \frac{\lambda}{d} = 0.5 - \frac{1}{1.2} = -0.3333 \implies \theta_{\text{GL}} = \mathbf{-19.47^\circ}$$
> Một búp giả cao đúng **0 dB** mọc lù lù ngay trước mặt ở $-19.47^\circ$! (Trong thực tế trạm gốc 5G, người ta chọn chuẩn $d = 0.5\lambda$ để quét thoải mái $\pm 60^\circ$ mà vẫn chừa biên độ an toàn.)

---

## 5. Tiếp điện không đều (Dolph–Chebyshev) & Đánh đổi SLL ↔ HPBW/Gain

![So sánh Tiếp điện đều Uniform vs Dolph-Chebyshev -30 dB cho mảng 16 phần tử](images/fig03_uniform_vs_dolph_chebyshev.png)

### (a) Hình dung đời thường
Hãy nghĩ tới **cắt mép một bức ảnh hoặc điều chỉnh âm lượng dàn hợp xướng**:
- Nếu 16 ca sĩ từ người ngoài rìa đến người ở giữa **hát to bằng hệt nhau (Uniform)**: tiếng vang ở hai cạnh sắc nhọn làm phát sinh nhiều "gợn dội thừa" ở hai bên — chính là **búp phụ SLL cao tới $-13.15\text{ dB}$**!
- Nếu nhạc trưởng bảo: **"Mấy anh đứng sát 2 rìa hát nhỏ lại thôi (29% âm lượng), còn mấy anh đứng giữa hát 100%!"** (kỹ thuật **Tapering** — giảm biên độ ở rìa): các gợn dội thừa biến mất gần hết, **ép SLL tụt sâu xuống $-30\text{ dB}$**!
- **Nhưng không có bữa trưa nào miễn phí!** Vì hai rìa hoạt động yếu đi nên "chiều dài hiệu dụng" của hàng hợp xướng bị co lại $\implies$ chùm âm chính **bị rộng ra một chút** và **độ tập trung tối đa (Gain) giảm nhẹ!**

### (b) Bản chất kỹ thuật (ET3280 Ch.4 tr.37)
Trong Slide Ch.4 tr.37 so sánh mảng tuyến tính $N = 16$, $d = 0.5\lambda$, đồng pha:
- **Tiếp điện đều (Uniform):** mọi phần tử có biên độ $A_n = 1.00$ $\implies$ đạt **độ định hướng $D_0$ cao nhất** và **HPBW hẹp nhất**, nhưng SLL bị kẹt cứng ở $\approx -13.15\text{ dB}$.
- **Tiếp điện không đều Dolph–Chebyshev** (chọn thiết kế $SLL = -30\text{ dB}$): mọi búp phụ đều **phẳng bằng nhau đúng $-30.00\text{ dB}$** (tối ưu toán học: đạt HPBW hẹp nhất có thể ứng với 1 mức SLL cho trước!).
- **Tiếp điện Nhị thức (Binomial):** biên độ theo hệ số tam giác Pascal $(1, 3, 3, 1$ hoặc $1, 4, 6, 4, 1...)$ $\implies$ khi $d \le 0.5\lambda$ **hoàn toàn KHÔNG có búp phụ**, nhưng đánh đổi rất nặng (HPBW rất rộng, Gain tụt mạnh).

**Số liệu thực chứng bằng Python trên Hình 3 ($N = 16, d = 0.5\lambda$):**

| Chỉ số | Tiếp điện đều (Uniform) | Dolph–Chebyshev ($-30\text{ dB}$) | Thay đổi (Đánh đổi!) |
| :--- | :---: | :---: | :--- |
| **Biên độ $A_n$ (rìa → giữa)** | $1.00 \rightarrow 1.00$ | $0.291 \rightarrow 1.000$ | Giảm mạnh biên độ hai rìa (**Tapering**) |
| **Mức búp phụ SLL** | **$-13.15\text{ dB}$** | **$-30.00\text{ dB}$** | **Cải thiện $-16.85\text{ dB}$!** (chống nhiễu cực tốt) |
| **Độ rộng búp chính HPBW** | **$6.36^\circ$** | **$7.98^\circ$** | **Xấu đi: rộng hơn $+25.5\%$** |
| **Hệ số định hướng $D_0$** | **$12.04\text{ dBi}$** ($16.00$) | **$11.39\text{ dBi}$** ($13.79$) | **Mất $0.65\text{ dB}$ Gain** |
| **Hiệu suất phân bố biên độ $\eta_t$** | $100\%$ | **$86.2\%$** | Hiệu suất khẩu độ giảm |

*(Công thức hiệu suất Taper: $\eta_t = \dfrac{(\sum A_n)^2}{N \sum A_n^2}$, luôn $< 100\%$ khi các phần tử không đều biên!)*

> **Câu thần chú phỏng vấn Radar Viettel:**  
> *"Không thể đồng thời vừa muốn **SLL siêu thấp**, vừa muốn **HPBW siêu hẹp**, vừa muốn **Gain tối đa** trên cùng một kích thước mảng! Muốn hạ SLL từ $-13\text{ dB}$ xuống $-30\text{ dB}$ thì bắt buộc phải **đánh đổi**: (1) **HPBW bị rộng ra** (giảm độ phân giải góc), và (2) **hiệu suất khẩu độ / Gain cực đại giảm xuống**!"*

---

## 6. Mảng phẳng 2D ($N \times M$) & 3 Kiến trúc Mảng pha 5G/Radar

![Mảng phẳng 2D 4x4 và so sánh 3 kiến trúc mảng pha Analog, Hybrid, Digital](images/fig04_mang_phang_2D_va_3_kien_truc_5G.png)

### (a) Mảng phẳng 2D ($N \times M$) — Quét cả góc phương vị lẫn góc ngẩng (Ch.4 tr.38)
- **Hình dung đời thường:** Mảng tuyến tính 1D giống **1 hàng ghế ngang**, chỉ quét được trái–phải (giống cái gạt nước ô tô). Muốn vừa quét trái–phải (**Azimuth $\phi$**) vừa quét lên–xuống (**Elevation $\theta$**) để bám theo máy bay trên trời hoặc người dùng ở tầng 20 chung cư trong mạng 5G, ta xếp cả **một ma trận $N \times M$ phần tử trên mặt phẳng $xy$**!
- **Công thức chuẩn (tách biến cực đẹp!):**
  $$AF_{2D}(\theta, \phi) = AF_x(\theta, \phi) \cdot AF_y(\theta, \phi) = \left|\frac{\sin(N\psi_x/2)}{N\sin(\psi_x/2)}\right| \cdot \left|\frac{\sin(M\psi_y/2)}{M\sin(\psi_y/2)}\right|$$
  với:
  $$\psi_x = k d_x \sin\theta\cos\phi + \alpha_x, \qquad \psi_y = k d_y \sin\theta\sin\phi + \alpha_y$$
- **Điều kiện lái búp chính về hướng cầu $(\theta_0, \phi_0)$** ($\psi_x = 0$ và $\psi_y = 0$):
  $$\boxed{\alpha_x = -k d_x \sin\theta_0\cos\phi_0, \qquad \alpha_y = -k d_y \sin\theta_0\sin\phi_0}$$
- **Mẹo vẽ/đọc bản đồ nhiệt $(u, v)$ như trên Hình 4:** Kỹ sư RF đặt $u = \sin\theta\cos\phi$ và $v = \sin\theta\sin\phi$. Toàn bộ bầu trời phía trước mặt mảng gói gọn trong **hình tròn đơn vị $u^2 + v^2 \le 1$**! Mảng $4 \times 4$ hướng về $(\theta_0 = 35^\circ, \phi_0 = 25^\circ)$ sẽ có tâm búp đỏ rực nằm đúng tại $(u_0, v_0) = (0.52, 0.24)$, tương ứng $\alpha_x = -93.57^\circ$ và $\alpha_y = -43.63^\circ$ (bất đối xứng rõ ràng để thấy ngay vai trò độc lập của $\alpha_x$ và $\alpha_y$)!

### (b) So sánh 3 Kiến trúc Mảng pha (Phased Array) — Chuẩn Ch.4 tr.39–42

| Tiêu chí | 1. Analog Phased Array (Tương tự) | 2. Hybrid Phased Array (Lai ghép) | 3. Digital Phased Array (Số hoàn toàn) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc chuỗi RF** | Chỉ **1 RF Chain** (ADC/DAC + Mixer), chia ra $N$ bộ dịch pha tương tự (`Phase Shifter`) | **$K$ RF Chains** ($K \ll N$), mỗi chuỗi điều khiển 1 mạng con bộ dịch pha tương tự | **$N$ RF Chains** (mỗi phần tử anten có riêng 1 bộ ADC/DAC + PA/LNA!) |
| **Số búp sóng đồng thời** | Chỉ **1 búp sóng** tại 1 thời điểm | **Đa búp** (tối đa $\approx K$ luồng MIMO độc lập) | **Rất nhiều búp độc lập**, đặt NULL cực chuẩn |
| **Giá thành & Công suất tiêu thụ** | **Rẻ nhất**, ít tốn điện, gọn nhẹ | **Cân bằng vàng!** Chi phí & công suất vừa phải | **Cực đắt**, rất tốn điện và tỏa nhiệt khủng khiếp |
| **Độ phức tạp thuật toán** | Đơn giản nhất | Phức tạp hơn (Hybrid Precoding) | Rất linh hoạt (xử lý 100% ở DSP/FPGA) |
| **Ứng dụng thực tế** | Radar quét cơ bản, vệ tinh nhỏ, truyền dẫn Backhaul PtP | **Trạm gốc 5G mmWave (26–28 GHz)** có 64–256 phần tử! | **Radar AESA quân sự cao cấp**, trạm **5G Sub-6 GHz** (n78 3.5 GHz) |

> **Tại sao trạm 5G mmWave (28 GHz) lại mê Hybrid hơn Full-Digital?**  
> Ở tần số **28 GHz**, bước sóng siêu nhỏ ($\lambda \approx 10.7\text{ mm} \implies d \approx 5.36\text{ mm}$), và suy hao đường truyền rất lớn nên trạm gốc phải ghép tới **64–256 phần tử anten**! Nếu lắp Full-Digital (mỗi anten 1 bộ ADC/DAC siêu tốc chạy băng thông vài trăm MHz đến 1 GHz): (1) **chi phí chip đội lên phi mã**, (2) **ngốn điện và nóng rực** ngay trong diện tích chật hẹp chỉ vài milimét giữa các phần tử! **Hybrid Phased Array** cho phép giữ 256 phần tử để tăng Gain mạnh (Analog Beamforming), nhưng chỉ cần vài đến vài chục RF Chains ($K \ll N$) để vẫn phục vụ đa người dùng (MU-MIMO) mượt mà!

---

## 7. Ba ví dụ mẫu giải chi tiết từng bước (Kiểm chứng 100% bằng Python)

### Ví dụ 1 (Siêu dễ): Nhân đồ thị 2 dipole $\lambda/2$ Broadside
**Đề bài:** Hai dipole nửa bước sóng đặt dọc trục $z$ (song song nhau), cách nhau $d = \lambda/2$, cấp dòng đồng biên và đồng pha ($\alpha = 0$). Hãy tìm hướng bức xạ cực đại, hướng điểm mù (NULL), và giải thích sự thay đổi độ rộng búp chính HPBW khi ghép thành mảng (đối chiếu Hình 1).

**Lời giải từng bước:**
- **Bước 1 — Đồ thị 1 phần tử (dipole $\lambda/2$ dọc $z$):**
  $$|E_{\text{pt}}(\theta)| = \left|\frac{\cos\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}\right| \implies \text{MAX tại } \theta = 90^\circ, 270^\circ;\quad \text{NULL tại } \theta = 0^\circ, 180^\circ.$$
  Tính số bằng Python: $\text{HPBW}_{\text{pt}} = \mathbf{78.1^\circ}$.
- **Bước 2 — Hệ số mảng $AF$ ($N=2$, $d=\lambda/2$, $\alpha=0$, dọc trục $z$):**
  $$\psi = kd\cos\theta + 0 = \frac{2\pi}{\lambda}\cdot\frac{\lambda}{2}\cos\theta = \pi\cos\theta$$
  $$|f(\theta)| = \left|\cos\!\left(\frac{\psi}{2}\right)\right| = \left|\cos\!\left(\frac{\pi}{2}\cos\theta\right)\right|$$
  - MAX khi $\psi = 0 \implies \cos\theta = 0 \implies \theta = \mathbf{90^\circ, 270^\circ}$.
  - NULL khi $\psi = \pm\pi \implies \cos\theta = \pm 1 \implies \theta = \mathbf{0^\circ, 180^\circ}$.
  - Tính số: $\text{HPBW}_{AF} = \mathbf{60.0^\circ}$.
- **Bước 3 — Nhân đồ thị:**
  $$|E_{\text{tổng}}(\theta)| = |E_{\text{pt}}(\theta)| \times |f(\theta)|$$
  Vì cả hai đều MAX tại $90^\circ, 270^\circ$ và NULL tại $0^\circ, 180^\circ$, kết quả giữ nguyên hướng cực đại nhưng **búp sóng bị ép hẹp xuống $\text{HPBW}_{\text{tổng}} = \mathbf{47.8^\circ}$** (giảm gần $39\%$ so với 1 dipole đơn lẻ!).

---

### Ví dụ 2 (Trung bình — Bám sát Bản viết tay tr.8!): Mảng $N = 4$ ngược pha, $d = \lambda/2$
**Đề bài:** Cho mảng tuyến tính đều gồm **$N = 4$ phần tử** đẳng hướng đặt dọc trục $z$, khoảng cách $d = \lambda/2$, đồng biên và **ngược pha liên tiếp ($\alpha = \pi = 180^\circ$)**.  
(a) Viết biểu thức $\psi(\theta)$ và $|f(\theta)|$.  
(b) Tìm tất cả hướng bức xạ cực đại chính, các hướng NULL, và vị trí/độ cao các búp sóng phụ trong $0^\circ \le \theta \le 180^\circ$.  
(c) So sánh nhanh với trường hợp $N = 5$ (trong Bản viết tay tr.8).

**Lời giải từng bước:**
- **Bước 1 — Biểu thức $\psi(\theta)$ và $|f(\theta)|$:**
  - Chú ý bẫy đơn vị: $\alpha = 180^\circ = \pi\text{ rad}$, $kd = \frac{2\pi}{\lambda}\cdot\frac{\lambda}{2} = \pi\text{ rad}$.
  $$\psi(\theta) = \pi\cos\theta + \pi = \pi(1 + \cos\theta)$$
  $$|f(\psi)| = \frac{1}{4}\left|\frac{\sin(4\psi/2)}{\sin(\psi/2)}\right| = \frac{1}{4}\left|\frac{\sin(2\psi)}{\sin(\psi/2)}\right|$$
  *(Khớp 100% với biểu thức $F_K(\theta,\varphi) = \frac{1}{4}\left|\frac{\sin 2\alpha}{\sin(\alpha/2)}\right|$ trong Bản viết tay tr.8!)*
- **Bước 2 — Vùng nhìn thấy của $\psi$ khi $\theta \in [0^\circ, 180^\circ]$ ($\cos\theta \in [-1, +1]$):**
  $$\psi \in [0,\; 2\pi]$$
  - **Cực đại chính ($|f| = 1$):** xảy ra tại **$\psi = 0$** và **$\psi = 2\pi$**!
    - $\psi = 0 \implies \cos\theta = -1 \implies \mathbf{\theta = 180^\circ}$ (`-z`).
    - $\psi = 2\pi \implies \cos\theta = +1 \implies \mathbf{\theta = 0^\circ}$ (`+z`).
    - *(Giải thích bản chất: Vì $d = \lambda/2$ chạm đúng biên Grating Lobe của mảng End-fire, nên xuất hiện đồng thời **2 búp chính ngược chiều nhau dọc trục $z$**!)*
  - **Các điểm mù NULL ($\sin 2\psi = 0$, $\sin(\psi/2) \ne 0$):**
    - $\psi = \pi/2 \implies \cos\theta = -0.5 \implies \mathbf{\theta = 120^\circ}$.
    - $\psi = \pi \implies \cos\theta = 0 \implies \mathbf{\theta = 90^\circ}$.
    - $\psi = 3\pi/2 \implies \cos\theta = +0.5 \implies \mathbf{\theta = 60^\circ}$.
- **Bước 3 — Đếm và tính chính xác các búp phụ (trong $[0, 2\pi]$):**
  - Theo quy tắc $N-2$: với $N = 4$, có **$4 - 2 = 2$ búp phụ** nằm trong $(\pi/2, \pi)$ và $(\pi, 3\pi/2)$.
  - Kiểm chứng Python (chính xác 4 chữ số):
    - Búp phụ 1: $\psi = 131.81^\circ \implies \cos\theta = -0.2677 \implies \mathbf{\theta = 105.53^\circ}$, độ cao $|f| = \mathbf{0.2722}$ (**$-11.30\text{ dB}$**).
    - Búp phụ 2: $\psi = 228.19^\circ \implies \cos\theta = +0.2677 \implies \mathbf{\theta = 74.47^\circ}$, độ cao $|f| = \mathbf{0.2722}$ (**$-11.30\text{ dB}$**).
  - *(Nhắc nhở: Khi vẽ cả 2 nửa mặt phẳng polar $0^\circ \dots 360^\circ$, do đối xứng quanh trục $z$ ta thấy **2 cánh búp chính lớn ở $0^\circ, 180^\circ$ và 4 cánh búp phụ nhỏ ở $\pm 74.5^\circ, \pm 105.5^\circ$** — giống y hệt hình vẽ tay trong vở!)*
- **Mở rộng nhanh cho $N = 5$ (Bản viết tay tr.8):** trong chu kỳ $[0, 2\pi]$ có **1 búp chính** (chia 2 nửa ở $\psi=0, 2\pi$) và **$5-2 = 3$ búp phụ**; kiểm chứng Python cho 2 búp phụ đầu tiên đạt $|f| = \mathbf{0.2500}$ (**$-12.04\text{ dB}$**) và búp phụ ở giữa ($\psi = 180^\circ$) đạt $|f| = 1/5 = \mathbf{0.2000}$ (**$-13.98\text{ dB}$**). Nhìn vào chuỗi số: $N=4 \rightarrow -11.30\text{ dB}$, $N=5 \rightarrow -12.04\text{ dB}$, $N=16 \rightarrow -13.15\text{ dB}$, $N\to\infty \rightarrow -13.26\text{ dB}$!

---

### Ví dụ 3 (Thực chiến 5G mmWave 28 GHz — Chuẩn phỏng vấn Viettel): Quét búp sóng, Grating Lobe & Mảng phẳng 2D
**Đề bài:** Một trạm gốc **5G mmWave hoạt động tại $f = 28\text{ GHz}$**, sử dụng mảng tuyến tính các phần tử patch đặt dọc trục $x$ cách nhau $d = 5.36\text{ mm}$.  
(a) Tính bước sóng $\lambda$ (mm) và tỉ số $d/\lambda$.  
(b) Tính góc lệch pha $\alpha$ (độ và radian) cần cấp để quét búp sóng chính từ pháp tuyến ($+z$) nghiêng sang **$\theta_0 = +30^\circ$** và **$\theta_0 = +60^\circ$**.  
(c) Nếu trạm cần quét phủ vùng sector **$\pm 60^\circ$** mà **tuyệt đối không dính Grating Lobe**, khoảng cách $d_{\max}$ là bao nhiêu mm? Thiết kế $d = 5.36\text{ mm}$ có an toàn không?  
(d) Mở rộng thành mảng phẳng $4 \times 4$ (trong mặt phẳng $xy$, $d_x = d_y = 0.5\lambda$). Tính $(\alpha_x, \alpha_y)$ để bắn búp sóng tới hướng cầu $(\theta_0 = 20^\circ,\; \phi_0 = 60^\circ)$.

**Lời giải từng bước:**
- **Bước 1 — Đổi đơn vị cẩn thận (bẫy chết người hay gặp nhất!):**
  - $f = 28\text{ GHz} = 28 \times 10^9\text{ Hz}$, $c = 3 \times 10^8\text{ m/s}$.
  $$\lambda = \frac{c}{f} = \frac{3 \times 10^8}{28 \times 10^9} = 0.010714\text{ m} = \mathbf{10.714\text{ mm}}$$
  $$\frac{d}{\lambda} = \frac{5.36}{10.7143} = \mathbf{0.5003} \approx \mathbf{0.5}$$
  *(Mẹo nhớ kỹ sư RF: luôn đưa $d$ và $\lambda$ về **cùng đơn vị mm** trước khi chia!)*
- **Bước 2 — Tính góc lệch pha quét búp sóng (mảng dọc trục $x$, góc $\theta_0$ đo từ pháp tuyến $+z$):**
  $$\alpha = -kd\sin\theta_0 = -2\pi\left(\frac{d}{\lambda}\right)\sin\theta_0$$
  - Tại $\theta_0 = +30^\circ$ ($\sin 30^\circ = 0.5$):
    $$\alpha = -2\pi(0.5003)(0.5) = \mathbf{-1.5716\text{ rad}} = \mathbf{-90.05^\circ} \quad (\approx -90^\circ)$$
  - Tại $\theta_0 = +60^\circ$ ($\sin 60^\circ = 0.8660$):
    $$\alpha = -2\pi(0.5003)(0.8660) = \mathbf{-2.7222\text{ rad}} = \mathbf{-155.97^\circ}$$
- **Bước 3 — Kiểm tra giới hạn Grating Lobe cho góc quét $\theta_{\max} = 60^\circ$:**
  $$d_{\max} = \frac{\lambda}{1 + \sin 60^\circ} = \frac{10.7143}{1 + 0.8660} = \mathbf{5.742\text{ mm}} \quad (0.5359\lambda)$$
  So sánh: $d = 5.36\text{ mm} < d_{\max} = 5.742\text{ mm} \implies$ **HOÀN TOÀN AN TOÀN**, không có Grating Lobe trên toàn vùng quét $\pm 60^\circ$!
- **Bước 4 — Tính lệch pha cho mảng phẳng 2D $4 \times 4$ tại $(\theta_0 = 20^\circ,\; \phi_0 = 60^\circ)$, $d_x = d_y = 0.5\lambda$:**
  *(Chú ý: $2\pi(d/\lambda) = 2\pi(0.5) = \pi\text{ rad} = 180^\circ$!)*
  - $\sin 20^\circ = 0.34202,\quad \cos 60^\circ = 0.50000,\quad \sin 60^\circ = 0.86603$.
  $$\alpha_x = -180^\circ \cdot \sin 20^\circ \cdot \cos 60^\circ = -180^\circ \times 0.34202 \times 0.5 = \mathbf{-30.78^\circ} \;(-0.5372\text{ rad})$$
  $$\alpha_y = -180^\circ \cdot \sin 20^\circ \cdot \sin 60^\circ = -180^\circ \times 0.34202 \times 0.86603 = \mathbf{-53.32^\circ} \;(-0.9305\text{ rad})$$

---

## 8. Bảng tra nhanh công thức, bẫy ký hiệu & mẹo phỏng vấn Viettel

### Bảng công thức cốt lõi phải thuộc lòng
| Chủ đề | Công thức vàng | Lưu ý sống còn |
| :--- | :--- | :--- |
| Nhân đồ thị | $E_{\text{tổng}} = E_{\text{pt}} \times AF$ | Chỉ dùng cho các phần tử giống nhau, cùng hướng, trường xa. |
| ULA chuẩn hóa | $\|f(\psi)\| = \frac{1}{N}\left\|\frac{\sin(N\psi/2)}{\sin(\psi/2)}\right\|$ | Kiểm tra đúng trục $x/y/z$ để chọn $\cos\gamma$! |
| Đếm búp sóng ($1$ chu kỳ $2\pi$) | $1$ chính ($\frac{4\pi}{N}$) + $(N-2)$ phụ ($\frac{2\pi}{N}$) | Mảng đều $N$ lớn luôn có $SLL \to \mathbf{-13.26\text{ dB}}$. |
| Quét búp sóng | $\alpha = -kd\cos\gamma_0 = -kd\sin\theta_0$ | $\gamma_0$ đo từ **trục mảng**; $\theta_0$ đo từ **pháp tuyến**. |
| Chống Grating Lobe | $d < \dfrac{\lambda}{1 + \sin\theta_{\max}}$ | Quét $\pm 60^\circ \implies d < 0.536\lambda$ (thực tế chọn $0.5\lambda$). |
| Mảng phẳng 2D | $AF_{2D} = AF_x \cdot AF_y$ | $\alpha_x = -kd_x\sin\theta_0\cos\phi_0$, $\alpha_y = -kd_y\sin\theta_0\sin\phi_0$. |

### 4 "Cạm bẫy tử thần" hay làm mất điểm nhất
1. **Nhầm $\theta_0$ (đo từ pháp tuyến Broadside) với $\gamma_0$ (đo từ trục mảng)!** Khi đề bảo *"mảng đặt dọc trục $z$, lái búp sóng lên hướng $\theta_0 = 60^\circ$"*, $\theta$ **đã là góc so với trục $z$**, nên dùng **$\cos 60^\circ = 0.5$**! Còn khi đề bảo *"góc quét $30^\circ$ so với pháp tuyến"*, dùng **$\sin 30^\circ = 0.5$**! Hãy luôn vẽ 1 trục nhỏ ra giấy trước khi bấm máy!
2. **Nhầm độ và radian khi bấm máy tính:** luôn nhớ $kd = 2\pi(d/\lambda)$ có đơn vị **radian**; muốn đổi ra **độ** thì thay $2\pi \rightarrow 360^\circ$ (ví dụ $d = 0.5\lambda \implies kd = 180^\circ$).
3. **Nhầm lẫn đơn vị $d$ (mm) và $\lambda$ (m):** tại $10\text{ GHz}$, $\lambda = 30\text{ mm}$ (không phải $3\text{ mm}$!). Luôn kiểm tra bằng quy tắc nhanh: $\lambda_{\text{mm}} = 300 / f_{\text{GHz}}$.
4. **Nghĩ rằng tăng $N$ sẽ làm búp phụ SLL giảm về $-30\text{ dB}$:** Sai hoàn toàn! Với mảng đều (Uniform), SLL luôn chặn dưới ở khoảng **$-13.26\text{ dB}$**. Muốn ép SLL xuống $-30\text{ dB}$, bắt buộc phải **giảm biên độ rìa (Tapering / Dolph–Chebyshev)** và chấp nhận mất chút Gain & búp chính rộng hơn!

> **Sẵn sàng kiểm tra năng lực?** Hãy mở file [Bai_06_DeKiemTra.md](Bai_06_DeKiemTra.md) và tự giải trọn vẹn 5 câu (thang 10 điểm) — tuyệt đối tự bấm máy, không mở lại lời giải ví dụ trong khi làm!

---

## 9. 🩹 Góc Gỡ Rối & 3 Vũ Khí Mảng Pha Thực Chiến Viettel (Giải góc GL, Scan Loss, Beam Squint & TTD)

> **Bổ sung sau Vòng 1 (8.50 / 10.0 — Chưa Pass chuẩn Kỹ sư 5G/Radar Viettel 20 triệu):**  
> Bạn đã nắm rất chắc nền tảng nhân đồ thị, quét búp sóng, công thức cấm Grating Lobe và kiến trúc mảng pha. Phần dưới đây **băm nhỏ 3 lỗ hổng thực chiến** để bạn bứt thẳng lên **10/10** khi thiết kế và phỏng vấn Radar/5G ngoài đời thực!

![Gỡ rối thực chiến mảng pha Viettel: Scan Loss, Beam Squint vs TTD và Giải góc Grating Lobe](./images/fix06_scan_loss_beam_squint_va_giai_GL.png)

### 9.1. Gỡ rối Lỗ hổng 1 — Giải chính xác góc mọc Grating Lobe $\theta_{GL}$ & Hiện tượng Scan Loss ($\cos\theta_0$)

#### (a) Hình dung 3 giây (tại sao lại tụt Gain và nở búp khi quét góc lớn?)
Hãy giơ một **tờ giấy A4** trước ánh đèn pin:
- Chiếu **thẳng vuông góc ($\theta_0 = 0^\circ$)**: tờ giấy hứng trọn cả bề rộng **$L$**!
- Nghiêng tờ giấy đi góc **$\theta_0 = 60^\circ$**: nhìn từ phía đèn pin, tờ giấy bị **ép hẹp lại chỉ còn một nửa ($L\cos 60^\circ = 0.5L$)**!
- Mảng anten y hệt vậy! Khi quét xiên góc $\theta_0$, **khẩu độ chiếu (Projected Aperture)** chỉ còn **$L_{\text{proj}} = L\cos\theta_0$** $\implies$:
  - **Độ rộng búp sóng bị nở ra:** $HPBW(\theta_0) \approx \dfrac{HPBW_0}{\cos\theta_0}$ (tại $60^\circ$: búp rộng gấp **đôi**!).
  - **Độ lợi mảng sụt theo $\cos\theta_0$ (Scan Loss lý tưởng):** $\text{Scan Loss (dB)} = 10\log_{10}(\cos\theta_0)$ (tại $30^\circ$: $-0.62\text{ dB}$; tại $45^\circ$: $-1.51\text{ dB}$; tại $60^\circ$: **$-3.01\text{ dB}$**, tức mất một nửa công suất!).
  - *Ngoài thực tế, ở $\theta_0 = 60^\circ$ Gain còn tụt **mạnh hơn $-3\text{ dB}$** vì phải nhân thêm suy giảm đồ thị phần tử $E_{\text{pt}}(\theta)$ (ví dụ patch anten giảm gain khi nhìn xiên) và hiện tượng hỗ cảm (Active S-parameter bị xấu đi khi quét góc lớn khiến phản xạ quay về máy phát)!*

#### (b) Băm nhỏ 3 bước giải chính xác góc mọc Grating Lobe ($\theta_{GL}$)
Không chỉ trả lời "có dính hay không", kỹ sư Radar bắt buộc tìm ra **búp giả mọc ở đúng góc nào**:
- **Bước 1:** Cực đại giả xuất hiện khi $\psi = 2m\pi$ ($m = \pm 1, \pm 2, \dots$), dẫn tới phương trình vàng:
  $$\sin\theta_{GL} = \sin\theta_0 + m\frac{\lambda}{d}$$
- **Bước 2:** Thay lần lượt **$m = -1$** và **$m = +1$** (mẹo: khi $\theta_0 > 0$ thì kiểm tra **$m = -1$** trước; khi $\theta_0 < 0$ kiểm tra **$m = +1$** trước!).
- **Bước 3:** Búp giả **CHỈ tồn tại thật ngoài không gian** nếu **$|\sin\theta_{GL}| \le 1$**. Nếu $|\sin\theta_{GL}| > 1$, nó rơi vào vùng ảo (không xuất hiện). Nếu $|\sin\theta_{GL}| \le 1$, bấm **$\theta_{GL} = \arcsin(\sin\theta_{GL})$** để đọc góc mọc chính xác!

---

### 9.2. Gỡ rối Lỗ hổng 2 — Lệch búp theo tần số (**Beam Squint**) & Giải pháp **True Time Delay (TTD)**

#### (a) Hình dung đời thường ("cú lừa" của bộ dịch pha cố định!)
Tưởng tượng bạn ra lệnh cho 2 người chạy đua:
- **Kiểu Phase Shifter (chỉ chỉnh *pha* $\alpha$ cố định ở tần số tâm $f_0$):** bạn bảo *"hai anh đứng lệch nhau đúng nửa bước chạy nhé!"*. Với người chạy tốc độ chuẩn ($f_0 = 10\text{ GHz}$), mọi thứ hoàn hảo. Nhưng với tín hiệu băng rộng có thành phần chạy **nhanh hơn ($11\text{ GHz}$, bước sóng ngắn hơn)** hoặc **chậm hơn ($9\text{ GHz}$, bước sóng dài hơn)**, cùng một góc pha $\alpha$ cố định sẽ tương ứng với **góc bẻ lái khác nhau** $\implies$ chùm sóng bị **xòe quạt / trượt lệch theo tần số (Beam Squint)**! Radar băng rộng nhắm vào máy bay ở $40^\circ$ nhưng nửa dải tần lại bắn lệch sang $35.8^\circ$ và $45.6^\circ$!
- **Kiểu True Time Delay — TTD (chỉnh *độ trễ thời gian thật* $\Delta\tau$):** giống như lắp **sợi cáp có chiều dài thật** làm sóng đi chậm đúng **bao nhiêu picosecond (ps)**! Dù tần số $f = 9, 10$ hay $11\text{ GHz}$ chạy qua, độ trễ thời gian vẫn là $\Delta\tau$ nên góc pha $\alpha(f) = -2\pi f\Delta\tau$ **tự động co giãn đúng tỷ lệ với $f$** $\implies$ **MỌI tần số đều khóa cứng tại đúng $40.0^\circ$!** (Xem ngay Hình `fix06` Panel 2A vs 2B!)

#### (b) Bộ 2 công thức vàng (bắt buộc nhớ khi phỏng vấn Radar băng rộng)
1. **Góc búp sóng trượt theo tần số khi dùng Phase Shifter cố định pha $\alpha = -kd_0\sin\theta_0$:**
   $$\boxed{\sin\theta(f) = \frac{f_0}{f}\sin\theta_0}$$
   - Tần số **thấp hơn** $f_0$ ($f < f_0$) $\implies$ búp sóng **trượt ra xa pháp tuyến hơn** ($\theta > \theta_0$).
   - Tần số **cao hơn** $f_0$ ($f > f_0$) $\implies$ búp sóng **kéo gần về pháp tuyến hơn** ($\theta < \theta_0$).
   - *(Giới hạn áp dụng: chỉ xảy ra nếu $\left|\frac{f_0}{f}\sin\theta_0\right| \le 1$; ở băng hẹp $B/f_0 < 1\text{–}2\%$ thường bỏ qua được, nhưng ở Radar băng rộng $B/f_0 \ge 10\text{–}20\%$ bắt buộc phải kiểm tra!)*
2. **Độ trễ thời gian của mạch True Time Delay (TTD) triệt tiêu hoàn toàn Beam Squint:**
   $$\boxed{\Delta\tau = \frac{d\sin\theta_0}{c} \quad (\text{s, thường đổi sang ps: } \times 10^{12})} \qquad \Longrightarrow \qquad \alpha(f) = -2\pi f\Delta\tau$$

---

### 9.3. Gỡ rối Lỗ hổng 3 — Công thức nhẩm nhanh HPBW, Gain mảng & Bộ dịch pha số $b$-bit

Bộ 3 "phím tắt" kỹ sư RF/5G Viettel dùng hàng ngày trong họp thiết kế (không cần mở HFSS vẫn ước lượng chuẩn trong 10 giây!):

| Phím tắt kỹ sư | Công thức nhẩm nhanh | Giải thích ký hiệu & Đơn vị |
| :--- | :---: | :--- |
| **Độ rộng búp Broadside** | $HPBW_0 \approx \dfrac{50.8^\circ}{N \cdot (d/\lambda)}$ | Khi **$d = 0.5\lambda$**, rút gọn cực đẹp: **$HPBW_0 \approx \dfrac{101.6^\circ}{N}$**! *(Kiểm chứng Hình 3: $N=16 \implies 101.6/16 = 6.35^\circ$, thực tế $6.36^\circ$!)* |
| **Độ lợi thực tế cả mảng** | $G_{\text{array}}(\text{dBi}) \approx G_e + 10\log_{10}(N_{\text{tổng}}) - \text{Loss}_{\text{feed}}$ | $G_e$: Gain 1 phần tử (dBi); $N_{\text{tổng}} = N \times M$ là tổng số phần tử; $\text{Loss}_{\text{feed}}$: tổng suy hao mạng chia CS + dịch pha + dây (dB). *(Mảng đều, bỏ qua méo hỗ cảm.)* |
| **Độ phân giải dịch pha số $b$-bit** | $\Delta\alpha = \dfrac{360^\circ}{2^b}$ | $b$ là số bit điều khiển (`3-bit → 45°`, `4-bit → 22.5°`, `6-bit → 5.625°`). Số bit càng cao $\implies$ bước pha càng mịn, ít sai số lượng tử hóa (Quantization Sidelobes) nhưng IC càng đắt! |

---

### 9.4. Hai ví dụ mẫu mới gỡ rối từng bước (Kiểm chứng 100% bằng Python)

#### Ví dụ 4 (Giải góc Grating Lobe & Scan Loss):
**Đề bài:** Một mảng tuyến tính đều $N = 10$ phần tử đẳng hướng đặt với khoảng cách **$d = 0.9\lambda$**, đang quét búp chính tới góc **$\theta_0 = +25^\circ$** (đo từ pháp tuyến Broadside).  
(a) Kiểm tra mảng có dính Grating Lobe không và tìm chính xác góc $\theta_{GL}$ (nếu có).  
(b) Ước lượng $HPBW_0$ ở Broadside, $HPBW$ sau khi quét tới $25^\circ$, và mức suy hao **Scan Loss** lý tưởng (dB).

**Lời giải từng bước:**
- **(a) Giải góc Grating Lobe:**
  - $\sin\theta_0 = \sin 25^\circ = 0.4226$, và $\lambda/d = 1/0.9 = 1.1111$.
  - Thử **$m = -1$**: $\sin\theta_{GL} = 0.4226 - 1.1111 = \mathbf{-0.6885}$. Vì $|-0.6885| \le 1 \implies$ **CÓ Grating Lobe!**
    $$\theta_{GL} = \arcsin(-0.6885) = \mathbf{-43.51^\circ}$$
  - Thử **$m = +1$**: $\sin\theta_{GL} = 0.4226 + 1.1111 = +1.5337 > 1 \implies$ rơi ngoài vùng nhìn thấy (không tồn tại).
- **(b) Nhẩm nhanh HPBW & Scan Loss:**
  - Ở Broadside: $HPBW_0 \approx \dfrac{50.8^\circ}{10 \times 0.9} = \mathbf{5.64^\circ}$.
  - Khi quét tới $25^\circ$ ($\cos 25^\circ = 0.9063$): $HPBW(25^\circ) \approx \dfrac{5.64^\circ}{0.9063} = \mathbf{6.23^\circ}$.
  - Scan Loss lý tưởng: $10\log_{10}(\cos 25^\circ) = 10\log_{10}(0.9063) = \mathbf{-0.43\text{ dB}}$.

#### Ví dụ 5 (Beam Squint & TTD băng Ku + Nhẩm nhanh mảng phẳng 4×8):
**Đề bài:** Một Radar băng Ku có tần tâm **$f_0 = 15\text{ GHz}$**, băng thông $3\text{ GHz}$ ($13.5\text{–}16.5\text{ GHz}$), khoảng cách phần tử $d = 10\text{ mm}$ ($0.5\lambda_0$), quét búp chính tới **$\theta_0 = 45^\circ$**.  
(a) Nếu dùng Phase Shifter cố định ở $15\text{ GHz}$, búp sóng bị trượt tới đâu ở $13.5\text{ GHz}$ và $16.5\text{ GHz}$?  
(b) Tính độ trễ **TTD $\Delta\tau$ (ps)** giữa 2 phần tử liền kề để triệt tiêu hoàn toàn Beam Squint.  
(c) Nếu mở rộng thành mảng phẳng **$4 \times 8$** (32 phần tử, $G_e = 7.0\text{ dBi}$, $\text{Loss}_{\text{feed}} = 2.0\text{ dB}$, bộ dịch pha **6-bit**), hãy nhẩm nhanh $G_{\text{array}}$, $HPBW_x$, $HPBW_y$ ở Broadside và bước pha $\Delta\alpha$.

**Lời giải từng bước:**
- **(a) Beam Squint:** kiểm tra $\lambda_0 = \frac{3\times 10^8}{15\times 10^9} = 20.0\text{ mm} \implies d = 0.5\lambda_0$; $\sin 45^\circ = 0.7071$.
  - Tại **$f = 13.5\text{ GHz}$**: $\sin\theta = \frac{15}{13.5}\times 0.7071 = 0.7857 \implies \theta = \mathbf{51.78^\circ}$ (trượt xa hơn **$+6.78^\circ$**!).
  - Tại **$f = 16.5\text{ GHz}$**: $\sin\theta = \frac{15}{16.5}\times 0.7071 = 0.6428 \implies \theta = \mathbf{40.00^\circ}$ (kéo gần hơn **$-5.00^\circ$**!).
  - Tổng dải trượt búp ngang băng $3\text{ GHz}$ là **$11.78^\circ$**!
- **(b) True Time Delay (TTD):**
  $$\Delta\tau = \frac{d\sin 45^\circ}{c} = \frac{0.010 \times 0.7071}{3\times 10^8} = 2.357\times 10^{-11}\text{ s} = \mathbf{23.57\text{ ps}}$$
- **(c) Nhẩm nhanh mảng phẳng $4 \times 8$ ($N_{\text{tổng}} = 32$) & Bộ dịch pha 6-bit:**
  - $10\log_{10}(32) = \mathbf{15.05\text{ dB}} \implies G_{\text{array}} \approx 7.0 + 15.05 - 2.0 = \mathbf{20.05\text{ dBi}}$.
  - $HPBW_x \approx \dfrac{101.6^\circ}{4} = \mathbf{25.40^\circ}$ (cạnh ngắn hơn $\Rightarrow$ búp rộng hơn!); $HPBW_y \approx \dfrac{101.6^\circ}{8} = \mathbf{12.70^\circ}$ (cạnh dài hơn $\Rightarrow$ búp hẹp hơn!).
  - Bộ dịch pha **6-bit**: $\Delta\alpha = \dfrac{360^\circ}{2^6} = \dfrac{360^\circ}{64} = \mathbf{5.625^\circ}$.

> **Thử sức phục thù lên 10/10?** Mở ngay [Bai_06_DeKiemTra_Vong2.md](Bai_06_DeKiemTra_Vong2.md) và tự giải trọn vẹn 4 câu thực chiến!
