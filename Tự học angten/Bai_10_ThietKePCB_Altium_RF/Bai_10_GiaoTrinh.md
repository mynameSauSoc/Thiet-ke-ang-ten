# BÀI 10: THIẾT KẾ MẠCH PCB ĂNG-TEN THỰC TẾ TRÊN ALTIUM DESIGNER
### *(HFSS → DXF 1:1 → CPWG 50 Ω → SMA Cạnh Mạch & GND Cutout → Via Stitching → Mạng Π 0402 → Panel 100×100 mm Tối Ưu Ngân Sách 1 Triệu VNĐ)*

> **Mục tiêu sau bài học:** Bạn sẽ làm chủ trọn bộ quy trình chuyển một mẫu ăng-ten đang "sống đẹp" trong phần mềm mô phỏng **HFSS** sang file mạch in **PCB thật** trên **Altium Designer 26** với sai số bản vẽ `< 0.05 mm`, tránh sạch 4 cái bẫy RF kinh điển mà sinh viên rất hay dính, và biết cách ghép thông minh **3 ăng-ten thật + 1 đường chuẩn hiệu chuẩn** lên duy nhất 1 tấm **Panel 100×100 mm** gọn trong **1 triệu VNĐ**!

---

## MỤC LỤC BÀI HỌC
1. [Quy trình 7 bước chuyển đổi HFSS → Altium Designer (Không sai lệch 0.05 mm)](#1-quy-trình-7-bước-chuyển-đổi-hfss--altium-designer-không-sai-lệch-005-mm)
2. [Đường truyền 50 Ω thực tế: Microstrip vs CPWG & Quy tắc bẻ góc RF](#2-đường-truyền-50-ω-thực-tế-microstrip-vs-cpwg--quy-tắc-bẻ-góc-rf)
3. [4 chi tiết "vàng ròng" phân biệt Kỹ sư RF 20 triệu & Sinh viên mới học](#3-4-chi-tiết-vàng-ròng-phân-biệt-kỹ-sư-rf-20-triệu--sinh-viên-mới-học)
4. [Thiết kế Panel 100×100 mm tối ưu ngân sách 1 triệu VNĐ (Áp dụng ngay!)](#4-thiết-kế-panel-100100-mm-tối-ưu-ngân-sách-1-triệu-vnđ-áp-dụng-ngay)
5. [Ba ví dụ tính toán & kiểm tra DFM từng bước (Từ dễ → Thực chiến)](#5-ba-ví-dụ-tính-toán--kiểm-tra-dfm-từng-bước-từ-dễ--thực-chiến)
6. [Checklist 10 điểm trước khi nhấn nút đặt gia công PCB](#6-checklist-10-điểm-trước-khi-nhấn-nút-đặt-gia-công-pcb)
7. [Tổng kết nhanh & Cầu nối sang bài kiểm tra](#7-tổng-kết-nhanh--cầu-nối-sang-bài-kiểm-tra)

---

## 1. Quy trình 7 bước chuyển đổi HFSS → Altium Designer (Không sai lệch 0.05 mm)

![Quy trình 7 bước chuyển đổi HFSS sang Altium Designer và 3 lỗi chết người DXF](images/fig01_quy_trinh_7_buoc_HFSS_sang_Altium.png)

### 1.1. Hình dung đời thường
Hãy tưởng tượng bạn là **kiến trúc sư** đã dựng xong mô hình 3D ngôi nhà (trên **HFSS**). Giờ bạn phải giao **bản vẽ mặt bằng 2D chuẩn từng milimet** cho **đội thợ xây mạch in** (tức **Altium Designer → Xưởng PCB**):
- Nếu bạn vẽ tay lại bằng mắt trên Altium thay vì xuất thẳng bản vẽ **DXF 1:1**, chắc chắn lệch góc, sai khe hở, ăng-ten lệch tần cả trăm MHz!
- Nếu bạn đưa bản vẽ tầng 1 (`Top_Copper`) mà quên đưa bản vẽ khoét móng tầng hầm (`Bottom_GND` — cực kỳ quan trọng với ăng-ten khoét khe như Liang 2015), thợ xây sẽ đổ bê tông đặc kín hầm → ngôi nhà "chết đứng"!
- Và trước khi giao xưởng, bạn bắt buộc phải soi lại bản vẽ bằng **kính lúp (Gerber Viewer)** xem thợ có đọc đúng đơn vị `mm` hay không.

### 1.2. Hướng dẫn thao tác từng bước trên HFSS & Altium Designer 26

| Bước | Phần mềm & Menu thao tác chính xác | Lưu ý kỹ thuật sống còn |
| :---: | :--- | :--- |
| **1** | **HFSS:** Tách riêng đối tượng đồng 2D (Sheet) trên mặt phẳng `XY` thành từng lớp: `Top_Copper` (Patch / IFA / Feed) và `Bottom_GND` (kèm khe khoét DGS nếu có). Sau đó vào **`Modeler → Export → DXF`** | **BẮT BUỘC chọn đơn vị `mm` (tỷ lệ `1:1`)**. Không xuất chung 2 lớp vào 1 file nếu hình học chồng lấn phức tạp. |
| **2** | **Altium PCB:** Vào **`File → Import → DXF/DWG`**. Chọn đúng **`Units = mm`**, **`Scale = 1`**, gán layer vào `Top Layer` / `Bottom Layer` (hoặc `Mechanical 1` để soi trước). Quét chọn từng đường biên kín → **`Tools → Convert → Create Region from Selected Primitives`** | Lệnh Convert biến nét viền rỗng thành **khối đồng đặc (Solid Copper Region)**. Nếu báo lỗi không tạo được Region → biên đang bị hở! |
| **3** | Nhấp đúp vào từng Region → gán đúng **Net**: `RF_ANT` (cho miếng Patch / nhánh IFA / đường feed) và `GND` (cho mặt đất). Nhấn **`Ctrl + M`** đo kiểm chéo dài `L`, rộng `W`, khe `G` | Đối chiếu 1:1 với bảng tham số HFSS. Mục tiêu: **Δ ≤ 0.05 mm** (vì xưởng in PCB đã có sẵn dung sai khắc mạch ±0.03–0.05 mm rồi!). |
| **4** | **`Design → Rules → Electrical → Clearance`**: tạo rule riêng cho Net `RF_ANT` (để Polygon Pour `GND` không tràn dính vào đường feed hoặc xâm phạm khe `G`). Vẽ **`Polygon Pour Cutout`** cho vùng `Keep-Out`. Cân nhắc **bỏ phủ sơn xanh (`Solder Mask Expansion` / Opening)** lên mặt Patch cao tần (`> 5 GHz`) | Lớp sơn xanh (Solder Mask) dày khoảng `15–25 µm` có $\varepsilon_r \approx 3.5\text{–}4.0$ sẽ làm tăng nhẹ hằng số điện môi hiệu dụng $\varepsilon_{reff}$, khiến tần số cộng hưởng của Patch **tụt xuống ~1% đến 2%** và tăng tổn hao! |
| **5** | Đặt **footprint đầu nối SMA cạnh mạch (Edge-Launch)**, **mạng phối hợp $\Pi$ 3 pad 0402**, khoét **`GND Cutout` dưới pad SMA**, rải **Via Stitching** dọc 2 bên đường CPWG và viền bo | Đây chính là **4 chi tiết "vàng ròng"** được mổ xẻ cực kỹ ở Mục 3 bên dưới! |
| **6** | Nhấn **phím `3`** xoay mô hình **3D View** kiểm tra chân kẹp SMA có khớp độ dày bo (`0.8 mm` hay `1.6 mm`) không. Chạy **`Tools → Design Rule Check (DRC)`** | Bắt buộc đạt **`0 Errors`** và soi mắt thường: vùng Keep-Out sạch đồng mọi lớp, Via không đè vào pad hàn hay khe CPWG. |
| **7** | **`File → Fabrication Outputs → Gerber Files`** (chọn **`RS-274X`**) và **`NC Drill Files`** (hệ **`METRIC`**, định dạng **`4:4`**). Nén `.zip` rồi **mở lại bằng Gerber Viewer** (Camtastic / Gerbv / JLCPCB Viewer) | **Tuyệt đối không gửi xưởng khi chưa tự soi file Gerber!** Kiểm tra đủ lớp: `GTL/GBL` (đồng), `GTS/GBS` (sơn xanh), `GTO/GBO` (in chữ), `GKO` (viền cắt bo), `DRL` (lỗ khoan). |

> **⚠️ 3 LỖI CHẾT NGƯỜI KHI XUẤT/NHẬP DXF:**
> 1. **Lệch đơn vị `mil ↔ mm`:** `1 inch = 25.4 mm = 1000 mil`. Quên đổi đơn vị sẽ khiến miếng Patch `15.7 mm` teo thành `0.62 mm` hoặc phình gấp 25.4 lần (`40 cm`!). **Thuốc giải:** Luôn nhấn `Ctrl + M` đo kiểm ngay sau khi Import!
> 2. **Hở biên không convert được Region:** Một khe hở li ti `0.001 mm` ở góc nối khiến Altium coi đó là "dây cong hở" chứ không phải "hình khép kín" → không tạo được mảng đồng đặc `Solid Region`. **Thuốc giải:** Zoom sát góc, nối khít đỉnh hoặc dùng `Tools → Convert → Create Union/Region` sau khi đóng kín biên.
> 3. **Quên lớp `Bottom_GND` hoặc quên khe khoét DGS:** Rất dễ mắc khi làm ăng-ten có mặt đất khuyết/khoét khe (như Liang 2015) hoặc quên đặt Cutout khiến lệnh đổ đồng tự động (`Polygon Pour`) lấp kín luôn vùng cấm đồng của anten!

---

## 2. Đường truyền 50 Ω thực tế: Microstrip vs CPWG & Quy tắc bẻ góc RF

![So sánh mặt cắt ngang Microstrip vs CPWG 50 Ohm, luật Via Stitching và quy tắc bẻ góc RF](images/fig02_Microstrip_vs_CPWG_va_ViaStitching.png)

### 2.1. Hình dung đời thường
Hãy coi đường dẫn sóng RF `50 Ω` như một **dòng nước chạy trên máng dẫn**:
- **Microstrip (chỉ có GND mặt dưới):** Giống con kênh rộng nằm giữa bãi cỏ trống — nước (đường sức điện trường $\vec{E}$) **tản rộng sang hai bên không khí**. Muốn giữ đúng trở kháng `50 Ω` trên bo FR-4 2 lớp dày `1.6 mm`, con kênh bắt buộc phải **béo tới `~3.06 mm`**! Khổ nỗi, chân linh kiện dán `0402` chỉ rộng khoảng `0.5 mm` — nối đường đồng béo `3 mm` vào cái pad nhỏ tí giống như **lắp ống cống vào ống hút trà sữa**, gây bậc nhảy phản xạ rất xấu!
- **CPWG (Coplanar Waveguide with Ground):** Giống con đường cao tốc có **tường chắn âm kín 2 bên** (2 mảng đồng GND mặt trên cách 1 khe hẹp $G$) cộng thêm **hàng rào cọc chống rung** (**Via Stitching** nối thẳng xuống GND mặt dưới). Nhờ "kéo điện trường vào 2 khe hẹp bên hông", đường tín hiệu trở nên **mảnh gọn hẳn**, **chống nhiễu xuyên âm cực tốt**, và **giảm bức xạ ký sinh** từ đường dẫn!

### 2.2. Công thức chuẩn & Bảng so sánh kích thước thực tế (đã kiểm chứng bằng Python)

Với đường truyền **Microstrip** (Hammerstad–Jensen, $W/h \le 2$):
$$\varepsilon_{reff} \approx \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\cdot\frac{1}{\sqrt{1 + 12h/W}}, \qquad Z_0 \approx \frac{60}{\sqrt{\varepsilon_{reff}}}\ln\!\left(\frac{8h}{W} + \frac{W}{4h}\right)$$

Với đường truyền **CPWG** (Wadell/Ghione — giải bằng tích phân elliptic đầy đủ $K(k)$):
$$k_0 = \frac{W}{W + 2G}, \qquad k_1 = \frac{\tanh\!\left(\frac{\pi W}{4h}\right)}{\tanh\!\left(\frac{\pi(W+2G)}{4h}\right)}$$
$$\varepsilon_{reff} = \frac{1 + \varepsilon_r\,\frac{K(k_1)}{K(k_1')}\cdot\frac{K(k_0')}{K(k_0)}}{1 + \frac{K(k_1)}{K(k_1')}\cdot\frac{K(k_0')}{K(k_0)}}, \qquad Z_0 = \frac{60\pi}{\sqrt{\varepsilon_{reff}}\left[\frac{K(k_0)}{K(k_0')} + \frac{K(k_1)}{K(k_1')}\right]}$$

**Giải thích ký hiệu & đơn vị:**
- $W$ (`mm`): Bề rộng đường đồng tín hiệu `50 Ω` ở giữa.
- $G$ (`mm`): Độ rộng khe hở cách điện giữa đường tín hiệu và mặt đồng `GND` cùng lớp trên (thường chọn `0.15–0.25 mm` để dễ gia công xưởng).
- $h$ hoặc $h_1$ (`mm`): Độ dày lớp điện môi từ đường tín hiệu tới mặt phẳng `GND` liền kề ngay bên dưới.
- $\varepsilon_r$ (không đơn vị): Hằng số điện môi tương đối của đế (FR-4 thường `4.4–4.6`).
- $\varepsilon_{reff}$ (không đơn vị): Hằng số điện môi hiệu dụng (nhỏ hơn $\varepsilon_r$ vì một phần đường sức đi trong không khí $\varepsilon_r = 1$).
- **Giới hạn áp dụng:** Công thức giải tích trên giả sử độ dày đồng $t \approx 0$ và **chưa tính sơn xanh (Solder Mask)**. Trên mạch thật, lá đồng `1 oz` dày $35\ \mu\text{m}$ và lớp sơn xanh sẽ làm điện dung tăng nhẹ → kéo $Z_0$ xuống khoảng vài Ohm! Do đó, khi chốt bản vẽ đặt xưởng, **kỹ sư luôn kiểm tra lại bằng bộ tính trở kháng của chính nhà máy** (ví dụ: JLCPCB Impedance Calculator hoặc Polar Si9000) theo đúng mã Stackup đặt in!

| Cấu hình bo FR-4 phổ biến | Độ dày lớp điện môi $h$ | $\varepsilon_r$ | Microstrip $W_{50}$ | CPWG $W_{50}$ (với khe $G$) | Mức độ hợp với pad `0402` |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **2 lớp dày tiêu chuẩn** | `1.60 mm` | `4.4` | **`3.06 mm`** *(rất béo!)* | **`1.48 mm`** ($G=0.25$ mm) | Microstrip rất khó nối; CPWG gọn hơn một nửa! |
| **2 lớp mỏng RF** | `0.80 mm` | `4.4` | **`1.53 mm`** | **`1.05 mm`** ($G=0.25$ mm) | Khá đẹp, dùng tốt cho dự án sinh viên |
| **4 lớp JLC04161H-7628** | `0.21 mm` ($h_1$) | `4.6` | **`0.39 mm`** | **`0.34 mm`** ($G=0.15$ mm) | **TUYỆT VỜI!** Gần bằng pad `0402` (`0.5 mm`) |

*(Lưu ý: Trên bo 4 lớp `JLC04161H-7628`, giá trị trên là xấp xỉ lý tưởng $t \approx 0$; với đồng thực $t = 35\ \mu\text{m}$, $W_{50}$ trên bộ tính hãng sẽ nhích nhỏ lại chút ít tùy có phủ solder mask hay không.)*

### 2.3. Quy tắc bẻ góc đường truyền RF ở băng GHz
- **CẤM bẻ góc vuông `90°` gắt:** Góc nhọn bên ngoài tích tụ thêm diện tích đồng thừa → sinh **tụ ký sinh ($+C$)** ngay khúc cua → làm tụt trở kháng cục bộ $Z_0$, sóng RF đụng phải bị phản xạ ngược trở lại!
- **Vát góc `45°` (Mitered Bend):** Cắt vát mép ngoài sao cho bề rộng hiệu dụng ở khúc cua giữ gần đều với $W$. Dễ vẽ nhất trên Altium (`Shift + Space` chuyển chế độ đi dây 45°)!
- **Bo cung tròn (Curved Trace):** Đỉnh cao nhất của mạch GHz! Chọn bán kính cong **$R \ge 3W$** — phản xạ ký sinh gần như bằng `0`.

---

## 3. 4 chi tiết "vàng ròng" phân biệt Kỹ sư RF 20 triệu & Sinh viên mới học

![So sánh lỗi sinh viên không khoét GND dưới pad SMA vs chuẩn kỹ sư Viettel có GND Cutout, Taper và mạng Pi 0402](images/fig03_SMA_GND_Cutout_va_MangPi_0402.png)

### 3.1. Chi tiết vàng #1: Chuyển tiếp đầu nối SMA cạnh mạch (Edge-Launch) & GND Cutout
- **Hình dung đời thường:** Hãy tưởng tượng bạn nối một **đường ống nhỏ** (`W = 0.35 mm` trên bo 4 lớp) vào một **cái phễu khổng lồ** (pad hàn chân giữa SMA rộng `1.4 mm`). Ngay sát dưới đáy cái phễu đó lại có một tấm sắt lớn (`L2 GND`) cách chỉ `0.20 mm`! Hai tấm kim loại to nằm quá gần nhau lập tức biến thành **một cái tụ điện lớn nối tắt sóng cao tần xuống đất**!
- **Bản chất vật lý & con số biết nói:**
  $$C_{\text{pad}} = \varepsilon_0 \varepsilon_r \frac{W_{\text{pad}} \cdot L_{\text{pad}}}{h_1}$$
  - Chỉ riêng tụ phẳng ký sinh của miếng pad `1.4 × 3.0 mm` nằm trên `L2` mỏng `0.20 mm` đã vọt lên **`~0.82 pF`**! (Và tính theo công thức Microstrip, bản thân miếng pad rộng `1.4 mm` trên $h_1 = 0.20\text{ mm}$ chỉ có trở kháng đặc tính **$Z_0 \approx 20\ \Omega$** thay vì `50 Ω`!)
  - Ở tần số thấp (`100 MHz`), tụ `0.82 pF` gần như vô hại. Nhưng ở **`5.0–5.8 GHz`**, dung kháng $X_C = \frac{1}{2\pi f C}$ tụt mạnh xuống chỉ còn `~33–39 Ω` → kéo trở kháng đầu vào sụt còn `~28–31 Ω` → **`S11` hỏng nặng còn `-4.5` đến `-5.3 dB`** (mất **30%–36% công suất** bật ngược ngay tại đầu nối dù ăng-ten phía sau tốt đến đâu!).
- **Tuyệt chiêu khắc phục trên Altium Designer (2 thao tác bắt buộc):**
  1. **Khoét lỗ trống trên lớp GND bên dưới pad chân giữa SMA (`GND Cutout / Antipad`):** Trên bo 4 lớp, vẽ `Polygon Pour Cutout` (hoặc khoét vùng `Region` trống) ngay trên lớp **`L2 GND`** bên dưới đúng phần pad chân giữa SMA. Khi đó mặt đất tham chiếu tự động "lùi xa" xuống **`L3`** (hoặc `Bottom`) → triệt tiêu tụ ký sinh, đẩy trở kháng pad quay về gần `50 Ω`! *(Lưu ý: khoét vừa đủ vùng pad giữa, giữ nguyên đồng GND ở 2 bên chân vỏ SMA và khâu nhiều via mass xuống!)*
  2. **Thuôn dần (`Taper`):** Không nối phựt từ pad rộng `1.4 mm` vào đường mảnh `0.35 mm`! Vẽ 1 khối `Solid Region` hình thang thuôn đều (góc chuyển tiếp êm) từ mép pad SMA về đúng bề rộng `W` của đường CPWG `50 Ω`.

### 3.2. Chi tiết vàng #2: Hàng rào Via Stitching (Khâu mass dọc CPWG & viền bo)
- **Hình dung đời thường:** Giống đóng **cọc rào sắt** nối tấm tôn trên với tấm tôn dưới. Nếu bạn đóng cọc **sát nhau**, chuột (sóng RF lạc lối) không thể chui qua! Nếu bạn đóng cọc **thưa quá**, hai tấm tôn biến thành **cái hộp cộng hưởng rỗng** (giống thùng đàn guitar) hút cạn năng lượng sóng vào trong bo mạch!
- **Công thức vàng & giới hạn:**
  $$\lambda_0 = \frac{c}{f_{\max}}, \qquad \lambda_g = \frac{\lambda_0}{\sqrt{\varepsilon_{reff}}}, \qquad s_{\text{via}} \le \frac{\lambda_g}{10} \quad \text{(tốt nhất } \le \frac{\lambda_g}{20}\text{)}$$
  - **$f_{\max}$ (`Hz`):** Tần số làm việc **cao nhất** của mạch (đừng tính theo tần số thấp nhất kẻo via bị thưa ở băng cao!).
  - **$\lambda_g$ (`mm`):** Bước sóng dẫn sóng trong đế PCB.
  - **$s_{\text{via}}$ (`mm`):** Khoảng cách giữa tâm 2 via liền kề nhau.
  - **Cảnh báo:** Nếu $s_{\text{via}} \ge \lambda_g/2$, cặp mặt đồng trên–dưới dễ sinh **cộng hưởng hốc giả (parallel-plate waveguide modes)** làm sóng rò rỉ khắp bo, nhiễu nặng và tụt hiệu suất anten!
  - **Thông số xưởng thực chiến (JLCPCB / PCBWay):** Khoảng cách đặt thường chọn **`1.5–2.0 mm`** (cho dải `2.4–5.8 GHz`), **lỗ khoan `0.3 mm`**, **vòng pad đồng `0.6 mm`**.

### 3.3. Chi tiết vàng #3: Vùng cấm đồng (Antenna Keep-Out Zone)
- **Hình dung đời thường:** Ăng-ten **IFA / Monopole / Anten bù Liang 2015** giống một **người ca sĩ cần không gian trống phía trước để hát ra sóng**. Nếu bạn đổ kín mặt đất `GND` ngay sát dưới chân nhánh phát xạ IFA, giống như **úp cái nồi sắt kín lên mặt ca sĩ** — sóng điện từ bị phản xạ, ngắn mạch tại chỗ, điện dung ký sinh tăng vọt → **sóng Wi-Fi chết hẳn!**
- **Thao tác trên Altium:** Dùng **`Place → Polygon Pour Cutout`** trên **TẤT CẢ các lớp đồng (`Top`, `Mid1`, `Mid2`, `Bottom`)** bao trọn vùng phát xạ của anten! (Chú ý: KHÔNG nhầm với anten **Microstrip Patch** — Patch *bắt buộc* phải có mặt đất `GND` đặc ở bên dưới mới bức xạ theo hốc cộng hưởng được!)

### 3.4. Chi tiết vàng #4: Mạng phối hợp $\Pi$ 3 pad kích thước `0402` đặt sát chân anten
- **Hình dung đời thường:** Mạng $\Pi$ gồm 3 linh kiện (1 nối tiếp ở giữa, 2 song song xuống mass hai bên) giống **hộp số chỉnh tinh** giúp bạn cứu mạch thật nếu ăng-ten thực tế bị lệch trở kháng đôi chút do sai số $\varepsilon_r$ của FR-4!
- **Tại sao chọn `0402` thay vì `0805` hay `1206`?**
  - Ở `2.4–5.8 GHz`, một sợi dây đồng ngắn vài mm cũng đã mang **điện cảm ký sinh vài nH** (trở kháng cảm $X_L = 2\pi f L$ lên tới hàng chục Ohm!).
  - Pad của `1206` (`3.2 × 1.6 mm`) cực to so với đường `50 Ω` → sinh tụ/cảm ký sinh phá hỏng mạch ngay trước khi bạn kịp hàn linh kiện! Pad **`0402` (`1.0 × 0.5 mm`)** nhỏ gọn, ít ký sinh nhất mà vẫn hàn tay được bằng mỏ hàn mũi nhọn & nhíp!
  - **Quy tắc đặt:** 3 linh kiện đặt **sát cạnh nhau** (tuyệt đối không kéo nhánh dây dài rẽ sang chỗ khác!), đặt **sát ngay chân vào ăng-ten**, và **bắt buộc có via `GND` ôm sát chân mass của 2 linh kiện song song**!

---

## 4. Thiết kế Panel 100×100 mm tối ưu ngân sách 1 triệu VNĐ (Áp dụng ngay!)

![Bản vẽ thiết kế Panel 100x100mm đúng tỷ lệ mm và bảng dự toán ngân sách dưới 1 triệu VNĐ](images/fig04_thiet_ke_Panel_100x100mm_1Trieu.png)

### 4.1. Tại sao ghép Panel `100 × 100 mm` là nước đi thông minh nhất?
Xưởng **JLCPCB** có gói hỗ trợ sinh viên/kỹ sư cực rẻ: **5 tấm PCB 2 lớp kích thước ≤ `100 × 100 mm`** chỉ tốn khoảng **`2–5 USD` (~50.000–130.000 đ)** + phí ship quốc tế `~350.000–450.000 đ`.
- Nếu bạn đặt **4 đơn riêng** → trả phí ship & làm mạch **× 4 lần** (đội lên ~2 triệu đ!).
- Khi ghép khéo **4 mẫu vào 1 tấm `100 × 100 mm`**, nhận về 5 tấm là bạn có trong tay **20 mạch ăng-ten thật** để hàn thử, tinh chỉnh mạng $\Pi$, và thoải mái làm hỏng vài bo dự phòng!

### 4.2. Bố trí 4 ô trên tấm Panel `100 × 100 mm` (chia bằng rãnh cắt tại `x = 50 mm, y = 50 mm`)

| Ô trên Panel | Kích thước khả dụng | Mẫu mạch đặt vào | Điểm kỹ thuật cần lưu ý |
| :---: | :---: | :--- | :--- |
| **Mẫu 1 (Trên-Trái)** | `46 × 46 mm` | **Anten PCB IFA `2.4 GHz`** | Có `Keep-Out` mọi lớp vùng nhánh IFA, sẵn mạng `Π-0402` sát chân feed, SMA cạnh dưới |
| **Mẫu 2 (Trên-Phải)** | `46 × 46 mm` | **Anten Patch `5.8 GHz`** (`15.7 × 11.8 mm` trên FR-4 `1.6 mm`) | Mặt đất `Full GND` ở Bottom, **Inset-Feed** khớp `50 Ω`, **bỏ sơn xanh (No Solder Mask)** trên mặt Patch! |
| **Mẫu 3 (Dưới-Trái)** | `46 × 46 mm` | **Anten Bù CP băng kép Liang 2015** (`42 × 30 mm`) | Vừa khít góc panel! Nhớ xuất cả lớp **`Bottom_GND` có khe khoét DGS** chính xác từ HFSS |
| **Mẫu 4 (Dưới-Phải)** | `46 × 46 mm` | **Đoạn chuẩn `50 Ω Thru Calibration Line`** (`L = 40 mm`, 2 đầu SMA) | **Tuyệt chiêu kỹ sư Lab!** Đo trên máy VNA để suy ra **$\varepsilon_r$ thực tế** của lô FR-4 xưởng giao (từ độ dốc pha $\angle S_{21}$) và **suy hao thực `dB/cm`** (từ $|S_{21}|$)! |

> **💡 Mẹo tiết kiệm tiền gia công V-cut:** Một số xưởng thu thêm phụ phí nếu đặt nhiều đường `V-cut` / `Panelize` quá sát nhau trong 1 tấm `100 × 100 mm`. Thay vì chọn chế độ `Panel by JLCPCB`, bạn chỉ cần **tự vẽ đường vạch cắt đứt nét trên lớp Silkscreen** (khoảng hở giữa các bo `2 mm`), về nhà dùng **lưỡi cưa tay mịn** cắt dọc rãnh rồi mài phẳng mép bằng giấy nhám (nhớ đeo khẩu trang khi cắt sợi thủy tinh FR-4!).

---

## 5. Ba ví dụ tính toán & kiểm tra DFM từng bước (Từ dễ → Thực chiến)

### Ví dụ 1 (Siêu dễ): Tính khoảng cách Via Stitching cho anten `2.4 GHz` và `5.8 GHz`
**Đề bài:** Một mạch RF dùng đế FR-4 có hằng số điện môi hiệu dụng $\varepsilon_{reff} \approx 3.40$. Hãy tính bước sóng dẫn sóng $\lambda_g$ và khoảng cách tối đa giữa 2 via khâu mass ($s_{\text{via}} \le \lambda_g/10$ và mức khuyến nghị $\lambda_g/20$) nếu mạch chạy đến:
- Trường hợp A: chỉ băng Wi-Fi `2.4 GHz`.
- Trường hợp B: băng kép lên đến `5.8 GHz`.

**Giải từng bước (Chú ý đổi đơn vị!):**
1. Đổi vận tốc ánh sáng sang đơn vị tiện dùng: $c = 3 \times 10^8\text{ m/s}$.
2. **Trường hợp A ($f = 2.4\text{ GHz} = 2.4 \times 10^9\text{ Hz}$):**
   - $\lambda_0 = \dfrac{3 \times 10^8}{2.4 \times 10^9} = 0.125\text{ m} = \mathbf{125.0\text{ mm}}$.
   - $\lambda_g = \dfrac{125.0}{\sqrt{3.40}} \approx \dfrac{125.0}{1.844} \approx \mathbf{67.8\text{ mm}}$. *(Bẫy đổi đơn vị: đừng quên căn bậc hai $\sqrt{\varepsilon_{reff}}$, rất nhiều bạn chia thẳng cho $3.4$ là sai ngay!)*
   - Mức tối đa: $\lambda_g / 10 \approx \mathbf{6.78\text{ mm}}$ | Khuyến nghị: $\lambda_g / 20 \approx \mathbf{3.39\text{ mm}}$.
3. **Trường hợp B ($f = 5.8\text{ GHz} = 5.8 \times 10^9\text{ Hz}$):**
   - $\lambda_0 = \dfrac{3 \times 10^8}{5.8 \times 10^9} \approx 0.05172\text{ m} = \mathbf{51.72\text{ mm}}$.
   - $\lambda_g = \dfrac{51.72}{\sqrt{3.40}} \approx \mathbf{28.05\text{ mm}}$.
   - Mức tối đa: $\lambda_g / 10 \approx \mathbf{2.81\text{ mm}}$ | Khuyến nghị: $\lambda_g / 20 \approx \mathbf{1.40\text{ mm}}$.
   - *(Nếu tính thận trọng theo $\varepsilon_r = 4.4$ chưa lấy $\varepsilon_{reff}$: $\lambda_g = 51.72/\sqrt{4.4} = 24.66\text{ mm} \implies \lambda_g/10 = 2.47\text{ mm}$.)*
- **Kết luận thực chiến:** Trên bo chạy tới `5.8 GHz`, ta đặt `s_via = 1.5–2.0 mm` là an toàn tuyệt đối cho cả hai cách tính!

---

### Ví dụ 2 (Trung bình): Định lượng "cái giá phải trả" khi quên khoét GND dưới pad SMA
**Đề bài:** Trên bo 4 lớp FR-4 ($\varepsilon_r = 4.4$, lớp điện môi trên cùng $h_1 = 0.20\text{ mm}$), kỹ sư đặt pad chân giữa SMA kích thước $1.4 \times 3.0\text{ mm}$ nằm thẳng trên mặt đất `L2 GND` liền mạch (không khoét Cutout). Hãy tính tụ ký sinh phẳng $C_{\text{pad}}$, dung kháng $|X_C|$, và hệ số phản xạ $|S_{11}|$ tại $f = 5.8\text{ GHz}$ (giả sử phía sau là tải chuẩn `50 Ω`).

**Giải từng bước:**
1. Đổi toàn bộ kích thước sang **mét (`m`)**:
   - $W_{\text{pad}} = 1.4 \times 10^{-3}\text{ m}$, $L_{\text{pad}} = 3.0 \times 10^{-3}\text{ m}$, $h_1 = 0.20 \times 10^{-3}\text{ m}$.
   - $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$.
2. Tính tụ điện phẳng ký sinh:
   $$C_{\text{pad}} = \frac{8.854 \times 10^{-12} \times 4.4 \times (1.4 \times 10^{-3}) \times (3.0 \times 10^{-3})}{0.20 \times 10^{-3}} \approx 8.18 \times 10^{-13}\text{ F} = \mathbf{0.82\text{ pF}}$$
3. Tính dung kháng tại $f = 5.8\text{ GHz} = 5.8 \times 10^9\text{ Hz}$:
   $$|X_C| = \frac{1}{2\pi f C_{\text{pad}}} = \frac{1}{2\pi \times 5.8 \times 10^9 \times 0.818 \times 10^{-12}} \approx \mathbf{33.5\ \Omega}$$
4. Ghép song song với tải `50 Ω` phía sau:
   $$|Z_{\text{in}}| = \left|\frac{50 \cdot (-j33.5)}{50 - j33.5}\right| = \frac{50 \times 33.5}{\sqrt{50^2 + 33.5^2}} \approx \mathbf{27.9\ \Omega}$$
5. Tính hệ số phản xạ $|\Gamma|$ và $|S_{11}|$:
   $$Z_{\text{in}} = \frac{50(-j33.5)(50+j33.5)}{50^2 + 33.5^2} \approx 15.5 - j23.1\ \Omega$$
   $$|\Gamma| = \left|\frac{Z_{\text{in}} - 50}{Z_{\text{in}} + 50}\right| \approx 0.598 \implies |S_{11}| = 20\log_{10}(0.598) \approx \mathbf{-4.5\text{ dB}}$$
- **Ý nghĩa:** Tỷ lệ công suất bật ngược lại $= 10^{-4.5/10} \approx \mathbf{35.5\%}$! Chỉ một quên sót nhỏ ở pad SMA đã nuốt mất hơn **1/3 công suất phát** trước khi sóng kịp chạm tới ăng-ten!

---

### Ví dụ 3 (Thực chiến / Phỏng vấn Viettel): Dùng Đường chuẩn `Thru 40 mm` đo $\varepsilon_{reff}$ thật của lô FR-4!
**Đề bài:** Bạn nhận lô mạch Panel `100 × 100 mm` từ xưởng về. Bạn gắn 2 đầu nối SMA vào **Mẫu 4 (`Thru Line` dài $L = 40\text{ mm}$)**, đo trên máy VNA và thấy pha của $S_{21}$ quét trong khoảng tần số $\Delta f = 1.0\text{ GHz}$ (từ `2.0 GHz` đến `3.0 GHz`) bị trễ đi đúng **`|Δφ| = 90.4°`** (trong khi mô phỏng thiết kế ban đầu chỉ dự đoán `85.9°`). Hằng số điện môi hiệu dụng $\varepsilon_{reff}$ thực tế của lô bo đang là bao nhiêu?

**Giải từng bước:**
1. Quan hệ giữa độ lệch pha truyền sóng trên đoạn dài $L$ và $\varepsilon_{reff}$:
   $$|\Delta\varphi_{\text{rad}}| = \frac{2\pi\,\Delta f\,L\,\sqrt{\varepsilon_{reff}}}{c} \implies |\Delta\varphi_{\text{deg}}| = \frac{360^\circ\,\Delta f\,L\,\sqrt{\varepsilon_{reff}}}{c}$$
2. Đảo công thức tìm $\varepsilon_{reff}$:
   $$\varepsilon_{reff} = \left(\frac{c \cdot |\Delta\varphi_{\text{deg}}|}{360^\circ \cdot \Delta f \cdot L}\right)^2$$
3. Thay số (đổi $L = 40\text{ mm} = 0.04\text{ m}$, $\Delta f = 10^9\text{ Hz}$):
   $$\varepsilon_{reff,\text{thực}} = \left(\frac{3 \times 10^8 \times 90.4}{360 \times 10^9 \times 0.04}\right)^2 = \left(\frac{27.12}{14.4}\right)^2 \approx (1.883)^2 \approx \mathbf{3.55}$$
   *(So với dự đoán ban đầu ứng với $85.9^\circ \implies \varepsilon_{reff,\text{TK}} \approx 3.20$!)*
- **Kết luận đẳng cấp kỹ sư trưởng:** Nếu thấy ăng-ten trên cùng Panel bị lệch tần xuống thấp hơn mô phỏng, bạn **không phải đoán mò** là "do mình vẽ sai hay do hàn ẩu" — đoạn **Thru Line** đã chứng minh bằng số liệu rằng **lô FR-4 thực tế có $\varepsilon_r$ cao hơn thiết kế**! Bạn chỉ cần nhập lại $\varepsilon_r$ thật vào HFSS là mô phỏng và đo đạc khớp nhau sát nút!

---

## 6. Checklist 10 điểm trước khi nhấn nút đặt gia công PCB

- [ ] Đã kiểm tra kích thước bản vẽ Import DXF bằng **`Ctrl + M`**, sai lệch so với HFSS **`≤ 0.05 mm`**.
- [ ] Tất cả hình dạng đồng lớp trên & dưới (kể cả khe khoét `DGS`!) đều là **`Solid Copper Region`** đã gán đúng Net (`RF_ANT` / `GND`).
- [ ] Đường truyền `50 Ω` được tính đúng theo Stackup nhà máy (`CPWG` khuyến nghị) và **không có góc bẻ vuông `90°`**.
- [ ] Đã đặt **`GND Cutout` dưới pad chân giữa đầu nối SMA cạnh mạch** + **thuôn `Taper`** nối mượt vào trace `50 Ω`.
- [ ] Đã rải **Via Stitching** dọc 2 bên đường CPWG và viền bo với **`s_via ≤ λg / 10`** (thường `1.5–2.0 mm`, lỗ `0.3 mm`, pad `0.6 mm`).
- [ ] Đã đặt **`Polygon Pour Cutout` (Antenna Keep-Out Zone)** trên **TẤT CẢ các lớp** cho anten IFA / Monopole / Liang 2015 *(ngược lại, giữ `Full GND` cho anten Patch!)*.
- [ ] Mạng phối hợp **`Π 3 pad 0402`** đặt sát nhau, sát chân anten, có via `GND` ôm sát 2 chân mass.
- [ ] Đã mở **bỏ sơn xanh (`Solder Mask Opening`)** trên mặt Patch cao tần (`≥ 5.8 GHz`) nếu cần tránh dịch tần & suy hao.
- [ ] Nhấn **phím `3` (3D View)** kiểm tra độ dày bo (`0.8 mm` vs `1.6 mm`) khớp ngàm kẹp chân đầu nối SMA + chạy **`DRC = 0 Errors`**.
- [ ] Đã xuất **`Gerber RS-274X` + `NC Drill Metric 4:4`** và **tự soi toàn bộ các lớp trên Gerber Viewer** trước khi gửi xưởng!

---

## 7. Tổng kết nhanh & Cầu nối sang bài kiểm tra

**5 câu thần chú nhớ cả đời khi làm PCB RF trên Altium:**
1. **`HFSS → DXF (mm 1:1) → Region → Ctrl+M`** — Sai số `< 0.05 mm`, không quên lớp `Bottom_GND`!
2. **`CPWG + 45°/Bo cong`** — Gọn, chống nhiễu, dễ nối pad `0402`, tuyệt đối cấm góc vuông `90°`!
3. **`SMA Edge-Launch = GND Cutout + Taper`** — Cứu sống `S11` trên `3 GHz` khỏi tụ ký sinh khổng lồ!
4. **`s_via ≤ λg/10` + `Keep-Out mọi lớp` + `Π-0402 sát anten`** — Ba lá bùa chống cộng hưởng giả, chống chết sóng & chống ký sinh!
5. **`Panel 100×100 mm + Thru Line 50 Ω`** — Vừa tối ưu gọn trong `1 triệu VNĐ`, vừa có "thước chuẩn" đo $\varepsilon_r$ & suy hao thực tế của lô FR-4!

> **Bước tiếp theo:** Hãy mở file [`Bai_10_DeKiemTra.md`](Bai_10_DeKiemTra.md) và tự giải trọn vẹn **5 câu thực chiến Altium RF PCB (thang 10 điểm)** bằng tư duy độc lập của chính mình nhé!


---

## 8. 🩹 Góc Gỡ Rối & 3 Bí Kíp Layout PCB RF Đắt Giá (Bẫy ENIG Niken, Direct Connect, Return Path & Công thức Thru Line)

> **Dành riêng cho bạn sau Vòng 1 (8.50/10):** Bạn đã nắm rất chắc quy trình 7 bước, Via Stitching, SMA Cutout và Panel `100 × 100 mm`. Phần này băm nhỏ **3 lỗ hổng layout cực đắt giá** phân biệt kỹ sư PCB RF thực chiến tại Viettel (lương 20 triệu+) với người chỉ biết vẽ mạch số!

![Góc gỡ rối Vòng 1: Bẫy mạ vàng ENIG chứa Niken sắt từ, Thermal Relief vs Direct Connect, Return Path Split và công thức Thru Line](./images/fix10_ENIG_DirectConnect_ReturnPath_va_ThruCalc.png)

### 8.1. Bí kíp gỡ rối #1: Bẫy "Mạ Vàng ENIG" trên mạch RF `> 5 GHz` & Giải thích bằng Độ sâu da (Skin Depth)
- **Hình dung đời thường:** Hãy tưởng tượng một **đường đua công thức 1** phủ lên trên cùng **một lớp giấy vàng siêu mỏng** (`0.05 µm`), ngay dưới lớp giấy đó lại là **5 mét bùn lầy dính chặt** (**Niken sắt từ** `3–6 µm`), còn **đường nhựa xịn (Đồng)** thì bị chôn tít bên dưới! Dòng điện cao tần GHz chạy "sát mặt trên" (do **hiệu ứng bề mặt / Skin Effect**) nên xuyên tuốt qua lớp vàng mỏng dính rồi **chìm nghỉm trong lớp bùn Niken**!
- **Bản chất vật lý (băm nhỏ 3 bước):**
  1. **Bước 1 — Tính độ sâu da $\delta$:**
     $$\delta = \sqrt{\frac{\rho}{\pi f \mu_0 \mu_r}}$$
     - Với đồng nguyên chất ($\rho \approx 1.72 \times 10^{-8}\ \Omega\cdot\text{m}, \mu_r = 1$) ở **$f = 5.8\text{ GHz}$**: **$\delta \approx 0.87\ \mu\text{m}$** *(ở `10 GHz` chỉ còn `~0.65 µm`!)*. Nghĩa là **> 63% dòng điện RF** (và gần như toàn bộ năng lượng) chỉ chảy trong lớp vật liệu dày cỡ `~1 µm` tính từ bề mặt!
  2. **Bước 2 — Soi cấu trúc thật của lớp mạ `ENIG`:**
     - Trên cùng là **Vàng (`Au`)** dày có **`0.05 µm`** (mỏng hơn $\delta$ tận `17 lần` → dòng RF đi xuyên qua luôn!).
     - Ngay dưới vàng là lớp đệm **Niken (`Ni`)** dày **`3–6 µm`** — Niken là **vật liệu sắt từ** ($\mu_r \gg 1$) và có điện trở suất cao gấp **~4 lần đồng** ($\rho_{\text{Ni}} \approx 6.99 \times 10^{-8}\ \Omega\cdot\text{m}$)!
     - Kết quả: toàn bộ dòng RF ở băng `5.8 GHz` / `24 GHz` **bị nhốt chặt ngay trong lớp Niken** → tổn hao đồng tăng vọt, hiệu suất anten & độ lợi (`Gain`) tụt hẳn!
  3. **Bước 3 — Chọn lớp mạ thay thế chuẩn RF:**
     - **`Immersion Silver` (Mạ Bạc ngâm, dày `~0.15–0.3 µm`):** Bạc có điện trở suất thấp hơn cả đồng ($\rho_{\text{Ag}} \approx 1.59 \times 10^{-8}\ \Omega\cdot\text{m}$) và **không có lớp Niken sắt từ** → **lựa chọn số 1 cho mạch anten `5–24+ GHz`**!
     - **`OSP` (Organic Solderability Preservative):** Lớp màng bảo vệ hữu cơ siêu mỏng phủ trực tiếp lên mặt đồng nguyên chất → dòng RF chạy thẳng trong đồng sạch, **giá cực rẻ** (phù hợp sản xuất thử nghiệm nhanh và hàn lắp ngay).

---

### 8.2. Bí kíp gỡ rối #2: Bẫy `Thermal Relief` (4 nan mảnh) trên Altium Designer
- **Hình dung đời thường:** Khi cắm dây tiếp đất cho một trạm biến áp lớn, bạn phải dùng **cáp đồng to đặc nối thẳng**, chứ không ai buộc bằng **4 sợi chỉ mảnh**! Mặc định Altium tạo `Relief Connect` (4 nan đồng mảnh quanh pad) để người hàn tay đỡ mất nhiệt. Điều đó tốt ở DC/`50 Hz`, nhưng là **thảm họa ở băng GHz**!
- **Bản chất vật lý (băm nhỏ 3 bước):**
  1. Ở tần số GHz, mỗi **nan đồng mảnh** đóng vai trò như một **cuộn cảm ký sinh nhỏ** ($L \approx 0.3\text{–}0.5\text{ nH}$).
  2. Tính nhanh cảm kháng ký sinh tại **$f = 5.8\text{ GHz}$** (công thức $X_L = 2\pi f L$):
     - Với $L = 0.3\text{ nH} \implies X_L = 2\pi \times 5.8 \times 10^9 \times 0.3 \times 10^{-9} \approx \mathbf{+j10.9\ \Omega}$!
     - Với $L = 0.5\text{ nH} \implies X_L = 2\pi \times 5.8 \times 10^9 \times 0.5 \times 10^{-9} \approx \mathbf{+j18.2\ \Omega}$!
  3. Điểm "nối đất" của tụ song song mạng $\Pi$ `0402` hoặc chân vỏ SMA **không còn là `0 Ω` xuống mass nữa** → nó bị treo lơ lửng qua `+j11–18 Ω`! Hệ quả: mạch phối hợp lệch sạch, `S11` nhảy loạn!
- **Thao tác sửa dứt điểm trên Altium Designer 26:**
  > **`Design → Rules → Plane → Polygon Connect Style`** → tạo Rule mới đặt **`Direct Connect`** cho toàn bộ: **(1) Via Stitching**, **(2) chân vỏ GND đầu nối SMA**, **(3) chân GND linh kiện mạng $\Pi$ `0402`**! *(Sau đó nhấn **`T → G → A`** để Repour toàn bộ Polygon và kiểm tra mắt thường thấy đồng ôm đặc 360° quanh pad!)*

---

### 8.3. Bí kíp gỡ rối #3: Lỗi cắt đứt đường hồi tiếp mặt đất (`Return Path Split`)
- **Hình dung đời thường:** Dòng điện đi từ nguồn đến ăng-ten (trên lớp `Top`) luôn phải **quay trở về nguồn** (trên lớp `L2 GND` bên dưới). Ở tần số thấp, nó tản rộng khắp tấm mass. Nhưng ở tần số cao (MHz–GHz), dòng hồi tiếp **có thói quen "đi ké sát ngay dưới gầm đường tín hiệu"** (giống xe chạy bám sát đường tàu điện trên cao) vì đường đi đó có **tự cảm vòng lặp nhỏ nhất**!
- **Điều gì xảy ra nếu lỡ cắt ngang `L2 GND`?**
  1. Nếu một đồng nghiệp lỡ đi 1 đường tín hiệu số (`SPI` / `I2C` / nguồn) ngay trên lớp **`L2 GND` cắt ngang bên dưới đường RF `50 Ω`**, dòng hồi tiếp bị **chặn đứng trước hẻm vực**!
  2. Dòng RF buộc phải **chạy vòng rất xa** quanh 2 đầu rãnh cắt để quay về → **diện tích vòng lặp dòng điện phình to** → tăng mạnh điện cảm nối tiếp ($L$), bẻ gãy trở kháng `50 Ω`, làm tụt xấu `S11`, và biến chính rãnh cắt đó thành **một cái ăng-ten khe phát nhiễu EMI cực mạnh** làm nhiễu ngược lại mạch số & mạch RF lân cận!
- **Nguyên tắc sắt:** Giữ lớp **`L2 GND` liền mạch 100%** ngay bên dưới toàn bộ đường RF `50 Ω` (và mở rộng tối thiểu `≥ 3W` sang mỗi bên đường dẫn!). Nếu bắt buộc phải đi dây giao nhau, hãy đi ở lớp `L3` hoặc `Bottom`, tuyệt đối KHÔNG chẻ đôi mặt đất tham chiếu `L2`!

---

### 8.4. Bí kíp gỡ rối #4: Quy trình 2 bước tự tính $\varepsilon_{reff}$ thực tế & suy hao `dB/cm` từ Thru Line (kèm ví dụ kiểm chứng)

Sau khi đã đo đoạn **Thru Line** dài $L_{\text{line}}$ trên máy VNA (đã de-embed / trừ ảnh hưởng 2 đầu nối SMA), thực hiện đúng 2 bước:

- **Bước 1 — Giải ngược $\varepsilon_{reff}$ từ độ trễ pha unwrapped $|\Delta\phi_{\text{độ}}|$ trong dải quét $\Delta f = f_2 - f_1$:**
  $$\varepsilon_{reff} = \left(\frac{c \cdot |\Delta\phi_{\text{độ}}|}{360^\circ \cdot L_{\text{line}} \cdot \Delta f}\right)^2$$
  *(Bẫy đổi đơn vị bắt buộc nhớ: $c = 3 \times 10^8\text{ m/s}$; **$L_{\text{line}}$ đổi sang mét (`m`)**; **$\Delta f$ đổi sang `Hz`**; **$|\Delta\phi|$ để theo độ (`°`)**!)*
- **Bước 2 — Tính suy hao đường truyền thực tế theo `dB/cm` tại tần số cần xét:**
  $$\alpha\;[\text{dB/cm}] = \frac{|S_{21,\text{dB}}|}{L_{\text{line}}\;[\text{cm}]}$$
  *(Lưu ý: bước này **$L_{\text{line}}$ đổi sang xentimét (`cm`)** — nhớ `10 mm = 1 cm`!)*
- **Quy luật đọc chiều dịch tần $f_0$ của Patch từ $\varepsilon_{reff}$:**
  $$f_0 \propto \frac{1}{\sqrt{\varepsilon_{reff}}}$$
  - Nếu **$\varepsilon_{reff,\text{thực}} > \varepsilon_{reff,\text{mô phỏng}}$** → sóng chạy chậm hơn, bước sóng trong đế ngắn lại → **tần số cộng hưởng $f_0$ đo thật bị TỤT XUỐNG thấp hơn** so với mô phỏng (và ngược lại!).

#### Ví dụ mồi tự luyện (khác số liệu Đề kiểm tra Vòng 2)
Đo trên máy VNA một đoạn Thru Line dài **`L_line = 30 mm`** (đã trừ 2 đầu SMA). Trong dải quét từ $2.0\text{ GHz}$ đến $3.0\text{ GHz}$ ($\Delta f = 1.0\text{ GHz}$), góc pha unwrapped của $S_{21}$ trễ đi **`|Δφ| = 66.0°`**, và tại `3.0 GHz` đo được **`|S21| = -0.54 dB`**.
1. **Tính $\varepsilon_{reff}$ thực tế:** Đổi $L_{\text{line}} = 30\text{ mm} = 0.030\text{ m}$, $\Delta f = 1.0 \times 10^9\text{ Hz}$:
   $$\varepsilon_{reff} = \left(\frac{3 \times 10^8 \times 66.0}{360 \times 0.030 \times 10^9}\right)^2 = \left(\frac{19.8}{10.8}\right)^2 \approx (1.833)^2 \approx \mathbf{3.36}$$
2. **Tính suy hao `dB/cm` tại `3.0 GHz`:** Đổi $L_{\text{line}} = 30\text{ mm} = 3.0\text{ cm}$:
   $$\alpha = \frac{0.54\text{ dB}}{3.0\text{ cm}} = \mathbf{0.18\text{ dB/cm}}$$
3. **Nhận xét dịch tần:** Nếu mô phỏng ban đầu dùng $\varepsilon_{reff} = 3.20$ mà thực tế đo ra `3.36` (cao hơn!), thì chiếc Patch trên cùng tấm mạch sẽ bị **tụt tần xuống thấp hơn mô phỏng** (tỷ lệ xấp xỉ $\sqrt{3.20/3.36} \approx 0.976$, tức tụt khoảng `2.4%`!).

> **Sẵn sàng phục thù 10/10?** Mở ngay file [`Bai_10_DeKiemTra_Vong2.md`](Bai_10_DeKiemTra_Vong2.md) để chinh phục đề kiểm tra Vòng 2!
