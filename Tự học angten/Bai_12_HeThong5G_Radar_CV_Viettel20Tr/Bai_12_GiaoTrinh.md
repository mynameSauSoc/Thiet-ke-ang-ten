# BÀI 12: HỆ THỐNG 5G MASSIVE MIMO / RADAR AESA / VỆ TINH & CHIẾN LƯỢC CV – PHỎNG VẤN VIETTEL 20 TRIỆU
### *(Từ một phần tử ăng-ten trên bàn đo bước vào tổ hợp 64T64R / Radar mảng pha quét điện tử — Đóng gói tài sản thật sinh viên HUST `< 1 triệu VNĐ` thành CV 1 trang & bản lĩnh phỏng vấn `STAR-RF`)*

> **Mục tiêu sau bài học:** Bạn sẽ kết nối toàn bộ 11 bài trước (Bức xạ, Smith, Mảng pha, HFSS, Altium PCB RF, Đo VNA) vào **bức tranh hệ thống công nghiệp thật** tại Tập đoàn Viettel (**VHT / VTX**): làm chủ kiến trúc **5G Massive MIMO (`64T64R`, băng `n78 3.5 GHz`)**, **Radar AESA (`X-band`)**, **trạm vệ tinh**, **công thức nhiễu chuỗi Friis**, **5 thông số sống còn của MIMO (`|S21|`, `ECC`, `DG`, `TARC`, `MEG`)**, và **4 kỹ thuật giảm ghép hỗ cảm**. Quan trọng hơn cả, bạn sẽ rời bài này với **bản vẽ CV 1 trang**, **Portfolio 5 trang PDF** và **khung trả lời phỏng vấn `STAR-RF`** đủ sức thuyết phục Trưởng phòng RF Viettel mở mức đãi ngộ **20 triệu VNĐ/tháng**.

---

