# BÀI 11: CHẾ TẠO THẬT, ĐO VNA LAB (SOLT), SỬA LỆCH SIM VS MEAS BẰNG KIT 0402 & ỨNG DỤNG ĐỜI SỐNG THẬT
### *(Từ bản mô phỏng HFSS & file PCB Altium bước ra phòng Lab HUST, cứu sống ăng-ten ngay trên Smith Chart và thử nghiệm ngoài sân trường với ngân sách < 1 triệu VNĐ)*

> **Mục tiêu sau bài học:** Bạn sẽ cầm tay làm trọn vẹn bước cuối cùng của một **Kỹ sư Anten & Truyền sóng thực thụ (chuẩn lương 20 triệu tại Viettel)**: biết **hiệu chuẩn VNA (SOLT)** và **dời mặt phẳng tham chiếu (Port Extension)** chính xác từng picogiây, đọc vị **6 nguyên nhân** khiến kết quả đo lệch mô phỏng HFSS, **cứu sống ăng-ten bị lệch tần ngay trên bàn đo bằng 2 linh kiện 0402**, tuân thủ tuyệt đối **an toàn phòng Lab VNA**, và mang ăng-ten tự chế gắn lên **ESP32 (2.44 GHz) / FPV (5.8 GHz)** ra sân trường đo kiểm chứng đối chiếu **Friis – Vedenski**!

---