## MỤC LỤC BÀI HỌC
1. [Kiến trúc 5G Massive MIMO (`64T64R`), Radar AESA & Vệ tinh — Từ Baseband đến mảng anten](#1-kiến-trúc-5g-massive-mimo-64t64r-radar-aesa--vệ-tinh--từ-baseband-đến-mảng-anten)
2. [3 kiến trúc Beamforming (Analog vs Digital vs Hybrid) & Công thức nhiễu chuỗi Friis](#2-3-kiến-trúc-beamforming-analog-vs-digital-vs-hybrid--công-thức-nhiễu-chuỗi-friis)
3. [5 thông số MIMO 5G bắt buộc & 4 kỹ thuật giảm ghép hỗ cảm (Decoupling)](#3-5-thông-số-mimo-5g-bắt-buộc--4-kỹ-thuật-giảm-ghép-hỗ-cảm-decoupling)
4. [Ví dụ tính toán mẫu chuẩn kỹ sư (Đã kiểm chứng 100% bằng Python)](#4-ví-dụ-tính-toán-mẫu-chuẩn-kỹ-sư-đã-kiểm-chứng-100-bằng-python)
5. [Chiến lược CV 1 trang & Portfolio 5 trang Viettel 20 triệu (Ngân sách `< 1 triệu VNĐ`)](#5-chiến-lược-cv-1-trang--portfolio-5-trang-viettel-20-triệu-ngân-sách--1-triệu-vnđ)
6. [Bản đồ Top 15 câu hỏi phỏng vấn Viettel (VHT / VTX) & Kịch bản mẫu `STAR-RF`](#6-bản-đồ-top-15-câu-hỏi-phỏng-vấn-viettel-vht--vtx--kịch-bản-mẫu-star-rf)
7. [Tổng kết nhanh & Cầu nối sang Bài kiểm tra Vòng 1](#7-tổng-kết-nhanh--cầu-nối-sang-bài-kiểm-tra-vòng-1)
8. [🩹 Góc Gỡ Rối & 3 Vũ Khí Cấp Hệ Thống Đánh Gục Hội Đồng Viettel](#8--góc-gỡ-rối--3-vũ-khí-cấp-hệ-thống-đánh-gục-hội-đồng-viettel)

---

## 1. Kiến trúc 5G Massive MIMO (`64T64R`), Radar AESA & Vệ tinh — Từ Baseband đến mảng anten

![Kiến trúc 5G Massive MIMO 64T64R, Radar AESA, so sánh 3 kiểu Beamforming và đồ thị nhiễu Friis](./images/fig01_kien_truc_5G_MassiveMIMO_va_Radar_AESA_Viettel.png)

### 1.1. Hình dung đời thường (cho người mới bắt đầu từ số 0)
Hãy tưởng tượng một **dàn đồng ca 64 ca sĩ (64 phần tử anten)**:
- **Thời 3G/4G cũ:** Cả trạm giống **1 cái loa phóng thanh lớn**, phát ầm ĩ ra mọi hướng như đèn tuýp → tốn điện mà ai ở xa vẫn nghe rè.
- **Thời 5G Massive MIMO (`64T64R`) & Radar AESA:** Giống **64 nghệ sĩ cầm đèn pin laser**, mỗi người được **Nhạc trưởng (`Baseband / FPGA`)** ra lệnh riêng: *"Anh số 1 hô sớm 0.1 giây, anh số 2 hô sớm 0.2 giây..."*. Nhờ vậy, năng lượng sóng **hội tụ thành chùm tia sắc lẹm** chiếu thẳng vào đúng từng người dùng điện thoại (hoặc chiếc máy bay ở Radar AESA), và **xoay hướng trong chưa đầy 1 phần triệu giây (`< µs`)** mà không cần mô-tơ cơ khí quay đĩa!
- **Module `TRM` (`Transmit/Receive Module`)** chính là **"cục trợ thính + loa mini + đồng hồ bấm giờ"** gắn sau lưng mỗi phần tử anten:
  - Lúc **phát (`TX`)**: `Attenuator` (chỉnh to/nhỏ biên độ) → `Phase Shifter b-bit` (làm trễ pha để bẻ góc tia) → **`PA` (`Power Amplifier`, thường dùng chip `GaN`/`GaAs`)** khuếch đại công suất mạnh đẩy ra anten.
  - Lúc **thu (`RX`)**: Tín hiệu yếu xìu từ bầu trời về phải chạy ngay vào **`LNA` (`Low Noise Amplifier`)** khuếch đại lên sạch sẽ trước khi qua `Phase Shifter` và `Attenuator` quay về bộ xử lý.
  - Ở mũi ngoài cùng là **`T/R Switch` hoặc `Circulator` ("ngã ba phân luồng giao thông")**: bảo vệ `LNA` mỏng manh khỏi bị công suất lớn của `PA` đốt cháy khi phát!

### 1.2. Bản chất vật lý & Bảng so sánh 3 hệ thống trụ cột tại Việt Nam

| Tiêu chí | **5G Massive MIMO (`n78`)** | **Radar Mảng pha `AESA` (`X-band`)** | **Thông tin Vệ tinh (`Ku`/`Ka-band`)** |
| :--- | :--- | :--- | :--- |
| **Tần số tiêu biểu** | `3.5 GHz` (băng `n78`: `3.4–3.6 GHz`) | `8–12 GHz` (điển hình `10 GHz`) | `Ku`: `12–18 GHz`; `Ka`: `20–30 GHz` |
| **Bước sóng $\lambda_0$** | **`85.65 mm`** | **`29.98 mm`** | **`24.98 mm`** (`12 GHz`) |
| **Chế độ / Phân cực** | `TDD`, **Phân cực chéo `±45°`** | Xung / FMCW, tuyến tính hoặc CP | `FDD`, **Phân cực tròn `RHCP/LHCP`** |
| **Số phần tử điển hình** | `64T64R` (vd `8×8×2` cổng hoặc mảng con `192` phần tử) | `256` đến `> 2000` phần tử TRM | `64` đến `> 1024` phần tử mảng phẳng (LEO/Starlink) |
| **Yêu cầu cốt lõi** | Tốc độ cao, đa người dùng, `|S21| < -20 dB`, `TARC < -10 dB` | Quét tia `< µs`, búp phụ cực thấp (`SLL < -25` đến `-35 dB`), công suất `GaN` | **`AR < 3 dB`**, suy hao cực nhỏ, ổn định nhiệt/độ ẩm |
| **Đơn vị Viettel liên quan** | **VHT** (Viettel High Tech) — trạm gNodeB `5G` | **VHT / VTX** — Radar cảnh giới & dẫn bắn | **VHT / VTX / Viettel Aerospace** |

### 1.3. Quy tắc phần cứng bắt buộc trong mảng pha: `d_max` (tránh Grating Lobe) & `Phase Shifter b-bit`

1. **Chống búp sóng giả (*Grating Lobe*) khi quét tối đa góc $\theta_{\max}$** *(ôn lại Bài 06)*:
   $$d_{\max} < \frac{\lambda_0}{1 + \sin|\theta_{\max}|}$$
   - Ví dụ **5G `n78` (`3.5 GHz`, $\lambda_0 = 85.65\text{ mm}$):** Quét `±45°` → $d_{\max} = \mathbf{50.18\text{ mm}}$; quét `±60°` → $d_{\max} = \mathbf{45.90\text{ mm}}$.
   - Ví dụ **Radar X-band (`10 GHz`, $\lambda_0 = 29.98\text{ mm}$):** Quét `±45°` → $d_{\max} = \mathbf{17.56\text{ mm}}$; quét `±60°` → $d_{\max} = \mathbf{16.07\text{ mm}}$.
   - Ví dụ **5G mmWave (`28 GHz`, $\lambda_0 = 10.71\text{ mm}$):** Quét `±60°` → $d_{\max} = \mathbf{5.74\text{ mm}}$ → *Đây là lý do thiết kế PCB RF ở mmWave cực kỳ chật chội và khó tản nhiệt!*

2. **Độ phân giải bộ dịch pha số `b-bit` (*Digital Phase Shifter*):**
   $$\Delta\phi_{\text{step}} = \frac{360^\circ}{2^b}$$
   - `3-bit` (8 trạng thái): bước `45.00°` (rẻ, nhưng sai số lượng tử pha lớn làm búp phụ vọt lên).
   - `4-bit` (16 trạng thái): bước `22.50°`.
   - `5-bit` (32 trạng thái): bước `11.25°`.
   - `6-bit` (64 trạng thái): bước **`5.625°`** (chuẩn phổ biến cho Radar `AESA` cao cấp!).

> **Giới hạn áp dụng:** Công thức `d_max` trên áp dụng cho **mảng tuyến tính đều quét 1 chiều trong không gian tự do** ở tần số cao nhất của băng thông (`f_max` — luôn kiểm tra ở `f_max` vì $\lambda_0$ nhỏ nhất!). Khi thiết kế thật còn phải chừa lề an toàn `5–10%` và kiểm tra *Active S11 / Scan Blindness* trên HFSS (`Master/Slave + Floquet Port`).

---

## 2. 3 kiến trúc Beamforming (Analog vs Digital vs Hybrid) & Công thức nhiễu chuỗi Friis

### 2.1. Ba cách "chỉnh góc tia" — Analog vs Digital vs Hybrid

Hãy ví như bạn có **64 bóng đèn** cần chỉnh độ sáng và độ trễ:
1. **Analog Beamforming (`1` chuỗi RF → bộ chia → `N` bộ dịch pha → `N` anten):**
   - **Hình dung:** 1 vòi nước lớn chia ra 64 ống phụ, mỗi ống gắn 1 van chỉnh pha riêng.
   - **Ưu điểm:** Rẻ nhất, ít ngốn điện nhất, chỉ cần **1 cặp `DAC/ADC` + `Mixer`**.
   - **Nhược điểm:** Tại 1 thời điểm chỉ hướng được **1 búp sóng duy nhất**; suy hao của bộ chia + bộ dịch pha cộng thẳng trước anten.
   - **Dùng ở:** Radar `AESA` cổ điển, truyền dẫn vệ tinh điểm–điểm.
2. **Digital Beamforming (`N` chuỗi RF đầy đủ → `N` anten):**
   - **Hình dung:** 64 máy bơm độc lập nối thẳng 64 vòi phun, máy tính muốn vẽ bao nhiêu chùm tia cũng được!
   - **Ưu điểm:** Tối đa số tia đồng thời (`MU-MIMO`), dễ sửa méo/chống nhiễu cực linh hoạt (*Null Steering*).
   - **Nhược điểm:** **Cực đắt, cực nóng, cực tốn điện** (mỗi anten phải nuôi 1 `DAC/ADC` + `Up/Down-Converter` riêng!).
   - **Dùng ở:** Trạm 5G Sub-6 cao cấp (khi `N` không quá khổng lồ hoặc ASIC tích hợp mạnh).
3. **Hybrid Beamforming (`K` chuỗi RF, với `K ≪ N` → mảng con dịch pha → `N` anten):**
   - **Hình dung:** Nhóm 64 vòi thành `K` tổ (ví dụ `8` tổ × `8` vòi): mỗi tổ có 1 máy tính điều khiển (`Digital`), bên trong tổ dùng các van pha rẻ tiền (`Analog`).
   - **Ưu điểm:** **Điểm cân bằng vàng!** Giữ được khả năng đa tia (`K` luồng dữ liệu đồng thời) trong khi giảm `4×–8×` số chip `DAC/ADC` đắt đỏ và công suất tiêu thụ.
   - **Dùng ở:** **Chuẩn phổ biến của 5G `64T64R` (mỗi `TRX` lái 1 mảng con 3 phần tử) & 5G mmWave `28 GHz`!**

### 2.2. Công thức nhiễu chuỗi thu Friis (*Cascaded Noise Figure*)

#### A. Hình dung đời thường (10 giây nhớ suốt đời!)
Hãy tưởng tượng bạn đi **thu âm tiếng thì thầm** từ xa:
- Tiếng thì thầm cực nhỏ (tín hiệu RF từ trạm phát cách vài km).
- Trước khi đến micro (**`LNA`**), nếu bạn nhét **1 tấm đệm mút dày** (**suy hao cáp / `T/R Switch`**) chặn trước micro → tiếng thì thầm bị bóp bé đi, tạp âm nền át mất. Micro có xịn đến mấy cũng **khuếch đại cả tạp âm**!
- Ngược lại, nếu bạn cho micro (`LNA`) **phóng đại tiếng thì thầm lên gấp 100 lần (`+20 dB`) trước**, rồi mới đi qua tấm đệm mút → tiếng đã to đùng rồi, bị giảm đi một chút cũng chẳng hề hấn gì!

#### B. Công thức chuẩn đại học & kỹ sư (Friis Noise Formula)
Với chuỗi thu gồm `M` tầng nối tiếp, tầng thứ `i` có **hệ số khuếch đại công suất tuyến tính** $G_i$ và **hệ số nhiễu tuyến tính** $F_i$:
$$F_{\text{tot}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \dots + \frac{F_M - 1}{G_1 G_2 \cdots G_{M-1}}$$

**Chuyển đổi bắt buộc giữa `dB` ↔ tuyến tính (*tuyệt đối KHÔNG cộng trừ thẳng `dB` trong công thức Friis!*):**
$$F_i = 10^{NF_i\,(\text{dB})/10}, \qquad G_i = 10^{G_i\,(\text{dB})/10}, \qquad NF_{\text{tot}}\,(\text{dB}) = 10\log_{10}(F_{\text{tot}})$$

**Quy tắc đặc biệt cho khối thụ động suy hao $L$ (`dB`)** (như cáp đồng trục, đường mạch Microstrip, `T/R Switch`, bộ lọc ở nhiệt độ phòng $T_0 = 290\text{ K}$):
$$G_{\text{thụ động}} = 10^{-L/10} = \frac{1}{L_{\text{lin}}}, \qquad F_{\text{thụ động}} = 10^{+L/10} = L_{\text{lin}} \implies NF_{\text{thụ động}} = L\,(\text{dB})$$

**Nhìn vào số hạng thứ nhất $F_1$ và mẫu số $G_1$:**
- Nếu có $L_1\text{ dB}$ suy hao đứng **trước `LNA`**: $F_1 = L_{1,\text{lin}}$ **AND** $G_1 = 1/L_{1,\text{lin}} < 1$ → mọi nhiễu của `LNA` và `Mixer` phía sau lại bị **NHÂN LÊN** bởi $L_{1,\text{lin}}$!
- Rút gọn thần tốc:
  $$F_{\text{tot}} = L_{1,\text{lin}} \cdot F_{\text{sau}} \implies \mathbf{NF_{\text{tot}}\,(\text{dB}) = L_1\,(\text{dB}) + NF_{\text{sau}}\,(\text{dB})}$$
- **Định luật vàng phòng Lab Viettel:** **`1 dB` suy hao đứng TRƯỚC `LNA` cộng thẳng đúng `+1.0 dB` vào `NF` toàn hệ thống thu!** (Kéo tụt tầm phủ sóng / độ nhạy máy thu ngay lập tức!)

> **Giới hạn áp dụng:** Công thức `NF_thụ động = L (dB)` chỉ đúng khi khối thụ động nằm ở **nhiệt độ chuẩn $T_0 = 290\text{ K}$ (~17 °C)**, phối hợp trở kháng `50 Ω` sạch sẽ và là **tuyến tính không méo**. Nếu tầng có tín hiệu mạnh gây bão hòa (`IIP3`/`P1dB`), phải xét thêm tạp âm xuyên điều chế (*IMD*).

---

## 3. 5 thông số MIMO 5G bắt buộc & 4 kỹ thuật giảm ghép hỗ cảm (Decoupling)

![5 thông số MIMO 5G gồm S11, S21, TARC, công thức ECC_S kèm cảnh báo đỏ, DG, MEG và 4 kỹ thuật giảm ghép hỗ cảm](./images/fig02_thong_so_MIMO_S21_ECC_DG_TARC_va_GiamGhepHoCam.png)

### 3.1. Hình dung đời thường
Khi bạn xếp **2 (hoặc 64) ăng-ten sát nhau** trong cùng 1 hộp nhỏ (như trên mặt bo điện thoại hoặc trạm 5G), chúng giống **2 người đứng sát cạnh nói chuyện**:
- **Ghép hỗ cảm (`|S21|`):** Người 1 nói, người 2 **nghe lọt tiếng** sang micro của mình. Càng bé càng tốt (**chuẩn `< -20 dB`**, tức lọt `< 1%` công suất!).
- **`ECC` (*Envelope Correlation Coefficient*):** Hai người đó có **chụp chung cùng 1 góc ảnh không**? Nếu 2 búp sóng y hệt nhau (`ECC ≈ 1`), bạn gắn 2 ăng-ten cũng **vô ích** như 1! Nếu 2 búp sóng hoàn toàn độc lập (`ECC ≈ 0`), lúc ăng-ten này rơi vào hõm fading thì ăng-ten kia vẫn thu căng đét!
- **`DG` (*Diversity Gain*):** Phần "lợi ích cộng thêm" (tối đa **`10 dB`**) khi có 2 kênh thu độc lập dự phòng cho nhau.
- **`TARC` (*Total Active Reflection Coefficient*):** Khác `|S11|` (chỉ bật 1 cổng, cổng kia nối tải `50 Ω`), **`TARC`** đo **phản xạ thật khi cả 2 cổng phát ĐỒNG THỜI** ở mọi góc lệch pha $\theta$! Nhiều ăng-ten có `|S11| = -15 dB` rất đẹp nhưng vừa phát đồng thời ngược pha ($\theta = 180^\circ$) thì `TARC` nhảy vọt vượt `-10 dB` làm **nóng `PA` và tụt công suất phát**!
- **`MEG` (*Mean Effective Gain*):** Đảm bảo 2 cổng thu **không bị "chân to chân nhỏ"** quá `3 dB` trong môi trường đa đường.

### 3.2. Bảng tổng hợp 5 công thức chuẩn & Giới hạn áp dụng

| # | Thông số | Công thức chuẩn (hệ 2 cổng đối xứng / tổng quát) | Ngưỡng chuẩn 5G / Viettel | Giới hạn & Bẫy chết người |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Cô lập cổng (`Isolation`)** | $\text{Iso}\,(\text{dB}) = -|S_{21}|\,(\text{dB})$ | **`|S21| < -20 dB`** *(tốt: `< -25 dB`)* | Chỉ đo ghép năng lượng qua cổng; **chưa chứng minh** 2 búp sóng độc lập! |
| **2** | **`ECC` từ tham số `S`** | $\mathrm{ECC}_S = \dfrac{|S_{11}^* S_{12} + S_{21}^* S_{22}|^2}{(1 - |S_{11}|^2 - |S_{21}|^2)(1 - |S_{22}|^2 - |S_{12}|^2)}$ | Sàn **`< 0.5`** *(5G tốt: **`< 0.1`** / `< 0.05`)* | **⚠ BẪY ĐỎ: CHỈ ĐÚNG KHI $\eta_{\text{rad}} > 85\%$!** Nếu hiệu suất thấp (FR-4 hao tổn nhiều), phải tính `ECC` từ **trường xa 3D (`Far-Field`)**! |
| **3** | **`DG` (Diversity Gain)** | $\mathrm{DG}\,(\text{dB}) = 10\sqrt{1 - \mathrm{ECC}^2}$ | **`≈ 10 dB`** *(tốt: `> 9.95 dB`)* | Nếu tính từ `ECC_S` bị ảo thấp thì `DG` cũng sẽ **ảo gần `10 dB`**! |
| **4** | **`TARC` (2 cổng)** | $\mathrm{TARC} = \sqrt{\dfrac{|S_{11}+S_{12}e^{j\theta}|^2 + |S_{21}+S_{22}e^{j\theta}|^2}{2}}$ | **`< -10 dB`** *(mọi góc $\theta \in [0^\circ, 360^\circ)$)* | Phải quét ĐỦ góc pha $\theta$ (vd `0°, 60°, 120°, 180°`); xem 1 góc `0°` dễ bị lừa! |
| **5** | **`MEG` (Mean Effective Gain)** | So sánh độ lợi trung bình trong môi trường fading 3D | **`|MEG₁ − MEG₂| < 3 dB`** | Cần tính/mô phỏng từ đồ thị 3D và phân bố góc tới `XPR` (môi trường trong/ngoài trời). |

> **Giải thích sâu bẫy `ECC_S` (câu tủ phỏng vấn Viettel!):**
> Công thức `ECC_S` được chứng minh từ định luật bảo toàn năng lượng với giả định **ăng-ten KHÔNG CÓ TỔN HAO ($\eta = 100\%$)**, tức toàn bộ công suất `1 - |S11|² - |S21|²` đều bức xạ ra không gian.
> Nếu bạn đặt 2 anten sát nhau trên vật liệu hao tổn cao khiến **`65%` năng lượng biến thành nhiệt** ($\eta = 35\%$), cả `|S11|` và `|S21|` đều trông nhỏ xíu (vì sóng đi sang cổng kia bị... đốt nóng mất dọc đường!), nên `ECC_S` cho ra con số **đẹp ảo** (`< 0.01`), trong khi `ECC` tính bằng tích phân **trường xa 3D (`Far-field`)**:
> $$\mathrm{ECC}_{FF} = \frac{\left|\iint_{4\pi} \vec{E}_1(\theta,\phi)\cdot \vec{E}_2^*(\theta,\phi)\,d\Omega\right|^2}{\iint_{4\pi} |\vec{E}_1|^2\,d\Omega \cdot \iint_{4\pi} |\vec{E}_2|^2\,d\Omega}$$
> có thể vọt lên `0.4–0.7` hoàn toàn trượt chuẩn!

### 3.3. 4 kỹ thuật giảm ghép hỗ cảm (*Decoupling*) kinh điển (xem Hình 2D)

1. **`DGS` (*Defected Ground Structure* — Xẻ khe mặt đất):** Khoét khe hình quả tạ / chữ U dưới lớp `GND` giữa 2 phần tử → tạo trở kháng cao (`L-C` cộng hưởng chắn) **cắt đứt dòng điện mặt đất** chạy từ anten 1 sang anten 2. *Giảm `|S21|` `6–15 dB`, rẻ, dễ gia công.*
   - **Cẩn thận:** Khe `DGS` sẽ làm **tăng bức xạ mặt sau (*Backlobe*)** và làm hỏng mạch số/RF đặt phía dưới khe!
2. **`Neutralization Line` (Dây trung hòa):** Mắc một đường dây đồng mảnh nối trực tiếp 2 phần tử bức xạ với độ dài sao cho mang một **dòng điện triệt tiêu `I_triệt` ngược pha `180°`** so với dòng ghép tự nhiên `I_ghép` → `I_ghép + I_triệt ≈ 0`. *Giảm `|S21|` `10–18 dB`, siêu gọn cho anten điện thoại.*
3. **`EBG / Metamaterial Wall` (Tường băng cấm điện từ):** Dựng 1–2 hàng ô cộng hưởng tuần hoàn (như nấm kim loại có via xuống đất hoặc vòng hở `SRR/CSRR`) ở giữa 2 phần tử → tạo "bức tường băng cấm" **chặn sóng bề mặt (*Surface Wave*)** chạy trên chất nền dày/`ε_r` cao. *Giảm `|S21|` `10–25 dB`, hợp mảng patch/AESA cao cấp.*
4. **Phân cực chéo `±45°` (*Slant Dual-Polarization* — CHUẨN VÀNG 5G VIETTEL!):** Đặt 2 phần tử **trực giao `90°` với nhau** ở góc `+45°` và `-45°` so với phương ngang:
   - **Tại sao chọn `±45°` thay vì đứng/ngang (`0°/90°`)?**
     1. Hai vector điện trường vuông góc `90°` → **cô lập phân cực tự nhiên rất cao (`> 25 dB`)** ngay cả khi đặt trùng một vị trí tâm!
     2. Trong đô thị phản xạ đa đường (tường nhà, mặt đường, xe cộ), thành phần sóng ngang (`H`) và dọc (`V`) suy hao khác nhau. Đặt **`±45°`** giúp **CẢ 2 cổng đều thu đều hỗn hợp `50% H + 50% V`**, từ đó **`|MEG₁ − MEG₂| ≈ 0 dB`** (cân bằng hoàn hảo!), không có cổng nào bị "thọt" tín hiệu!
     3. Với người dùng cầm điện thoại nghiêng ngẫu nhiên `30°–60°`, anten trạm `±45°` giảm thiểu rủi ro mất phối hợp phân cực (`PLF`).

---

## 4. Ví dụ tính toán mẫu chuẩn kỹ sư (Đã kiểm chứng 100% bằng Python)

### Ví dụ mẫu 1 (Trung bình → Thực chiến): Tính Friis Noise Figure chuỗi thu `TRM`
**Đề bài:** Một chuỗi thu `TRM` gồm 3 tầng:
- Tầng 1: Cáp đồng trục + `T/R Switch` có suy hao **`L₁ = 0.8 dB`** (trường hợp **Tốt**) hoặc **`L₁ = 4.0 dB`** (trường hợp **Kém**).
- Tầng 2: **`LNA`** có hệ số khuếch đại **`G₂ = 22.0 dB`**, hệ số nhiễu **`NF₂ = 1.1 dB`**.
- Tầng 3: **`Mixer / Downconverter`** có hệ số nhiễu **`NF₃ = 9.0 dB`**.

Hãy tính `NF_tot (dB)` cho: **(a) Tốt (`L₁ = 0.8 dB`)**, **(b) Kém (`L₁ = 4.0 dB`)**, và **(c) Đảo khối suy hao `4.0 dB` ra ĐẰNG SAU `LNA`** (`LNA → L₂ = 4.0 dB → Mixer`).

**Lời giải từng bước:**
1. **Đổi thông số `LNA` và `Mixer` sang tuyến tính:**
   $$G_2 = 10^{22.0/10} = \mathbf{158.49}, \qquad F_2 = 10^{1.1/10} = \mathbf{1.2882}, \qquad F_3 = 10^{9.0/10} = \mathbf{7.9433}$$
2. **(a) Trường hợp Tốt (`L₁ = 0.8 dB` trước `LNA`):**
   - $F_1 = 10^{+0.8/10} = 1.2023$, $G_1 = 10^{-0.8/10} = 0.8318$.
   - Áp dụng Friis:
     $$F_{\text{tot}} = 1.2023 + \frac{1.2882 - 1}{0.8318} + \frac{7.9433 - 1}{0.8318 \times 158.49} = 1.2023 + 0.3466 + 0.0527 = \mathbf{1.6015}$$
     $$NF_{\text{tot}} = 10\log_{10}(1.6015) = \mathbf{2.045\text{ dB}}$$
3. **(b) Trường hợp Kém (`L₁ = 4.0 dB` trước `LNA`):**
   - $F_1 = 10^{+4.0/10} = 2.5119$, $G_1 = 10^{-4.0/10} = 0.3981$.
   - Áp dụng Friis:
     $$F_{\text{tot}} = 2.5119 + \frac{1.2882 - 1}{0.3981} + \frac{7.9433 - 1}{0.3981 \times 158.49} = 2.5119 + 0.7241 + 0.1100 = \mathbf{3.3460}$$
     $$NF_{\text{tot}} = 10\log_{10}(3.3460) = \mathbf{5.245\text{ dB}}$$
   - **Kiểm tra định luật vàng:** $5.245 - 2.045 = \mathbf{+3.200\text{ dB}} = 4.0 - 0.8$ (chính xác từng mili-dB!).
4. **(c) Đảo suy hao `4.0 dB` ra SAU `LNA` (`LNA → L₂ = 4.0 dB → Mixer`):**
   - $F_{L2} = 2.5119$, $G_{L2} = 0.3981$.
   - Áp dụng Friis:
     $$F_{\text{tot}} = 1.2882 + \frac{2.5119 - 1}{158.49} + \frac{7.9433 - 1}{158.49 \times 0.3981} = 1.2882 + 0.0095 + 0.1100 = \mathbf{1.4078}$$
     $$NF_{\text{tot}} = 10\log_{10}(1.4078) = \mathbf{1.486\text{ dB}}$$
- **Bài học xương máu (nhớ mang đi phỏng vấn!):** Cùng cục suy hao `4.0 dB`, đặt **trước LNA** đẩy nhiễu lên **`5.25 dB`**, đặt **sau LNA** chỉ còn **`1.49 dB`** — chênh lệch tới **`3.76 dB`** (tương đương phải **tăng công suất phát trạm lên gấp 2.4 lần** chỉ để bù lại lỗi bố trí sai vị trí LNA!).

---

### Ví dụ mẫu 2 (Khớp 100% với Hình 2A–B): Đánh giá MIMO 2×2 tại `3.50 GHz`
**Đề bài:** Tại tần số tâm băng `n78` ($f_0 = 3.50\text{ GHz}$), đo VNA 2 cổng của một ăng-ten MIMO đối xứng thu được:
$$S_{11} = S_{22} = 0.14\angle(-110^\circ), \qquad S_{21} = S_{12} = 0.08\angle(+55^\circ)$$
Hãy tính: `|S11| (dB)`, `|S21| (dB)`, `ECC_S`, `DG (dB)` và `TARC (dB)` tại $\theta = 0^\circ, 60^\circ, 120^\circ, 180^\circ$.

**Lời giải từng bước:**
1. **Biên độ dB:**
   - $|S_{11}| = 20\log_{10}(0.14) = \mathbf{-17.08\text{ dB}}$ *(đạt `< -10 dB`!)*
   - $|S_{21}| = 20\log_{10}(0.08) = \mathbf{-21.94\text{ dB}}$ *(đạt `< -20 dB`!)*
2. **Tính `ECC_S` (giả sử $\eta > 85\%$ để minh họa; đo thật vẫn phải kiểm tra $\eta$!):**
   - $S_{11}^* = 0.14\angle(+110^\circ)$, $S_{21}^* = 0.08\angle(-55^\circ)$.
   - $S_{11}^* S_{12} = (0.14 \times 0.08)\angle(110^\circ + 55^\circ) = 0.0112\angle(165^\circ) = -0.010818 + j0.002899$.
   - $S_{21}^* S_{22} = (0.08 \times 0.14)\angle(-55^\circ - 110^\circ) = 0.0112\angle(-165^\circ) = -0.010818 - j0.002899$.
   - Cộng lại (phần ảo triệt tiêu nhau!):
     $$|S_{11}^* S_{12} + S_{21}^* S_{22}|^2 = |-0.021637|^2 = \mathbf{0.000468}$$
   - Mẫu số:
     $$(1 - 0.14^2 - 0.08^2)^2 = (1 - 0.0196 - 0.0064)^2 = (0.9740)^2 = \mathbf{0.948676}$$
   - Suy ra:
     $$\mathrm{ECC}_S = \frac{0.000468}{0.948676} = \mathbf{0.000493} \ll 0.5$$
3. **Tính `DG` (Diversity Gain):**
   $$\mathrm{DG} = 10\sqrt{1 - (0.000493)^2} = \mathbf{10.000\text{ dB}}$$
4. **Tính `TARC` tại 4 góc pha $\theta$** (với $e^{j\theta} = \cos\theta + j\sin\theta$, dùng $S_{11} = -0.04788 - j0.13156$ và $S_{21} = 0.04589 + j0.06553$):
   - $\theta = 0^\circ$: `TARC = 0.0661` → **`-23.60 dB`** *(tuyệt đẹp!)*
   - $\theta = 60^\circ$: `TARC = 0.1232` → **`-18.19 dB`** *(đạt!)*
   - $\theta = 120^\circ$: `TARC = 0.1919` → **`-14.34 dB`** *(đạt!)*
   - $\theta = 180^\circ$: `TARC = 0.2183` → **`-13.22 dB`** *(vẫn đạt `< -10 dB`, nhưng kém hơn góc `0°` tới **`10.4 dB`**!)*

> **Bẫy đổi đơn vị & ký hiệu hay sai:**
> 1. Quên dấu **liên hợp phức `*`** ở $S_{11}^*$ và $S_{21}^*$ khi tính `ECC_S` → sai pha tử số!
> 2. Quên **bình phương** ở tử số của `ECC_S` và quên lấy **`20·log10(...)`** (không phải `10·log10`!) khi đổi `TARC` ra `dB`!
> 3. Quên **bình phương** ở công thức `DG`: đúng là `10·sqrt(1 − ECC²)`, không phải `10·sqrt(1 − ECC)`.

---

## 5. Chiến lược CV 1 trang & Portfolio 5 trang Viettel 20 triệu (Ngân sách `< 1 triệu VNĐ`)

![Bản vẽ CV 1 trang kỹ sư RF Viettel 20 triệu, sơ đồ Portfolio 5 trang PDF và bảng đối chiếu CV 8 triệu vs 20 triệu](./images/fig03_ban_ve_CV_1_trang_va_Portfolio_5_trang_Viettel_20Tr.png)

### 5.1. Nguyên tắc sống còn của CV 20 triệu: **ĐỊNH LƯỢNG + VÒNG LẶP ĐÓNG**
Nhà tuyển dụng RF tại **Viettel (VHT / VTX)** mỗi ngày đọc hàng chục CV viết giống hệt nhau: *"Biết dùng HFSS, biết Altium, biết đo VNA, biết Python"*. Họ **loại ngay trong 10 giây**!
Họ săn lùng người **biết đóng trọn 1 vòng kỹ thuật khép kín** bằng số liệu thật:
$$\text{Mô phỏng (HFSS)} \longrightarrow \text{Layout RF (Altium)} \longrightarrow \text{Chế tạo Panel thật} \longrightarrow \text{Đo VNA (SOLT)} \longrightarrow \text{Giải thích \& Sửa lệch (0402)}$$

### 5.2. Khung mẫu CV 1 trang chuẩn Viettel (sẵn sàng copy điền tên thật!)

```markdown
# HỌ VÀ TÊN
**Kỹ sư Thiết kế Anten & RF (RF / Antenna Design Engineer)**
Hà Nội | SĐT: 09xx.xxx.xxx | Email: xxx@sis.hust.edu.vn
LinkedIn: linkedin.com/in/xxx | GitHub & Portfolio PDF: github.com/xxx/rf-portfolio (Kèm QR)

## MỤC TIÊU NGHỀ NGHIỆP
Ứng tuyển vị trí Kỹ sư Anten & Truyền sóng tại Viettel (VHT/VTX) — đóng góp vào thiết kế
mảng anten 5G Massive MIMO / Radar AESA nhờ nền tảng thực chiến trọn vòng HFSS → PCB Altium → VNA Lab.

## KỸ NĂNG CỐT LÕI
- **Mô phỏng 3D EM:** ANSYS HFSS 2020 R1 (FEM, Lumped/Wave Port, Master/Slave), IronPython 2.7 tự động hóa.
- **Thiết kế PCB RF:** Altium Designer (DXF 1:1, CPWG 50 Ω, Via Stitching, Keep-Out, Mạng Π 0402, Gerber).
- **Đo lường & Code:** VNA (SOLT, Port Extension, Live Smith Tuning), Python (rf_toolkit.py), phân tích Sim vs Meas.

## DỰ ÁN KỸ THUẬT TIÊU BIỂU (Ngân sách tự đầu tư < 1.000.000 VNĐ)

### 1. Anten phân cực tròn băng kép (Liang 2015 → Rogers RO4003C) & Tự động hóa HFSS
- Tái lập mẫu báo IEEE (Liang 2015) và chuyển đổi vật liệu sang Rogers RO4003C (h = 0.813 mm).
- Viết script **IronPython 2.7** tự dựng hình 3D tham số hóa và quét khe tối ưu, **giảm thời gian chạy mô phỏng ×5**.
- **Kết quả:** Đạt S11 < -15 dB và AR < 3 dB tại cả 2 băng mục tiêu; độ lệch tần so với tham chiếu gốc **Δf < 2%**.

### 2. Thiết kế Panel PCB RF 100×100 mm, Đo chuẩn Thru Line & Cứu sóng trên VNA Lab
- Ghép **3 mẫu anten + 1 đường chuẩn Thru 50 Ω (L = 40 mm)** trên 1 Panel 100×100 mm (CPWG 50 Ω, Via Stitching).
- Hiệu chuẩn VNA **SOLT** + **Port Extension**; dùng độ dốc pha ∠S21 của Thru Line tự giải **ε_reff thực tế** của lô FR-4.
- Xử lý lệch tần do vỏ nhựa bằng **Live Smith Tuning (kit Π 0402)**, kéo **S11 từ -9 dB xuống -21 dB** không cần đặt lại PCB.

### 3. Thư viện Python `rf_toolkit.py` & Thực nghiệm truyền sóng ESP32 / FPV ngoài sân trường
- Xây dựng bộ công cụ Python tính toán **Friis, Vedenski, Smith L-match, Friis NF, ECC/DG/TARC** kèm đồ thị tự động.
- Đo kiểm RSSI thực địa ở **2.44 GHz (ESP32)** và **5.8 GHz (FPV)** từ 2 m → 40 m không có buồng đo.
- Đối chiếu định lượng hiện tượng giao thoa đa đường 2 tia khớp mô hình **Vedenski** với sai số **< 2 dB**.

## HỌC VẤN & THÀNH TÍCH
- **Đại học Bách khoa Hà Nội (HUST)** — Kỹ thuật Điện tử – Viễn thông | GPA: 3.x / 4.0 | Tốt nghiệp: 202x
- **Ngoại ngữ:** TOEIC 750+ (Đọc hiểu thành thạo IEEE papers & datasheet RF / Rogers / Murata).
```

> **Gợi ý Portfolio 5 trang PDF (nhúng QR vào góc CV — `< 8 MB`, đặt tên `HoTen_RF_Antenna_Portfolio_2026.pdf`):**
> - **Trang 1:** Bìa & Tóm tắt 30 giây (3 KPIs đắt nhất + ảnh thật tấm Panel `100×100 mm` + bảng Sim vs Meas).
> - **Trang 2:** Dự án Liang 2015 `RO4003C` + đồ thị `S11/AR/Gain` + trích đoạn script IronPython HFSS.
> - **Trang 3:** Layout Altium `Panel 100×100 mm` (`CPWG 50 Ω`, Via, `Π 0402`, `Thru 40 mm`) + bảng giải `ε_reff`.
> - **Trang 4:** Ảnh chụp thật bàn đo VNA kê xốp `Foam` + Smith Chart trước/sau hàn `0402` + giải thích 6 nguyên nhân lệch Sim vs Meas.
> - **Trang 5:** Kiến trúc `rf_toolkit.py` + đồ thị RSSI sân trường `Friis vs Vedenski` + tầm nhìn ứng dụng lên 5G/AESA.

---

## 6. Bản đồ Top 15 câu hỏi phỏng vấn Viettel (VHT / VTX) & Kịch bản mẫu `STAR-RF`

![Bản đồ Top 15 câu hỏi phỏng vấn RF Viettel chia 4 cụm và khung trả lời 4 bước STAR-RF](./images/fig04_ban_do_15_cau_hoi_phong_van_Viettel_RF_20Tr.png)

### 6.1. Công thức trả lời vàng 4 bước **`STAR-RF`** (45–60 giây / câu)
- **`S` — Straight Conclusion (10 s):** Kết luận thẳng ngay câu đầu (*"Em chọn X / Không đạt vì Y"*). Tuyệt đối không mở bài dài dòng!
- **`T` — Theory & Physics (15 s):** Giải thích cơ chế vật lý + công thức chuẩn + **điều kiện giới hạn áp dụng** (đây là chỗ ăn điểm kỹ sư 20 triệu!).
- **`A` — Amount / Quantitative (15 s):** Mọi nhận xét đều **phải gắn số + đơn vị** (`dB`, `°`, `mm`, `ps`, `MHz`, `%`).
- **`R` — Real Lab Evidence (15 s):** Chốt hạ bằng **1 chi tiết thật từ dự án/bàn đo của bạn** (số trước → sau).

### 6.2. Hai kịch bản trả lời mẫu đạt điểm tuyệt đối

**Kịch bản mẫu A — *"Đo kiểm lại tải `50 Ω` sau khi Cal SOLT cần đạt gì? Nếu sờ tay vào vỏ cáp thấy `S11` nhảy thì sao?"***
- **`S`:** *"Sau Cal SOLT, đo lại tải `50 Ω` bắt buộc đạt **`S11 < -40 dB`**; còn nếu sờ vỏ cáp mà `S11` nhảy loạn xạ thì mạch đang dính lỗi **dòng vỏ cáp đồng trục (`Common-Mode Shield Current`)**."*
- **`T`:** *"Vì với anten mặt đất nhỏ (như IFA/Monopole không cân bằng), dòng hồi tiếp RF tràn ra mặt ngoài lớp giáp cáp, biến cả sợi cáp đo thành một phần của bức xạ."*
- **`A`:** *"Nếu không chặn, tần số có thể trôi **`50–150 MHz`** và hõm `S11` biến dạng **`5–10 dB`** khi đổi vị trí tay cầm."*
- **`R`:** *"Cách xử lý của em là kẹp **hạt Ferrite Choke (`Z > 500 Ω` tại băng đo)** sát ngay sau đầu nối SMA hoặc dùng **`λ/4 Sleeve Balun`**, và kê bo lên xốp `EPS (ε_r ≈ 1.03)` dày `> 15 cm`."*

**Kịch bản mẫu B — *"Khoảng cách phần tử mảng `X-band (10 GHz)` để quét `±60°` không bị Grating Lobe?"***
- **`S`:** *"Bắt buộc đặt **`d < 16.07 mm`** (thực tế em chọn tầm **`15.0 mm`** để chừa biên an toàn)."*
- **`T`:** *"Để không xuất hiện búp phụ bằng búp chính khi quét cực đại, phải thỏa $d < \lambda_0 / (1 + \sin|\theta_{\max}|)$ tại **tần số cao nhất** của băng."*
- **`A`:** *"Ở `10 GHz`, $\lambda_0 = 29.98\text{ mm}$ và $\sin 60^\circ = 0.866$, suy ra $d_{\max} = 29.98 / 1.866 = 16.07\text{ mm}$. Nếu vượt mốc này, búp sóng giả bắn sang hướng đối diện làm mù góc Radar."*
- **`R`:** *"Trên HFSS, sau khi chọn `d = 15 mm`, em dựng unit-cell **`Master/Slave + Floquet Port`** để kiểm tra thêm hiện tượng *Scan Blindness* (`Active S11`) ở góc quét `±60°`."*

---

## 7. Tổng kết nhanh & Cầu nối sang Bài kiểm tra Vòng 1

5 điểm cốt lõi bắt buộc mang vào phòng phỏng vấn Viettel (và bài kiểm tra tiếp theo):
1. **Kiến trúc `5G 64T64R / Radar AESA`:** `Baseband/FPGA → DAC/ADC → Up/Down-Converter → Mạng chia → TRM (ATT, Phase Shifter b-bit, PA, LNA, T/R Switch) → Mảng anten`; ưu tiên **Hybrid Beamforming** để cân bằng chi phí – điện năng – đa tia.
2. **Nhiễu chuỗi Friis:** **Luôn đổi `dB` → tuyến tính trước khi tính!** **`1 dB` suy hao trước `LNA` = cộng thẳng `+1 dB` vào `NF_tot`** — nên luôn phải đặt **`LNA` sát anten nhất có thể**.
3. **5 chỉ số MIMO 5G:** `|S21| < -20 dB`, `ECC < 0.5` *(tốt `< 0.1`)*, `DG = 10·√(1−ECC²) ≈ 10 dB`, `TARC < -10 dB` *(quét mọi góc $\theta$!)*, `|MEG₁ − MEG₂| < 3 dB`.
4. **Cảnh báo đỏ `ECC_S` & Chuẩn `±45°`:** `ECC_S` **chỉ đúng khi $\eta > 85\%$** (nếu $\eta$ thấp phải tính `ECC_FF` từ trường xa 3D!). Ăng-ten 5G Viettel dùng **phân cực chéo `±45°`** để đạt cô lập tự nhiên `> 25 dB` và cân bằng fading ngang/dọc.
5. **CV 1 trang + Portfolio 5 trang + `STAR-RF`:** Đừng kể lể "biết dùng", hãy ném **con số định lượng thật** (`RO4003C`, `Δf < 2%`, `Panel 100×100 mm`, `Thru ε_reff`, `0402: -9 → -21 dB`, `rf_toolkit.py`) và luôn trả lời theo cấu trúc **Kết luận thẳng → Bản chất vật lý → Con số → Bằng chứng Lab thật**.

👉 **Bây giờ, hãy mở ngay [Bai_12_DeKiemTra.md](./Bai_12_DeKiemTra.md)** và tự làm độc lập trong 45–60 phút (không nhìn lại giáo trình khi làm bài) để kiểm tra bản lĩnh sẵn sàng cho **Bài 13: SÁT HẠCH TỐT NGHIỆP VIETTEL 20 TRIỆU**!

---

## 8. 🩹 Góc Gỡ Rối & 3 Vũ Khí Cấp Hệ Thống Đánh Gục Hội Đồng Viettel

> **Dành riêng cho bạn sau Vòng 1 (`8.50 / 10.0`):** Bạn đã tính rất chuẩn Friis NF, `ECC_S / DG / TARC`, viết CV 20 triệu cực sắc và áp dụng tốt khung `STAR-RF`. Phần này băm nhỏ **3 lỗ hổng cấp hệ thống & thực chiến mảng pha** giúp bạn khóa chặt **10/10 tuyệt đối** trước khi bước vào vòng sát hạch Viettel!

![Góc gỡ rối Bài 12: 3 công thức hệ thống S_min, EIRP, G/T, 4 bước dựng Unit-Cell HFSS kèm Scan Blindness, ma trận Decoupling và cận trên ECC_S,max](./images/fix12_DoNhay_EIRP_GT_UnitCellHFSS_va_MaTranDecoupling.png)

### 8.1. Vũ khí #1: 3 Công thức Quyền lực cấp Hệ thống (5G / Radar / Vệ tinh)

#### A. Độ nhạy máy thu (`Receiver Sensitivity` / `MDS`)
- **Hình dung đời thường:** Giống mức tiếng nói **nhỏ nhất** bạn vẫn nghe rõ trong 1 căn phòng ồn. Phòng càng **yên tĩnh** (`NF` thấp), nói **chậm và hẹp** (băng thông `B` nhỏ), thì bạn nghe được người thì thầm ở càng xa!
- **Công thức chuẩn (tại nhiệt độ chuẩn $T_0 = 290\text{ K}$, mật độ tạp âm nhiệt nền $kT_0 = -174\text{ dBm/Hz}$):**
  $$S_{\min\,(\text{dBm})} = -174 + 10\log_{10}(B_{\text{Hz}}) + NF_{\text{tot,dB}} + \text{SNR}_{\min,\text{dB}}$$
- **Liên hệ tầm phủ sóng (Friis không gian tự do):** Giảm `NF_tot` đi $\Delta\text{ dB}$ → tăng tầm thu tối đa lên hệ số:
  $$\frac{R_{\text{mới}}}{R_{\text{cũ}}} = 10^{\Delta / 20}$$
- **Ví dụ kiểm chứng (khác đề Vòng 2):** Trạm 5G có $B = 20\text{ MHz} = 2\times 10^7\text{ Hz}$, $NF_{\text{tot}} = 3.5\text{ dB}$, yêu cầu $\text{SNR}_{\min} = 6.0\text{ dB}$:
  - $10\log_{10}(2\times 10^7) = 73.01\text{ dB-Hz}$.
  - $S_{\min} = -174 + 73.01 + 3.5 + 6.0 = \mathbf{-91.49\text{ dBm}}$.
  - Nếu tối ưu đầu thu giảm `NF` đi $\Delta = 2.0\text{ dB}$ (xuống `1.5 dB`): $S_{\min} = -93.49\text{ dBm}$, tầm phủ sóng không gian tự do tăng **$10^{2.0/20} = \mathbf{1.259}$ lần (`+25.9%`)**!

#### B. `EIRP` mảng chủ động `AESA / 5G 64T64R` (**Coi chừng bẫy `20 log10(N)`!**)
- **Hình dung đời thường:** 64 anh cầm 64 loa mini (`P_1PA` mỗi anh), lại **đứng đồng thanh hô cùng 1 hướng**!
  - Tổng công suất phát thật cộng lại tăng **`×N`** → `+10 log10(N)`.
  - Năng lượng gom vào búp sóng hẹp gấp `N` lần → Độ lợi mảng cũng tăng **`×N`** → `+10 log10(N)`.
  - **Cả hai nhân với nhau $\Rightarrow \times N^2 \Rightarrow \mathbf{+20\log_{10}(N)}$!**
- **Công thức chuẩn (mỗi phần tử có 1 PA riêng công suất $P_{1\text{PA}}$):**
  $$\text{EIRP}_{\text{dBm}} = P_{1\text{PA,dBm}} + \mathbf{20\log_{10}(N)} + G_{\text{elem,dBi}} - L_{\text{feed,dB}}$$
- **Giới hạn áp dụng:** Công thức này giả định các phần tử **đồng pha**, biên độ đều và **không có búp sóng giả (*Grating Lobe*)**; nếu mảng thụ động (chỉ **1 PA chung** ở đầu vào chia ra $N$ phần tử) thì công suất mỗi phần tử bị chia $N$ nên chỉ còn **`+10 log10(N)`**!
- **Ví dụ kiểm chứng:** Mảng `8×8` ($N = 64$), mỗi PA phát $P_{1\text{PA}} = +30.0\text{ dBm}$ (`1 W`), $G_{\text{elem}} = 5.0\text{ dBi}$, suy hao sau PA $L_{\text{feed}} = 1.5\text{ dB}$:
  - $20\log_{10}(64) = 36.12\text{ dB}$ *(kiểm tra chéo: tổng công suất $P_{\text{tot}} = 30 + 18.06 = 48.06\text{ dBm} = 64\text{ W}$; độ lợi mảng $\approx 5 + 18.06 = 23.06\text{ dBi}$)*.
  - $\text{EIRP} = 30.0 + 36.12 + 5.0 - 1.5 = \mathbf{69.62\text{ dBm}} = 10^{(69.62-30)/10} = \mathbf{9170\text{ W} \approx 9.17\text{ kW}}$!

#### C. Hệ số phẩm chất thu vệ tinh / Radar `G/T`
- **Hình dung đời thường:** `G/T` đo **"mắt tinh bao nhiêu trên độ ồn của kính"**. Anten thu to (`G_rx` lớn) mà bộ thu nóng/nhiễu (`T_sys` cao) thì vẫn khó bắt tín hiệu vệ tinh yếu xìu!
- **Công thức chuẩn:**
  $$G/T\ [\text{dB/K}] = G_{\text{rx,dBi}} - 10\log_{10}(T_{\text{sys}}), \qquad T_{\text{sys}} = T_A + T_0(F_{\text{tot}} - 1)$$
  *(với $T_0 = 290\text{ K}$, $F_{\text{tot}} = 10^{NF_{\text{tot,dB}}/10}$ — tuyệt đối đổi `dB` sang tuyến tính trước khi trừ 1!)*
- **Ví dụ kiểm chứng:** Thu vệ tinh `Ku-band` có $G_{\text{rx}} = 32.0\text{ dBi}$, nhiệt độ nhiễu anten hướng trời $T_A = 60\text{ K}$, $NF_{\text{tot}} = 1.8\text{ dB}$:
  - $F_{\text{tot}} = 10^{1.8/10} = 1.5136 \Rightarrow T_{\text{rx}} = 290 \times (1.5136 - 1) = \mathbf{148.93\text{ K}}$.
  - $T_{\text{sys}} = 60 + 148.93 = \mathbf{208.93\text{ K}} \Rightarrow 10\log_{10}(208.93) = 23.20\text{ dB-K}$.
  - $G/T = 32.0 - 23.20 = \mathbf{8.80\text{ dB/K}}$ *(càng lớn càng đắt giá!)*.

---

### 8.2. Vũ khí #2: 4 bước dựng `Unit-Cell` trên HFSS 2020 R1 & Ma trận chọn nhanh `Decoupling`

#### A. Băm nhỏ 4 bước mô phỏng mảng vô hạn (`Unit-Cell`) trên HFSS 2020 R1
Thay vì mô phỏng cả mảng `16×16` chạy cháy máy 2 ngày, kỹ sư RF Viettel dựng **chỉ 1 ô đơn vị** rồi "nhân bản ảo vô hạn" bằng 4 bước:
1. **Bước 1 — Dựng 1 ô đơn vị $d_x \times d_y$:** Vẽ chất nền, mặt đất, 1 phần tử anten + **`Lumped/Wave Port`** nuôi nó (đặt kích thước $d_x, d_y$ theo chuẩn `d_max` tránh Grating Lobe).
2. **Bước 2 — Gán 2 cặp biên tuần hoàn `Master / Slave`:** Trên **4 mặt tường đứng** của hộp khí (2 cặp đối diện trục X và trục Y), gán `Master` ↔ `Slave` và khai báo góc quét **$(\theta, \phi)$** để HFSS tự cộng độ lệch pha giữa các phần tử lân cận.
3. **Bước 3 — Gắn `Floquet Port` trên mặt nóc:** Đặt hộp khí cao cách mặt bức xạ tối thiểu **$\ge \lambda_0 / 2$**, gán `Floquet Port` trên đỉnh, bật **`De-embed`** kéo mặt phẳng pha về sát mặt anten, giữ tối thiểu **2 mode cơ bản `TE00` và `TM00`**.
4. **Bước 4 — Quét `Active S11(θ)` bắt góc `Scan Blindness`:** Sweep góc $\theta$ từ `-60° → +60°` (hoặc `0° → 70°`). Nếu xuất hiện **đỉnh nhọn vọt sát `0 dB`** (ví dụ ở `±56°` trên Hình `fix12`), đó là góc **`Scan Blindness` (mù quét)** — lúc này sóng bị **cộng hưởng dẫn truyền thành sóng bề mặt**, không thoát ra không gian được!
   - **Cách chữa nhanh:** Giảm khoảng cách `d`, giảm độ dày đế `h` hoặc giảm $\varepsilon_r$, hoặc khoan **hàng Via / khoang kim loại (*Cavity*)** bao quanh mỗi phần tử để cắt đứt sóng bề mặt.

#### B. Ma trận quyết định nhanh 4 kỹ thuật `Decoupling`

| Khoảng hở mép–mép $s/\lambda_0$ | Ràng buộc mặt đất `GND` | Kỹ thuật NÊN CHỌN | Mức giảm `|S21|` & Đánh đổi |
| :--- | :--- | :--- | :--- |
| **$s < 0.05\lambda_0$** *(bo IoT siêu chật)* | `GND` liền, không khoét | **`Neutralization Line`** *(dây trung hòa)* | Giảm `10–18 dB`; nhạy chiều dài `L`, băng hẹp |
| **$0.05\lambda_0 \le s \le 0.15\lambda_0$** *(gọn, rẻ)* | **Được phép** hở/khoét `GND` | **`DGS`** *(Defected Ground Structure)* | Giảm `6–15 dB`, cực rẻ; **tăng Backlobe** |
| **$0.15\lambda_0 < s \le 0.35\lambda_0$** *(PCB đa lớp)* | **CẤM** hở `GND` *(mạch số/cơ khí dưới)* | **`EBG / Metamaterial Wall`** | Giảm `10–25 dB`; tốn diện tích bề mặt |
| **Đồng vị trí** *(trạm 5G BTS)* | 2 cổng trực giao | **`Phân cực chéo ±45°` ★** | Cô lập **`> 25 dB`**, băng rộng, cân bằng `MEG` |

---

### 8.3. Vũ khí #3: Bẫy cận trên `ECC_S,max` & Chiến thuật `"3 giây xoay trục trung thực"`

#### A. Bất đẳng thức tam giác kiểm tra lỗi bấm máy `ECC_S` trong 5 giây
Áp dụng $|z_1 + z_2| \le |z_1| + |z_2|$ lên tử số công thức `ECC_S` (với mảng 2 cổng đối xứng $|S_{11}| = |S_{22}|$, $|S_{12}| = |S_{21}|$):
$$\mathrm{ECC}_{S,\max} = \frac{\left(2\,|S_{11}|\,|S_{21}|\right)^2}{\left(1 - |S_{11}|^2 - |S_{21}|^2\right)^2}$$
- **Ví dụ kiểm chứng (bắt bài ứng viên Vòng 1):** Cho `|S11| = -15 dB` (`0.1778`), `|S21| = -18 dB` (`0.1259`):
  - $1 - |S_{11}|^2 - |S_{21}|^2 = 1 - 0.0316 - 0.0158 = 0.9525$.
  - $\mathrm{ECC}_{S,\max} = \dfrac{(2 \times 0.1778 \times 0.1259)^2}{0.9525^2} = \dfrac{0.002005}{0.907310} = \mathbf{0.00221}$.
  - Ứng viên khai `ECC_S = 0.008` (> `0.00221`!) → **SAI KÉP:** vừa vi phạm điều kiện vật lý ($\eta = 35\% < 85\%$), vừa sai toán học!

#### B. Chiến thuật `"3 giây xoay trục trung thực"` khi gặp câu ngoài tủ phỏng vấn Viettel
Đừng bao giờ chém gió bịa số trước mặt Trưởng phòng RF Viettel! Hãy đi đúng 4 nhịp:
1. **Thừa nhận thẳng:** *"Phần chi tiết này em chưa tự tay làm thực tế trực tiếp."*
2. **Bám nguyên lý gốc:** *"Tuy nhiên xét từ bản chất vật lý (Maxwell / Friis / Smith / bảo toàn năng lượng), yếu tố quyết định sẽ là..."*
3. **Nêu đúng cách kiểm chứng:** *"Để chốt số chính xác, em sẽ dựng mô phỏng bằng HFSS (`Floquet / Eigenmode`) hoặc đo kiểm trên VNA `SOLT` / buồng đo không phản xạ."*
4. **Liên hệ kinh nghiệm gần nhất:** *"Ở dự án Panel `100×100 mm` / Liang 2015 trước đây, em từng xử lý bài toán tương tự bằng..."*

👉 **Sẵn sàng khóa điểm 10/10?** Mở ngay **[Bai_12_DeKiemTra_Vong2.md](./Bai_12_DeKiemTra_Vong2.md)** để chinh phục Vòng 2!