## MỤC LỤC BÀI HỌC
1. [Hiệu chuẩn VNA (SOLT) & Port Extension — "Trừ bì" và "Dời vạch xuất phát"](#1-hiệu-chuẩn-vna-solt--port-extension--trừ-bì-và-dời-vạch-xuất-phát)
2. [Chẩn đoán 6 "bệnh" kinh điển khiến đo VNA lệch mô phỏng HFSS](#2-chẩn-đoán-6-bệnh-kinh-điển-khiến-đo-vna-lệch-mô-phỏng-hfss)
3. [Cứu sống ăng-ten trên bàn VNA bằng kit Π 0402 (Live Smith Tuning)](#3-cứu-sống-ăng-ten-trên-bàn-vna-bằng-kit-π-0402-live-smith-tuning)
4. [Checklist an toàn & Cài đặt chuẩn khi đo VNA ở Lab HUST](#4-checklist-an-toàn--cài-đặt-chuẩn-khi-đo-vna-ở-lab-hust)
5. [Đưa ăng-ten ra đời sống thật (< 1 triệu VNĐ): ESP32 / FPV & Đối chiếu Friis – Vedenski](#5-đưa-ăng-ten-ra-đời-sống-thật--1-triệu-vnđ-esp32--fpv--đối-chiếu-friis--vedenski)
6. [Ba ví dụ tính toán & thực chiến mẫu (Đã kiểm chứng bằng Python)](#6-ba-ví-dụ-tính-toán--thực-chiến-mẫu-đã-kiểm-chứng-bằng-python)
7. [Tổng kết nhanh & Cầu nối sang bài kiểm tra](#7-tổng-kết-nhanh--cầu-nối-sang-bài-kiểm-tra)
8. [🩹 Góc Gỡ Rối & 3 Bí Kíp Phòng Lab VNA Đẳng Cấp Kỹ Sư Viettel](#8--góc-gỡ-rối--3-bí-kíp-phòng-lab-vna-đẳng-cấp-kỹ-sư-viettel)

---

## 1. Hiệu chuẩn VNA (SOLT) & Port Extension — "Trừ bì" và "Dời vạch xuất phát"

![Hiệu chuẩn VNA bằng bộ SOLT và dời mặt phẳng tham chiếu Port Extension](./images/fig01_hieu_chuan_VNA_SOLT_va_PortExtension.png)

### 1.1. Hình dung đời thường (cho người mới bắt đầu từ số 0)
- **Hiệu chuẩn SOLT giống nút `TARE (Trừ bì)` trên cân điện tử:**
  Giả sử bạn muốn cân 1 chiếc nhẫn vàng nặng `3.75 g`. Nếu đặt cả chiếc hộp gỗ nặng `200 g` lên cân rồi đọc `203.75 g`, con số đó vô nghĩa nếu bạn không biết trừ hộp! Máy đo **VNA (Vector Network Analyzer)** cũng vậy: tín hiệu phát ra phải chạy qua linh kiện nội bộ bên trong máy và **dài cả mét cáp đồng trục SMA** (có suy hao, có phản xạ, có trễ pha) rồi mới chạm vào bo PCB ăng-ten. Bộ chuẩn **SOLT** chính là 4 "quả cân mẫu" giúp máy VNA **tự trừ sạch hộp và dây cáp**, đưa **mặt phẳng tham chiếu (`Reference Plane`)** ra **đúng đầu cáp SMA**!
- **Port Extension giống "dời vạch xuất phát":**
  Sau khi nhấn SOLT, vạch xuất phát mới nằm ở **đầu nối SMA ở mép bo PCB**. Nhưng từ đầu SMA đi tới chân mạng phối hợp $\Pi$ (`0402`) còn có một **đoạn đường dẫn Microstrip/CPWG dài `1–3 cm`**. Sóng cao tần `2.44 GHz` đi qua `1.8 cm` đã bị **xoay pha gần nửa vòng Smith Chart**! Nếu bạn nhìn thẳng trở kháng ở đầu SMA để tính linh kiện `L/C`, bạn sẽ tính **sai bét dấu** (dung thành cảm, ngắn mạch thành hở mạch!). Tính năng **Port Extension (Electrical Delay)** trên VNA giúp bạn **"vô hình hóa" đoạn đường dẫn 50 Ω đó**, dời mặt phẳng đo tới **sát chân linh kiện `0402`**.

### 1.2. Bản chất vật lý & Công thức chuẩn kỹ sư

#### A. Bộ chuẩn SOLT & Mô hình sai số 12 tham số (trực quan)
Ở tần số cao (GHz), máy VNA 2 cổng bị **12 nguồn sai số tuyến tính** (6 cho chiều thuận, 6 cho chiều ngược): định hướng không hoàn hảo (*Directivity*), phản xạ cổng nguồn (*Source Match*), phản xạ cổng tải (*Load Match*), sai số theo dõi phản xạ (*Reflection Tracking*), sai số theo dõi truyền qua (*Transmission Tracking*), và xuyên âm (*Isolation/Crosstalk*).
Để máy tự giải hệ phương trình khử sai số, bạn lần lượt vặn **4 đầu chuẩn Cal Kit** vào đúng đầu cáp SMA (sau khi đã cài dải tần quét `Start–Stop`, số điểm đo `Points` và `IF Bandwidth`):

| Ký hiệu | Tên chuẩn | Trạng thái lý tưởng | Ý nghĩa thực tế |
| :---: | :--- | :--- | :--- |
| **S** | **Short** (Ngắn mạch) | $\Gamma = -1\ (180^\circ)$ | Phản xạ toàn bộ ngược pha — xác định mốc pha & tổn hao cáp |
| **O** | **Open** (Hở mạch) | $\Gamma = +1\ (0^\circ)$ | Phản xạ toàn bộ đồng pha (Cal Kit có sẵn mô hình tụ rìa $C_f$ để bù cực chuẩn) |
| **L** | **Load** (Tải `50 Ω`) | $\Gamma = 0\ (S_{11} \to -\infty)$ | Hấp thụ sạch sóng — xác định độ "sạch" (*Directivity*) của VNA. Đo lại tải `50 Ω` sau Cal phải đạt **$S_{11} < -40\text{ dB}$**! |
| **T** | **Thru** (Nối thẳng) | $S_{21} = 1\ (0\text{ dB})$ | Nối cổng 1 thẳng sang cổng 2 — khử suy hao truyền qua & lệch pha 2 cổng |

> **Giới hạn áp dụng:** Hiệu chuẩn SOLT chỉ giữ độ chính xác khi bạn **không thay đổi dải tần**, **không uốn bẻ mạnh cáp RF** sau khi Cal, và **không siết quá/thiếu lực** đầu SMA. Chỉ cần bẻ cong sợi cáp đo giá rẻ là pha tại `5.8 GHz` có thể nhảy `5°–15°` ngay!

#### B. Công thức Port Extension / Electrical Delay
Khi đoạn đường truyền `50 Ω` từ đầu SMA đến chân mạng $\Pi$ có chiều dài vật lý $\ell$ và hằng số điện môi hiệu dụng $\varepsilon_{reff}$:

1. **Bước sóng dẫn sóng trong mạch:**
   $$\lambda_g = \frac{c_0}{f \sqrt{\varepsilon_{reff}}}$$
2. **Thời gian trễ một chiều (thông số nhập vào ô `Electrical Delay` / `Port Extension` trên VNA):**
   $$\Delta t = \frac{\ell \sqrt{\varepsilon_{reff}}}{c_0}$$
3. **Góc xoay pha 1 chiều (truyền qua $S_{21}$):**
   $$\theta_{1\text{-chiều}} = -\beta \ell = -2\pi f \Delta t \ \text{(rad)} = -360^\circ \cdot f \cdot \Delta t$$
4. **Góc xoay pha 2 chiều (phản xạ $S_{11}$ — sóng đi tới rồi dội ngược về!):**
   $$\Delta\phi_{S_{11}} = -2\beta \ell = -4\pi f \Delta t \ \text{(rad)} = -720^\circ \cdot f \cdot \Delta t$$

**Giải thích ký hiệu & đơn vị:**
- $c_0 = 2.99792458 \times 10^8\ \text{m/s}$: Tốc độ ánh sáng trong chân không.
- $\ell$ (`m`): Chiều dài vật lý đường truyền `50 Ω` (cẩn thận đổi từ `mm` sang `m`: chia `1000`!).
- $\varepsilon_{reff}$ (không đơn vị): Hằng số điện môi hiệu dụng (tra lại từ Altium/HFSS ở Bài 10; trên FR-4 Microstrip `0.8 mm` thường `≈ 3.33`, trên CPWG thường `≈ 2.8–3.2`).
- $f$ (`Hz`): Tần số đo (đổi `GHz` sang `Hz`: nhân $10^9$!).
- $\Delta t$ (`s`, thường báo bằng **`ps`** = $10^{-12}\ \text{s}$): Thời gian trễ 1 chiều.
- **Bẫy chết người số 1:** Quên **hệ số `2`** khi tính pha phản xạ $S_{11}$! Sóng $S_{11}$ phải **chạy vào `ℓ` rồi chạy ra `ℓ` (tổng quãng đường `2ℓ`)** nên góc xoay pha trên Smith Chart là **`-2βℓ`** chứ không phải `-βℓ`!

**Mẹo vàng thực chiến ở phòng Lab (không cần đoán $\varepsilon_{reff}$!):**
Trên bo PCB có mạng $\Pi$ `0402`, hãy tạm **chưa hàn linh kiện nối tiếp** (tức là **chừa hở mạch `Open`** ngay trước chân mạng $\Pi$), bật đồ thị **Smith Chart** trên VNA, sau đó tăng dần giá trị **Port Extension / Electrical Delay (ps)** cho tới khi **toàn bộ vệt quét tần số gom gọn thành 1 chấm nằm sát điểm `Open` ($\Gamma = +1$, bên phải ngoài cùng)**! Lúc đó mặt phẳng tham chiếu đã "đáp chính xác tuyệt đối" lên chân mạng $\Pi$ (xem Hình 1b).

> **Giới hạn áp dụng:** Port Extension chỉ bù **đúng pha** (và một phần suy hao nếu máy có tính năng *Loss Compensation*). Nó giả định đoạn đường truyền đó **chuẩn `50 Ω` đều đặn, không có mối hàn cục thiếc hay chỗ bẻ góc gắt**. Nếu trên mạch dài có góc gắt hoặc trở kháng lệch hẳn `50 Ω`, kỹ sư RF chuyên nghiệp sẽ dùng bo **TRL / De-embedding** (cắt 1 đường chuẩn `Thru` giống hệt trên cùng tấm Panel Bài 10!).

---

## 2. Chẩn đoán 6 "bệnh" kinh điển khiến đo VNA lệch mô phỏng HFSS

![Bản đồ chẩn đoán 6 nguyên nhân khiến đo VNA lệch mô phỏng HFSS](./images/fig02_6_benh_lech_Sim_va_Meas_thuc_te.png)

### 2.1. Hình dung đời thường
Nếu bạn thiết kế ăng-ten trên HFSS đạt $S_{11} = -22\ \text{dB}$ đúng `2.44 GHz`, nhưng lúc cắm vào VNA ở phòng Lab nó lại tụt về `2.28 GHz` hoặc nhảy loạn xạ mỗi khi đụng tay, **đừng hoảng và đừng vội xóa file HFSS**! Hãy tưởng tượng bạn giống **bác sĩ khám bệnh**: nhìn dáng đường cong `S11` trên màn hình là bắt đúng ngay "bệnh nhân" đang dính 1 trong 6 lỗi dưới đây.

### 2.2. Bảng tra cứu nhanh 6 nguyên nhân & thuốc chữa chuẩn kỹ sư Viettel

| # | Nguyên nhân vật lý | Dấu hiệu nhận biết trên VNA | Cơ chế sâu & Cách khắc phục |
| :-: | :--- | :--- | :--- |
| **1** | **Sai số $\varepsilon_r$ FR-4 (`4.2–4.8`) & lớp sơn xanh Solder Mask** | Tần số cộng hưởng dịch nhẹ **±3% đến ±5%** (thường tụt xuống), suy hao tăng nhẹ. | Phôi FR-4 giá rẻ không kiểm soát chặt $\varepsilon_r$ (mô phỏng thường đặt `4.4`, lô hàng thật có thể lên `4.7`). Lớp **sơn xanh** dày `15–25 µm` ($\varepsilon_r \approx 3.5\text{–}4.0$) phủ lên đồng cũng kéo $\varepsilon_{reff}$ tăng thêm → tụt tần `1–2%`. **Chữa:** Quét tham số $\varepsilon_r \pm 0.3$ trước khi đặt mạch; với ăng-ten `> 5 GHz` nên mở bỏ sơn xanh (*Solder Mask Opening*) trên mặt bức xạ. |
| **2** | **Mối hàn SMA dư thiếc (*Solder Blob*)** | Hõm $S_{11}$ bị **nông hơn hẳn** (vd `-22 dB → -11 dB`), lệch pha về vùng điện dung trên Smith Chart. | Cục thiếc to ở chân tín hiệu SMA giống như **phình to bản cực tụ điện** ngay sát mặt đất → sinh ra **tụ ký sinh song song $C_p \approx 0.2\text{–}0.6\ \text{pF}$**. Tại `5.8 GHz`, tụ `0.4 pF` chỉ còn dung kháng `68 Ω` — làm méo sạch đường `50 Ω`! **Chữa:** Dùng dây hút thiếc + nhựa thông hút gọn, chỉ hàn đủ bám sáng bóng, tuyệt đối không để "cục tròn". |
| **3** | **Ảnh hưởng vỏ nhựa `ABS / PLA`** | Tần số cộng hưởng **tụt xuống `-3%` đến `-8%`** (vd `2.44 GHz → 2.28 GHz`, tức `-6.6%`). | Vỏ nhựa có $\varepsilon_r \approx 2.7\text{–}3.1$ nằm ngay trong **trường gần (*Near-Field*)** nơi đường sức điện trường $\vec{E}$ móc qua → sóng đi chậm lại, bước sóng ngắn đi → ăng-ten "tự thấy mình dài ra" → cộng hưởng ở tần thấp hơn! **Chữa:** Cho cả vỏ nhựa 3D vào HFSS mô phỏng, hoặc cố ý thiết kế cao hơn `+3%–5%` trước khi đóng vỏ, hoặc sửa bằng kit $\Pi$ `0402` (Mục 3). |
| **4** | **Hiệu ứng bàn tay / cơ thể người (*Hand Detuning*)** | Cầm tay gần ăng-ten là tần số **tụt mạnh** và hõm $S_{11}$ **bị tù, nông hẳn** (`-22 dB → -8 dB`). | Mô cơ thể người chứa nhiều nước ($\varepsilon_r \approx 40\text{–}55$, độ dẫn $\sigma$ cao) vừa làm tăng điện dung ký sinh vừa **hấp thụ năng lượng RF thành nhiệt** (giảm hiệu suất bức xạ $\eta_{\text{rad}}$ tụt thê thảm!). **Chữa:** Không chạm tay khi đo; trong sản phẩm thật phải giữ khoảng cách vùng bức xạ tới chỗ cầm tay ≥ `15 mm`. |
| **5** | **Dòng vỏ cáp đồng trục (*Common-Mode Shield Current*)** | **Sờ nhẹ vào vỏ sợi cáp đo (dù không chạm ăng-ten!) thì đường $S_{11}$ nhảy loạn xạ!** | Hay gặp nhất ở ăng-ten mặt đất nhỏ (IFA, Monopole, Dipole không cân bằng). Hãy ví nó như **ống nước bị rò**: dòng điện không chịu ở yên trong lõi cáp mà **chảy ngược ra mặt ngoài vỏ đồng trục**, biến cả sợi cáp đo thành **"một phần của ăng-ten"**! **Chữa:** Kẹp **hạt Ferrite Choke** (có trở kháng cao $Z > 500\ \Omega$ ở băng đo) ngay sát sau đầu SMA hoặc dùng ống **$\lambda/4$ Sleeve Balun**. |
| **6** | **Phản xạ bàn sắt / tường phòng Lab** | Đường $S_{11}$ xuất hiện **gợn sóng lăn tăn (*ripple*)**, búp sóng đo bị méo mạnh. | Sóng từ ăng-ten đập thẳng xuống mặt bàn kim loại/vỏ máy đo rồi dội ngược trở lại đầu thu, giao thoa cùng pha/ngược pha với sóng gốc. **Chữa:** Kê bo ăng-ten lên **khối xốp trắng `Foam` (EPS, $\varepsilon_r \approx 1.03$ — gần như không khí!) dày ≥ `15 cm`** (hoặc `> 1λ`), đặt cách xa thiết bị kim loại tối thiểu `0.5–1 m`. |

---

## 3. Cứu sống ăng-ten trên bàn VNA bằng kit Π 0402 (Live Smith Tuning)

![Cứu sống ăng-ten Wi-Fi 2.44 GHz trên Smith Chart bằng mạch Pi 0402](./images/fig03_cuu_song_anten_bang_kit_Pi_0402_tren_Smith.png)

### 3.1. Hình dung đời thường
Hãy coi việc phối hợp trở kháng trực tiếp trên bàn VNA (**Live Smith Tuning**) giống **bác sĩ phẫu thuật "mổ sống" theo màn hình siêu âm**:
- Bạn **không cần** mang bo PCB đi đặt xưởng lại tốn thêm 1 tuần và vài trăm nghìn đồng chỉ vì đóng vỏ nhựa bị tụt tần!
- Nhờ đã chừa sẵn **khung 3 pad chữ $\Pi$ (`0402`)** từ Bài 10, bạn chỉ việc đo điểm trở kháng thật của ăng-ten trên VNA → nhìn chấm đỏ đang nằm góc nào trên **Smith Chart** → hàn đúng **2 linh kiện bé xíu bằng hạt cát (`0402`)** để **"dắt" chấm đỏ đi 2 chặng ngắn nhất về trúng hồng tâm `50 Ω`**!

### 3.2. Quy tắc vàng "bất di bất dịch" khi chọn đường đi trên Smith Chart
Luôn nhớ quy tắc "người lái xe trên vòng tròn" (tính từ **phía ăng-ten quay về nguồn `50 Ω`**):
- **Nối tiếp (`Series`)** → đi theo **vòng tròn đẳng điện trở ($r = \text{const}$)**:
  - Thêm **Cuộn cảm nối tiếp (`+L`)**: đi **theo chiều kim đồng hồ** (kéo lên vùng `+jX`).
  - Thêm **Tụ điện nối tiếp (`+C`)**: đi **ngược chiều kim đồng hồ** (kéo xuống vùng `-jX`).
- **Song song xuống đất (`Shunt`)** → đi theo **vòng tròn đẳng điện dẫn ($g = \text{const}$)**:
  - Thêm **Tụ điện song song (`+C`)**: đi **theo chiều kim đồng hồ** (kéo xuống vùng dung dẫn `+jB`).
  - Thêm **Cuộn cảm song song (`+L`)**: đi **ngược chiều kim đồng hồ** (kéo lên vùng cảm dẫn `-jB`).

### 3.3. Công thức tính nhanh mạng chữ L (`Series @ Load → Shunt @ Source`)
Khi phần thực của tải đo được **$R_L < Z_0$** (ví dụ $R_L < 50\ \Omega$):
1. Tìm phần ảo tổng $X_{\text{tot}}$ để điểm trung gian $Z_B = R_L + j X_{\text{tot}}$ rơi đúng lên vòng tròn **$g = 1$** ($\text{Re}[1/Z_B] = 1/Z_0$):
   $$X_{\text{tot}} = \pm \sqrt{R_L (Z_0 - R_L)}$$
2. Tính phần tử **nối tiếp** sát ăng-ten:
   $$X_s = X_{\text{tot}} - X_L \qquad \Rightarrow \qquad \begin{cases} X_s > 0:\ L_s = \dfrac{X_s}{2\pi f_0} \\[6pt] X_s < 0:\ C_s = \dfrac{-1}{2\pi f_0 X_s} \end{cases}$$
3. Tính dung dẫn/cảm dẫn **song song** sát nguồn (`50 Ω`):
   $$B_p = -\operatorname{Im}\!\left(\frac{1}{R_L + j X_{\text{tot}}}\right) = \frac{X_{\text{tot}}}{R_L^2 + X_{\text{tot}}^2} \qquad \Rightarrow \qquad \begin{cases} B_p > 0:\ C_p = \dfrac{B_p}{2\pi f_0} \\[6pt] B_p < 0:\ L_p = \dfrac{-1}{2\pi f_0 B_p} \end{cases}$$

*(Ghi chú: Nếu $R_L > Z_0$, ta đảo thứ tự: đi **song song trước** trên vòng $g_L$ tới khi chạm vòng $r = 1$, rồi mới đi **nối tiếp** về tâm `50 Ω`! Bạn có thể kiểm chứng nhanh cả 2 nghiệm bằng hàm `l_match_network()` trong `tools/rf_toolkit.py`.)*

### 3.4. ⚠️ LUẬT SỐNG CÒN KHI MUA KIT LINH KIỆN `0402` CHO RF
Sinh viên rất hay ra chợ trời mua hộp tụ/cuộn cảm nguồn DC giá rẻ rồi thắc mắc sao hàn vào mạch RF lại "mất hút sóng"! Bắt buộc kiểm tra đúng 3 tiêu chuẩn sau:
1. **Cuộn cảm RF (`Inductor`):** Bắt buộc loại **High-Q RF** (*wirewound* hoặc *thin-film*, $Q > 40$ ở `2.4 GHz`) và có **Tần số tự cộng hưởng $SRF > 3 f_0$** (ví dụ đo `2.44 GHz` thì cần **`SRF > 7.3 GHz`**; đo `5.8 GHz` cần **`SRF > 17.4 GHz`**!). Lý do: vượt qua `SRF`, điện dung ký sinh giữa các vòng dây thắng thế khiến cuộn cảm **biến thành tụ điện**!
2. **Tụ điện RF (`Capacitor`):** Bắt buộc điện môi gốm **`NP0 / C0G`** (tổn hao cực thấp, dung sai nhỏ `±0.05 pF` hoặc `±0.1 pF`, ổn định nhiệt tuyệt đối).
3. **TUYỆT ĐỐI CẤM:** Dùng tụ **`X7R / X5R / Y5V`** hoặc cuộn cảm lọc nguồn DC (*ferrite chip inductor*) trong đường phối hợp RF — ở tần số GHz chúng biến thành điện trở nướng chín công suất phát!

---

## 4. Checklist an toàn & Cài đặt chuẩn khi đo VNA ở Lab HUST

Máy VNA trong phòng thí nghiệm Đại học Bách Khoa Hà Nội (hay Viettel) có giá từ **300 triệu đến vài tỷ đồng**. Một phút bất cẩn có thể nướng cháy cổng đo (thay thế tốn hàng trăm triệu!). Trước khi chạm tay vào máy, hãy thuộc lòng bảng kiểm 6 điểm sau:

| STT | Hạng mục kiểm tra | Giá trị / Hành động bắt buộc | Vì sao? |
| :-: | :--- | :--- | :--- |
| **1** | **Chống tĩnh điện (ESD)** | Đeo **vòng tay tiếp đất ESD**, chạm tay vào khung kim loại bàn đo trước khi chạm đầu SMA. | Tia lửa tĩnh điện từ áo len/ghế nhựa (vài kV) có thể đánh thủng bộ trộn/LNA cực nhạy trong cổng VNA ngay lập tức! |
| **2** | **Cấm cắm nguồn phát vào VNA** | **Không bao giờ** cấp nguồn DC hoặc cắm trực tiếp mạch đang phát công suất mạnh (PA / VTX FPV) vào cổng VNA vượt mức **tối đa `+20 dBm` đến `+27 dBm`** (xem đúng nhãn ghi sát cổng máy!). | Quá công suất phá hủy hoàn toàn bộ suy hao và đầu thu bên trong máy! Nếu bắt buộc đo mạch có khuếch đại, phải nối qua bộ suy hao (*Attenuator*) công suất phù hợp. |
| **3** | **Lực siết SMA đúng chuẩn** | Dùng **cờ-lê lực (*Torque Wrench*) `0.9 N·m` (`8 in·lb`)** cho đầu SMA (chỉ xoay vòng ren lục giác bên ngoài, **không xoay phần thân cáp!**). | Siết lỏng → số đo nhảy loạn & sai pha. Siết quá tay → hỏng ren mạ vàng, tụt độ chính xác Cal Kit. Xoay thân cáp → xước kim đồng trục trung tâm (*center pin*). |
| **4** | **Kiểm tra trước khi vặn đầu chuẩn** | Nhìn mắt thường (hoặc kính lúp) xem kim trong cổng SMA có **cong, lệch tâm hay dính bụi đồng** không. | Một kim cái bị rộng hoặc kim đực cong sẽ phá hỏng luôn cả đầu cắm của bộ Cal Kit (bộ Cal Kit riêng lẻ đã có giá vài chục triệu!). |
| **5** | **Cài đặt quét trên VNA** | `Number of Points`: **`401` – `1001` điểm** (đủ bắt đỉnh cộng hưởng hẹp mà quét không quá chậm). `IF Bandwidth (IFBW)`: **`1 kHz` – `3 kHz`** khi đo tinh; **`10 kHz`** khi đang tinh chỉnh Live Smith cho mượt. | `IFBW` càng nhỏ → sàn nhiễu càng thấp, đo hõm `-30 dB` càng chuẩn nhưng quét chậm hơn; `Points` quá ít có thể "nhảy cóc" qua đúng đỉnh cộng hưởng hẹp! |
| **6** | **Lưu dữ liệu chuẩn kỹ sư** | Xuất đủ cả **file `.s1p` / `.s2p` (Touchstone)** lẫn **ảnh chụp màn hình PNG** và ghi chép rõ điều kiện đo (có vỏ nhựa không, có kê xốp không, `Port Extension = ? ps`). | File `.s1p` giúp bạn chồng trực tiếp đường **Đo thật** lên đường **HFSS** để viết báo cáo đồ án hoặc báo cáo dự án Viettel cực chuyên nghiệp! |

---

## 5. Đưa ăng-ten ra đời sống thật (< 1 triệu VNĐ): ESP32 / FPV & Đối chiếu Friis – Vedenski

![Đưa ăng-ten tự chế ra đời sống thật trên ESP32 và FPV, đối chiếu Friis và Vedenski](./images/fig04_thu_nghiem_doi_song_ESP32_FPV_va_doi_chieu_Friis.png)

### 5.1. Hình dung đời thường
Một tấm PCB ăng-ten đo đạt $S_{11} = -30\ \text{dB}$ trên VNA vẫn chưa chứng minh được nó **bức xạ giỏi** (lỡ đâu nó chỉ biến điện thành nhiệt như cục điện trở `50 Ω` thì sao?!). Để "nghiệm thu bằng mắt thấy tai nghe" mà **không cần thuê buồng không phản xạ (Anechoic Chamber)** đắt đỏ, kỹ sư trẻ có thể mang ăng-ten ra **sân trường trống** thử thẳng với bo **ESP32 (`2.44 GHz`, ~100k VNĐ)** hoặc **bộ FPV (`5.8 GHz`)**!

### 5.2. Quy trình thực chiến 4 bước gọn trong `< 1 triệu VNĐ`

1. **Bước 1 — Đấu nối ăng-ten ngoài lên ESP32 (2.44 GHz) hoặc FPV (5.8 GHz):**
   - Trên module **ESP32** có sẵn cả ăng-ten PCB zic-zac lẫn ổ cắm `u.FL / IPEX`, hãy dùng mỏ hàn nhiệt nhả con **điện trở `0 Ω` (cỡ 0402)** đang nối sang nhánh PCB zin rồi **hàn xoay sang nhánh `u.FL`**, sau đó cắm dây **pigtail `u.FL → SMA`** nối vào ăng-ten tự chế của bạn (xem Hình 4.1).
   - **⚠ CẢNH BÁO ĐỎ VỚI FPV 5.8 GHz:** **TUYỆT ĐỐI CẤM cấp nguồn cho bộ phát hình VTX khi chưa vặn ăng-ten (hoặc tải `50 Ω`)!** Công suất phát `200–1000 mW` bị phản xạ `100%` quay ngược về tầng khuếch đại PA sẽ làm cháy IC phát chỉ sau **vài giây**.

2. **Bước 2 — Thiết lập sân đo trường xa tối thiểu (tránh vật cản phản xạ):**
   - Chọn sân trường hoặc bãi cỏ rộng thoáng, cách xa tường bê tông, hàng rào sắt và ô tô.
   - Đặt cả **Tx** và **Rx** lên chân máy ảnh/ghế nhựa cao **$h_t = h_r = 1.5\ \text{m}$** (tránh sắt!).
   - Kiểm tra điều kiện **trường xa (Far-Field)**:
     $$R \ge \max\!\left(\frac{2D^2}{\lambda_0},\ 10\lambda_0\right)$$
     *(Trong đó $D$ là kích thước lớn nhất của ăng-ten, $\lambda_0 = c_0 / f_0$.)*
   - Dưới chân Tx đặt **bàn xoay lười (lazy-susan)** dán thước đo góc đánh dấu sẵn **mỗi `15°`** (`0°, 15°, 30°, ..., 345°`).

3. **Bước 3 — Đo búp sóng gần đúng & So sánh với ăng-ten zin:**
   - Cứ xoay Tx đúng `15°`, đợi `2–3 giây` (tránh người đứng chắn giữa 2 ăng-ten!), đọc giá trị **`RSSI (dBm)`** trung bình trên Rx (điện thoại chạy app WiFi Analyzer hoặc 1 bo ESP32 thứ 2 in Serial).
   - Thay **ăng-ten zin** bằng **ăng-ten Patch/Yagi tự chế** ở đúng vị trí đó và đo lặp lại y hệt để tính **độ lợi tương đối**:
     $$\Delta G_{\text{đo}} \approx \text{RSSI}_{\text{tự chế}}(0^\circ) - \text{RSSI}_{\text{zin}}(0^\circ)\ \text{(dB)}$$
   - Như Hình 4.3, ăng-ten Patch tự chế hướng thẳng `0°` mạnh hơn ăng-ten PCB zin tới **`+4.7 dB`** (gấp gần **3 lần công suất** truyền về phía trước!).

4. **Bước 4 — Đo `RSSI (dBm)` theo khoảng cách & Giải thích hiện tượng "nhấp nhô":**
   - Đi lùi dần từ `2 m` đến `40 m` và ghi lại `RSSI (dBm)`, vẽ chồng lên đường lý thuyết **Friis (không gian tự do)**:
     $$P_{rx,\text{Friis}}\ (\text{dBm}) = P_{tx} + G_{tx} + G_{rx} - L_{\text{sys}} - 20\log_{10}\!\left(\frac{4\pi d}{\lambda_0}\right)$$
   - Bạn sẽ thấy các điểm đo **KHÔNG nằm thẳng tắp** trên đường Friis mà **nhấp nhô lên – xuống thành đỉnh và hõm cực sâu**! Đó chính là hiện tượng **giao thoa 2 tia (mô hình Vedenski ở Bài 8)**: sóng trực tiếp $d_1$ cộng pha hoặc triệt tiêu pha với **sóng phản xạ mặt đất $d_2$**:
     $$d_1 = \sqrt{d^2 + (h_t - h_r)^2}, \qquad d_2 = \sqrt{d^2 + (h_t + h_r)^2}$$
     Khi hiệu đường đi $\Delta d = d_2 - d_1$ (cộng thêm pha đổi dấu $\approx 180^\circ$ khi phản xạ đất) khiến 2 tia **ngược pha**, tín hiệu hụt sâu `10–25 dB` ngay dù chỉ bước đi thêm vài bước chân!

---

## 6. Ba ví dụ tính toán & thực chiến mẫu (Đã kiểm chứng bằng Python)

### Ví dụ 1 (Siêu dễ → Trung bình): Tính thông số Port Extension cho bo FR-4
**Đề bài:** Một bo ăng-ten Wi-Fi **`f₀ = 2.44 GHz`** trên đế **FR-4 2 lớp mỏng** ($h = 0.8\ \text{mm}$, $\varepsilon_r = 4.4$). Đường Microstrip `50 Ω` từ đầu nối SMA tới chân đầu tiên của mạng phối hợp $\Pi$ có chiều dài **$\ell = 18.0\ \text{mm}$**. Tính bề rộng đường $W_{50}$, hằng số điện môi hiệu dụng $\varepsilon_{reff}$, thời gian trễ $\Delta t$ cần nhập vào VNA và góc xoay pha 2 chiều $\Delta\phi_{S_{11}}$ nếu quên bật Port Extension.

**Lời giải chi tiết:**
- **Bước 1:** Theo công thức Hammerstad–Jensen (đã kiểm chứng bằng `rf_toolkit.microstrip_width(50, 4.4, 0.8)`):
  $$W_{50} = \mathbf{1.53\ \text{mm}}, \qquad \varepsilon_{reff} = \mathbf{3.3302}$$
- **Bước 2:** Bước sóng dẫn sóng trong đường truyền:
  $$\lambda_g = \frac{c_0}{f_0 \sqrt{\varepsilon_{reff}}} = \frac{2.99792458 \times 10^8}{2.44 \times 10^9 \times \sqrt{3.3302}} = \mathbf{67.33\ \text{mm}}$$
  *(Nhận xét: $\ell / \lambda_g = 18.0 / 67.33 = 0.267$, tức hơn 1/4 bước sóng — xoay gần nửa vòng Smith Chart!)*
- **Bước 3:** Thời gian trễ 1 chiều cần nhập vào ô `Port Extension` / `Electrical Delay`:
  $$\Delta t = \frac{\ell \sqrt{\varepsilon_{reff}}}{c_0} = \frac{0.018 \times \sqrt{3.3302}}{2.99792458 \times 10^8} = 1.0957 \times 10^{-10}\ \text{s} = \mathbf{109.57\ \text{ps}}$$
- **Bước 4:** Góc xoay pha 1 chiều và 2 chiều ($S_{11}$):
  $$\theta_{1\text{-chiều}} = -360^\circ \cdot f_0 \cdot \Delta t = -360^\circ \cdot (2.44\times 10^9)\cdot (1.0957\times 10^{-10}) = \mathbf{-96.25^\circ}$$
  $$\Delta\phi_{S_{11}} = 2 \times \theta_{1\text{-chiều}} = \mathbf{-192.49^\circ} \quad (\text{tương đương } \mathbf{+167.51^\circ})$$

> **Bài học rút ra:** Nếu quên bật Port Extension, điểm hở mạch `Open` (`0°`) ngay trước mạng $\Pi$ sẽ bị văng sang góc **`+167.5°`**, trông **gần giống hệt một cái ngắn mạch `Short` (`180°`)**!

---

### Ví dụ 2 (Trung bình → Thực chiến): Cứu sống ăng-ten Wi-Fi trên Smith Chart bằng 2 linh kiện `0402`
**Đề bài:** Sau khi lắp vào vỏ nhựa ABS, ăng-ten Wi-Fi `2.44 GHz` bị tụt tần về `2.28 GHz`. Đo lại trên VNA **sau khi đã bật Port Extension** tại **`f₀ = 2.44 GHz`**, được trở kháng **$Z_{\text{ant}} = 28 - j36\ \Omega$** (đúng ca phẫu thuật trên Hình 3). Hãy:
a) Tính $|\Gamma|$, $S_{11}\text{ (dB)}$, `VSWR` và % công suất bị phản xạ.
b) Thiết kế mạch phối hợp 2 linh kiện (nối tiếp sát ăng-ten + song song sát nguồn) kéo về `50 Ω`, chọn linh kiện chuẩn `E24` và kiểm tra lại $S_{11}$ sau khi lắp linh kiện thực tế.

**Lời giải chi tiết:**
- **a) Thông số trước phối hợp:**
  $$\Gamma = \frac{Z_{\text{ant}} - Z_0}{Z_{\text{ant}} + Z_0} = \frac{(28 - j36) - 50}{(28 - j36) + 50} = \frac{-22 - j36}{78 - j36}$$
  $$|\Gamma| = \frac{\sqrt{(-22)^2 + (-36)^2}}{\sqrt{78^2 + (-36)^2}} = \frac{\sqrt{1780}}{\sqrt{7380}} = \mathbf{0.4911} \quad (\angle\Gamma = -96.65^\circ)$$
  $$S_{11} = 20\log_{10}(0.4911) = \mathbf{-6.18\ \text{dB}}, \qquad VSWR = \frac{1+0.4911}{1-0.4911} = \mathbf{2.93}$$
  $$\text{Tỷ lệ công suất phản xạ} = |\Gamma|^2 = (0.4911)^2 = \mathbf{24.12\%} \quad (\text{gần 1/4 công suất bị dội ngược!})$$

- **b) Thiết kế mạch chữ L (`Series @ Load → Shunt @ Source`, vì $R_L = 28 < 50\ \Omega$):**
  1. Phần ảo tổng tại điểm trung gian $B$ (nằm trên vòng tròn $g = 1$):
     $$X_{\text{tot}} = \pm\sqrt{R_L (Z_0 - R_L)} = \pm\sqrt{28 \times (50 - 28)} = \pm\sqrt{616} = \mathbf{\pm 24.82\ \Omega}$$
  2. **Chọn nghiệm 1 ($X_{\text{tot}} = +24.82\ \Omega$ → cấu trúc thông thấp `Series L + Shunt C`, rất lợi cho lọc hài Wi-Fi!):**
     $$X_s = +24.82 - (-36) = \mathbf{+60.82\ \Omega} \implies L_s = \frac{60.82}{2\pi \cdot 2.44\times 10^9} = \mathbf{3.967\ \text{nH}}$$
     $$B_p = \frac{+24.82}{28^2 + 24.82^2} = \mathbf{+17.73\ \text{mS}} \implies C_p = \frac{0.01773}{2\pi \cdot 2.44\times 10^9} = \mathbf{1.156\ \text{pF}}$$
     *(Ghi chú kỹ sư: Nghiệm 2 là $L_s = 0.729\ \text{nH}$ + $L_p = 3.679\ \text{nH}$ kém thực tế hơn vì `0.73 nH` quá bé, dễ bị sai số đường đồng/pad hàn nuốt trọn!)*
  3. **Chọn giá trị chuẩn RF `E24` cỡ `0402`:**
     - **$L_s = \mathbf{3.9\ \text{nH}}$** (High-Q RF, $SRF > 7.3\ \text{GHz}$)
     - **$C_p = \mathbf{1.2\ \text{pF}}$** (gốm `NP0/C0G`, sai số `±0.05–0.1 pF`)
     - Pad song song phía ăng-ten trong khung $\Pi$: **để trống (`NC`)**.
  4. **Kiểm tra ngược với linh kiện `E24` thực tế (`3.9 nH` / `1.2 pF`) tại `2.44 GHz`:**
     - $Z_B = (28 - j36) + j(2\pi \cdot 2.44\times 10^9 \cdot 3.9\times 10^{-9}) = 28 + j23.79\ \Omega$
     - $Y_C = \dfrac{1}{Z_B} + j(2\pi \cdot 2.44\times 10^9 \cdot 1.2\times 10^{-12}) = 0.02074 + j0.00077\ \text{S}$
     - **$Z_{\text{in}} = 1 / Y_C = \mathbf{48.15 - j1.80\ \Omega}$**
     - **$S_{11} = \mathbf{-31.60\ \text{dB}}$**, **`VSWR = 1.05`**, băng thông `S11 ≤ -10 dB` phủ trọn **`2.356–2.531 GHz` (`176 MHz`)** — ôm kín toàn bộ băng Wi-Fi `2.400–2.484 GHz`!

---

### Ví dụ 3 (Câu hỏi phỏng vấn Viettel): Thiết lập khoảng cách đo trường xa ngoài sân
**Đề bài:** Bạn mang một ăng-ten Patch nhỏ (`D = 6.0 cm`) phát từ ESP32 (`f₀ = 2.44 GHz`) ra sân trường đo búp sóng gần đúng. Hỏi cần đặt Rx cách Tx tối thiểu bao nhiêu mét?

**Lời giải chi tiết:**
- Bước sóng không gian tự do:
  $$\lambda_0 = \frac{c_0}{f_0} = \frac{2.99792458\times 10^8}{2.44\times 10^9} = 0.1229\ \text{m} = \mathbf{12.29\ \text{cm}}$$
- Theo công thức Fraunhofer:
  $$\frac{2D^2}{\lambda_0} = \frac{2 \times (0.06)^2}{0.1229} = \mathbf{0.0586\ \text{m}} = \mathbf{5.86\ \text{cm}}$$
- **Bẫy phỏng vấn kinh điển!** Với ăng-ten nhỏ ($D < \lambda$), công thức $2D^2/\lambda$ chỉ ra `5.9 cm` — **quá gần** (vẫn nằm giữa vùng trường gần cảm ứng!). Do đó kỹ sư luôn áp dụng **luật ghép an toàn**:
  $$R \ge \max\!\left(\frac{2D^2}{\lambda_0},\ 10\lambda_0\right) = \max(0.059\ \text{m},\ \mathbf{1.23\ \text{m}})$$
  **Kết luận:** Trong thực tế ngoài sân trường, chọn khoảng cách **$R = 3.0\text{–}5.0\ \text{m}$** vừa đảm bảo sạch trường xa, vừa giữ tín hiệu RSSI khỏe dễ đọc (tránh lọt xuống nền nhiễu)!

---

## 7. Tổng kết nhanh & Cầu nối sang bài kiểm tra

| Kiến thức trụ cột | Con số / Từ khóa "nằm lòng" |
| :--- | :--- |
| **SOLT Calibration** | Short (`-1`), Open (`+1`), Load `50 Ω` (`0`, kiểm tra sau Cal `< -40 dB`), Thru (`S21=0 dB`) |
| **Port Extension** | $\Delta t = \ell\sqrt{\varepsilon_{reff}}/c_0$ (1 chiều) và $\Delta\phi_{S_{11}} = -4\pi f \Delta t$ (**2 chiều!**) |
| **6 bệnh lệch Sim/Meas** | `ε_r` FR-4 & sơn xanh • Dư thiếc SMA (`Cp`) • Vỏ nhựa (`-3→-8%`) • Bàn tay • Dòng vỏ cáp (`Ferrite/Balun`) • Bàn sắt (kê `Foam`) |
| **Kit `0402` RF chuẩn** | Cuộn cảm **High-Q RF (`SRF > 3 f0`)** • Tụ **`NP0 / C0G`** • **Cấm `X7R / Y5V`** |
| **An toàn VNA & FPV** | ESD wrist strap • Lực siết SMA **`0.9 N·m`** • Cấm vượt **`+20/+27 dBm`** • Cấm bật VTX khi chưa gắn ăng-ten! |
| **Đo thực tế sân trường** | $R \ge \max(2D^2/\lambda, 10\lambda)$ • Bàn xoay `15°` • `RSSI` nhấp nhô quanh đường **Friis** do giao thoa 2 tia **Vedenski** |

> **Sẵn sàng kiểm tra!** Hãy đóng giáo trình và tự lực hoàn thành trọn vẹn **`Bai_11_DeKiemTra.md`** (không tra cứu đáp án!) để kiểm chứng bạn đã thật sự làm chủ kỹ năng "bác sĩ ăng-ten" thực chiến chưa nhé!

---

## 8. 🩹 Góc Gỡ Rối & 3 Bí Kíp Phòng Lab VNA Đẳng Cấp Kỹ Sư Viettel

*(Bổ sung chuyên sâu sau khi chấm Vòng 1 đạt **`8.50 / 10.0`**: giải quyết triệt để 3 lỗ hổng thực chiến phòng Lab phân biệt kỹ sư 20 triệu với người mới!)*

![Gỡ rối 3 bí kíp phòng Lab VNA cấp kỹ sư Viettel: đo Gain S21, bẫy Dummy Load, IFBW và 3 thao tác vàng](./images/fix11_DoGain_S21_BayDummyLoad_Q_va_IFBW_TimeGating.png)

### 8.1. Bí kíp 1 — Đo Gain tuyệt đối bằng `S21` (`Two-Identical-Antenna`) + `Time-Domain Gating` + `IFBW`

#### Bước 1: Hình dung đời thường
- **Đo `Two-Identical-Antenna`:** Nếu bạn chưa có "quả cân mẫu" (ăng-ten chuẩn *Standard Gain Horn*), hãy lấy **2 chiếc ăng-ten tự chế giống hệt nhau** đặt đối mặt nhau: Port 1 phát, Port 2 thu. Sóng bị yếu đi bao nhiêu trên màn hình **`S21 (dB)`** so với khoảng trống không khí (`FSPL`), phần "gỡ gạc" lại chia đều đúng **mỗi con một nửa**!
- **`Time-Domain Gating` giống "người bảo vệ soát vé theo giờ":** Trong phòng Lab bình thường (không có buồng tối), tia sóng bay thẳng (**LOS**) tới cổng 2 **trước tiên** (ví dụ `10 ns`), còn tia đập tường/bàn dội lại tới **muộn hơn** (`15 ns`, `20 ns`). Chức năng `Time-Domain Gating` trên VNA **chỉ mở cửa giữ lại đúng nhịp đến đầu tiên (`LOS`) và chặt phăng mọi tia dội muộn phía sau**!
- **`IFBW` giống "độ mở ống nghe của bác sĩ":** Ống nghe càng lọc hẹp (`IFBW` nhỏ), tiếng xì xào nền (**Noise Floor**) càng êm ru giúp bạn nghe rõ tín hiệu siêu nhỏ (`-58 dB`), nhưng bù lại bạn phải **nghe lâu hơn (quét chậm hơn)**!

#### Bước 2: Công thức chuẩn kỹ sư (đã kiểm chứng bằng Python)
1. **Đo Gain tuyệt đối với 2 ăng-ten giống hệt nhau ($G_1 = G_2 = G$, cùng phân cực, trường xa $R \ge \max(2D^2/\lambda_0, 10\lambda_0)$):**
   Từ phương trình Friis (giả sử đã phối hợp tốt `S11 ≤ -10 dB`, đã Cal `SOLT` loại bỏ suy hao cáp):
   $$S_{21,\text{dB}} = 2G_{\text{dBi}} - 20\log_{10}\!\left(\frac{4\pi R}{\lambda_0}\right) \qquad \Longrightarrow \qquad G_{\text{dBi}} = \frac{1}{2}\left[\, S_{21,\text{dB}} + 20\log_{10}\!\left(\frac{4\pi R}{\lambda_0}\right) \,\right]$$
   *(Giới hạn áp dụng: nếu 2 ăng-ten chưa phối hợp tốt, phải bù thêm `Mismatch Loss`; nếu đặt quá gần chưa đạt trường xa, kết quả Gain sẽ bị sai lệch!)*

2. **Luật đổi `IF Bandwidth (IFBW)` với Sàn nhiễu (`Noise Floor`) & Thời gian quét:**
   $$\Delta(\text{Noise Floor}) = 10\log_{10}\!\left(\frac{\text{IFBW}_{\text{mới}}}{\text{IFBW}_{\text{cũ}}}\right)\ \text{(dB)}, \qquad t_{\text{quét}} \propto \frac{1}{\text{IFBW}}$$
   - **Mẹo nhớ 3 giây:** Giảm `IFBW` xuống **10 lần** (`100 kHz → 10 kHz`) → sàn nhiễu tụt **`-10 dB`**, thời gian quét **chậm gấp `10×`**. Giảm **100 lần** (`100 kHz → 1 kHz`) → tụt **`-20 dB`**, chậm **`100×`**!
   - **Khi Live Tuning:** để `10 kHz` cho màn hình mượt. **Khi lưu file `.s1p/.s2p` nộp báo cáo:** hạ `1 kHz` cho đường đo sạch bong!

#### Bước 3: Ví dụ mẫu ngắn (số liệu riêng — khác đề Vòng 2!)
Hai ăng-ten Patch `2.44 GHz` ($\lambda_0 = 12.29\text{ cm}$) giống hệt nhau đặt cách nhau **$R = 3.0\text{ m}$** (đã bật `Time-Domain Gating` cắt tia dội tường lúc `15 ns`, giữ đúng tia LOS lúc `10.0 ns`). VNA đo được **$S_{21} = -36.5\text{ dB}$**.
- $\text{FSPL} = 20\log_{10}\!\left(\frac{4\pi \times 3.0}{0.1229}\right) = \mathbf{49.74\text{ dB}}$
- **$G_{\text{dBi}} = \frac{1}{2}(-36.5 + 49.74) = \mathbf{+6.62\text{ dBi}}$** (cực kỳ khớp với giá trị Patch FR-4 thực tế!).

---

### 8.2. Bí kíp 2 — Bẫy "S11 đẹp = Tải giả đốt nhiệt" (`Dummy Load Trap`) & Trade-off `C–C` vs `C–L`

#### Bước 1: Hình dung đời thường
Tưởng tượng bạn mua phải 1 cuộn cảm rẻ tiền có "lõi rỉ sét" (`Q` thấp). Nó giống như **đấu thêm một cái điện trở sưởi ấm** nối tiếp vào ăng-ten: máy phát `50 Ω` thấy trở kháng gần `50 Ω` nên **mừng rỡ báo $S_{11} = -25\text{ dB}$ cực đẹp**, nhưng thật ra **phần lớn năng lượng đang nướng nóng chính con linh kiện `0402`** chứ không bay ra không khí!

#### Bước 2: Công thức tính tổn hao do $Q_L$ hữu hạn & Hiệu suất mạng phối hợp
Mọi cuộn cảm thực tế có hệ số phẩm chất $Q_L$ hữu hạn đều mang một **điện trở tổn hao nối tiếp ký sinh**:
$$R_{\text{loss}} = \frac{\omega L}{Q_L} = \frac{2\pi f_0 L}{Q_L}, \qquad \eta_{\text{match}} = \frac{R_{\text{ant}}}{R_{\text{ant}} + R_{\text{loss}}}, \qquad L_{\text{match (dB)}} = -10\log_{10}(\eta_{\text{match}})$$

**Ví dụ mẫu kiểm chứng bằng Python (`f₀ = 2.44 GHz`, `R_ant = 28 Ω`, `L = 3.9 nH` → $X_L = 59.79\ \Omega$):**

| Loại cuộn cảm `0402` | $Q_L$ | $R_{\text{loss}} = X_L / Q_L$ | Hiệu suất $\eta_{\text{match}}$ | Công suất bị đốt nhiệt | Suy hao xen (`dB`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Cuộn lọc DC rẻ tiền | **`8`** | `7.47 Ω` | **`78.93%`** | **`21.07%`** *(mất 1/5!)* | **`1.03 dB`** |
| Cuộn cảm thường | **`12`** | `4.98 Ω` | **`84.89%`** | `15.11%` | `0.71 dB` |
| **High-Q RF (chuẩn)** | **`55`** | `1.09 Ω` | **`96.26%`** | `3.74%` | **`0.17 dB`** |
| **Wirewound High-Q** | **`80`** | `0.75 Ω` | **`97.40%`** | `2.60%` | **`0.11 dB`** |

#### Bước 3: So sánh thực chiến chọn nghiệm **`C–C`** vs **`C–L`**
| Tiêu chí | Nhánh **`C–C`** (2 tụ `NP0/C0G`) | Nhánh **`C–L`** (có cuộn cảm song song xuống GND) |
| :--- | :--- | :--- |
| **Suy hao / Hiệu suất** | **Thắng tuyệt đối** (tụ `NP0/C0G` có $Q > 200\text{–}500$, suy hao gần `0 dB`!) | Thấp hơn chút vì cuộn cảm có $Q$ hữu hạn |
| **Bảo vệ ESD / Sét lan truyền** | Kém (tụ chặn DC → tĩnh điện tích tụ vào chip RF) | **Thắng tuyệt đối!** Cuộn cảm nối đất xả thẳng xung tĩnh điện DC/ESD xuống `GND` |
| **Đặc tính lọc nhiễu** | Phụ thuộc cấu hình | Lọc thông cao (*High-pass*) — chặn nhiễu DC & tần số thấp |
| **Khi nào nên chọn?** | Mạch Wi-Fi/IoT **nằm kín trong vỏ nhựa** | Ăng-ten **gắn ngoài trời / FPV / trạm BTS Viettel** |

---

### 8.3. Bí kíp 3 — 3 Thao tác vàng ngoài phòng Lab (Hết sợ hỏng máy & Hết run tay!)

1. **Kiểm chứng chéo `Port Extension` bằng CẢ `Open` VÀ `Short`:**
   - Sau khi chỉnh `Electrical Delay (ps)` cho trạng thái **hở mạch (`Open`)** gom chặt thành 1 chấm tại **$\Gamma = +1$ (bên phải)**, hãy lấy **nhíp mảnh hoặc mỏ hàn chạm cầu thiếc siêu ngắn** nối tạm chân mạng $\Pi$ xuống `GND` (tạo **`Short`**).
   - **Đạt chuẩn:** Chấm trên Smith Chart PHẢI nhảy thẳng sang **$\Gamma = -1$ (bên trái)** đối xứng đúng `180°`! Nếu nó lệch góc xa hoặc chụm lỏng lẻo → xem lại giá trị `ps`, chiều dài đường dẫn hoặc mối hàn SMA đang dư thiếc!

2. **Kỹ thuật 2 TAY siết cờ-lê lực SMA `0.9 N·m` (bảo vệ bộ Cal Kit vài chục triệu):**
   - **Tay TRÁI:** Kẹp giữ **CỨNG** phần thân đầu nối phía bo/cáp đo — **TUYỆT ĐỐI KHÔNG cho kim lõi trung tâm (*center pin*) xoay tròn**, tránh cào xước lớp mạ vàng!
   - **Tay PHẢI:** Đặt **cờ-lê lực `0.9 N·m`** vào đúng **đai ốc lục giác ngoài** và vặn đều tới khi nghe **đúng 1 tiếng `"TÁCH"`** là dừng ngay (không cố siết thêm!).

3. **Hàn `0402` không run tay & 2 cách lật tẩy bẫy "tải giả đốt nhiệt":**
   - **Mẹo hàn `0402`:** Quẹt 1 chấm nhỏ **Flux gel**, dùng **nhíp cong mũi mảnh** tì nhẹ giữ 1 đầu linh kiện áp sát mặt bo (tựa cổ tay xuống bàn cho hết run!), chạm mỏ hàn sạch `0.8 giây` cho thiếc loang bóng.
   - **Cách kiểm chứng `$S_{11}$ đẹp THẬT` vs `$S_{11}$ GIẢ đốt nhiệt`:**
     - **Cách 1 (đo bức xạ đối chứng):** Đo **`S21`** trên VNA 2 cổng hoặc **`RSSI (dBm)`** ngoài sân — nếu $S_{11}$ đẹp hơn mà `S21`/`RSSI` **tụt giảm**, bạn đang đốt nhiệt trong linh kiện loss!
     - **Cách 2 (buồng kín kim loại — nguyên lý *Wheeler Cap*):** Úp 1 hộp sắt/nhôm kín (cách ăng-ten một chút) bọc lấy ăng-ten để **chặn không cho bức xạ thoát ra**. Với ăng-ten xịn, $S_{11}$ phải **nhảy vọt lên gần `0 dB`** (phản xạ ngược lại hết); nếu $S_{11}$ **vẫn tụt sâu `-15 dB`**, năng lượng đang bị nuốt thành nhiệt ngay bên trong bo!

---

> **Thử thách Vòng 2:** Hãy tự lực làm **`Bai_11_DeKiemTra_Vong2.md`** (không xem đáp án!) để nâng điểm Bài 11 vượt ngưỡng **9.0–10.0 / 10.0** chuẩn Kỹ sư RF Viettel!
