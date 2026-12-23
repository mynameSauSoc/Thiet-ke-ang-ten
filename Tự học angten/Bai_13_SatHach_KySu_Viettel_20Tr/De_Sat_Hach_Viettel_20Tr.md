# ĐỀ SÁT HẠCH TỐT NGHIỆP KỸ SƯ ANTEN & TRUYỀN SÓNG
## Chương Trình Đào Tạo Chuẩn Tập Đoàn Viettel (Mức Lương 20 Triệu/Tháng)

- **Thời gian làm bài:** `90 phút`
- **Tổng điểm:** `10.0 điểm` *(10 câu × `1.0 điểm/câu`)*
- **Hình thức:** Tự luận tổng hợp (trình bày rõ công thức gốc, các bước thay số, đơn vị và giải thích vật lý ngắn gọn súc tích)
- **Quy ước hằng số dùng chung:**
  - Tốc độ ánh sáng trong chân không: $c_0 = 3.0 \times 10^8\ \text{m/s}$ *(hoặc $2.9979 \times 10^8\ \text{m/s}$; cả hai đều được chấp nhận theo sai số làm tròn chuẩn kỹ sư)*
  - Bán kính Trái Đất: $R_E = 6371\ \text{km}$ ; hệ số khí quyển chuẩn: $k = 4/3$
  - Mật độ công suất nhiễu nhiệt ở $T_0 = 290\ \text{K}$: $N_0 = k_B T_0 = -174\ \text{dBm/Hz}$
  - Trở kháng chuẩn hệ thống: $Z_0 = 50\ \Omega$
- **Lưu ý:** Đề thi **không** kèm đáp án hay gợi ý. Thí sinh giữ bài làm sạch sẽ, ghi rõ kết quả cuối cùng kèm đơn vị và **đóng khung đáp số** mỗi câu.

---

### Câu 1 (1.0 điểm) — *Nền tảng Bức xạ, Trở kháng & Hiệu suất (Bài 01)*
Một ăng-ten đơn cực được đo tại tần số làm việc có điện trở bức xạ $R_r = 42\ \Omega$, điện trở tổn hao $R_L = 8\ \Omega$ và trở kháng đầu vào phức $Z_A = 50 + j35\ \Omega$, nối trực tiếp với nguồn/đường truyền chuẩn $Z_0 = 50\ \Omega$.

1. Tính hiệu suất dẫn–điện môi $e_{cd}$ (dạng phần trăm và `dB`).
2. Tính hệ số phản xạ $\Gamma$ (dạng cực hoặc độ lớn $|\Gamma|$), thông số $S_{11}$ (`dB`), hiệu suất phản xạ $e_r$ (`%`) và hiệu suất tổng $e_0$ (`%` và `dB`).
3. Phân biệt dứt khoát: khi nối với nguồn **phối hợp liên hợp** ($Z_s = Z_A^*$), tại sao hệ thống đạt truyền công suất tối đa nhưng **hiệu suất nguồn chỉ đạt `50%`** trong khi **hiệu suất phản xạ vẫn đạt $e_r = 100\%$**?

---

### Câu 2 (1.0 điểm) — *Vùng Trường xa & Phân cực Sóng (Bài 02 & Bài 03)*
Một đĩa Parabol Radar vệ tinh có đường kính khẩu độ $D = 1.2\ \text{m}$ hoạt động ở tần số $f = 10.0\ \text{GHz}$, phát sóng phân cực tròn quay phải **RHCP** thuần ($\text{AR} = 1$).

1. Tính khoảng cách tối thiểu bắt đầu vùng trường xa $R_{\text{ff}}$ (`m`).
2. Giải thích về mặt vật lý tại sao khi dùng đĩa thu **RHCP** giống hệt, hệ thống có thể **chặn được nhiễu phản xạ từ các hạt mưa hình cầu** rơi trước radar.
3. Nếu thay đầu thu bằng một ăng-ten phân cực tuyến tính (**LP**), tính hệ số suy hao lệch phân cực **PLF** (dạng tuyến tính và `dB`).

---

### Câu 3 (1.0 điểm) — *Đồ thị Smith & Phối hợp Trở kháng (Bài 04)*
Tại tần số $f_0 = 3.50\ \text{GHz}$, cần phối hợp một tải phức $Z_L = 30 - j25\ \Omega$ về trở kháng nguồn $Z_0 = 50\ \Omega$ bằng **mạch chữ L** theo cấu trúc: **phần tử nối tiếp đặt sát tải (`Series @ Load`) → phần tử song song đặt sát nguồn (`Shunt @ Source`)**.

1. Chuẩn hóa $z_L$, xác định rõ tải nằm ở vùng nào trên đồ thị Smith và mô tả **hướng di chuyển trên vòng tròn $r$ và vòng tròn $g$**.
2. Tính chính xác giá trị **1 cặp linh kiện hoàn chỉnh** (`nH` / `pF`) để đưa trở kháng nhìn từ nguồn về đúng $50 + j0\ \Omega$.

---

### Câu 4 (1.0 điểm) — *Lý thuyết Ảnh & Đo kiểm Monopole (Bài 05)*
1. Dùng **Lý thuyết Ảnh** giải thích ngắn gọn tại sao khi đặt một Dipole ngang song song và cách mặt phẳng kim loại **PEC** một khoảng rất nhỏ $h = \lambda/40$ thì bức xạ bị triệt tiêu mạnh, còn khi đặt trên bề mặt siêu vật liệu **AMC/EBG** lại cộng pha và có thể tăng ích thêm khoảng **`+3 dB`**.
2. Nêu biện pháp kỹ thuật bắt buộc để chặn **dòng vỏ cáp đồng trục (`Common-Mode Shield Current`)** khi đo ăng-ten Monopole gắn trên một bo PCB nhỏ bằng máy VNA.

---

### Câu 5 (1.0 điểm) — *Anten Mảng Pha AESA (Bài 06)*
Một mảng pha AESA băng X hoạt động tại $f = 10.0\ \text{GHz}$ yêu cầu quét tia trong dải góc $\theta_{\max} = \pm 50^\circ$ (so với pháp tuyến mặt mảng) mà **không xuất hiện búp sóng giả (*Grating Lobe*)**.

1. Tính khoảng cách phần tử tối đa $d_{\max}$ (`mm`).
2. Nếu nhà thiết kế chọn $d = 0.5\lambda_0$ và muốn lái chùm tia chính tới góc $\theta_0 = +30^\circ$, hãy tính góc lệch pha cấp giữa hai phần tử liền kề $\beta$ (`độ`).
3. Giải thích sự khác nhau cốt lõi giữa **Phase Shifter** (có hiện tượng *Beam Squint*) và **True Time Delay (`TTD`)** khi hệ thống hoạt động ở băng thông rộng.

---

### Câu 6 (1.0 điểm) — *Thiết kế Patch Microstrip & Ống dẫn sóng (Bài 07)*
1. Một ăng-ten **Patch chữ nhật** cộng hưởng ở tần số $f_0 = 5.80\ \text{GHz}$ được thiết kế trên đế cao tần **Rogers RO4003C** có $\varepsilon_r = 3.55$, độ dày $h = 0.813\ \text{mm}$. Cho trước bề rộng tấm Patch là $W = 17.2\ \text{mm}$. Theo bộ công thức chuẩn Balanis, hãy tính lần lượt $\varepsilon_{reff}$, độ dài mở rộng do trường rìa $\Delta L$ (`mm`), chiều dài hiệu dụng $L_{\text{eff}}$ (`mm`) và **chiều dài vật lý $L$ (`mm`)** của Patch.
2. Cho ống dẫn sóng chữ nhật tiêu chuẩn **`WR-90`** có bề rộng mặt trong $a = 22.86\ \text{mm}$. Tính tần số cắt của mode cơ bản **`TE10`** (`GHz`) và kết luận ống `WR-90` có chạy tốt ở tần số **`10.0 GHz`** hay không (giải thích ngắn gọn).

---

### Câu 7 (1.0 điểm) — *Truyền sóng Viba, Vùng Fresnel & Độ lồi Trái Đất (Bài 08)*
Một tuyến truyền dẫn viba số hoạt động ở tần số $f = 5.80\ \text{GHz}$ có tổng cự ly $d = 20.0\ \text{km}$ trong điều kiện khí quyển chuẩn ($k = 4/3$, $R_E = 6371\ \text{km}$). Xét mặt cắt ngay tại trung điểm tuyến ($d_1 = d_2 = 10.0\ \text{km}$):

1. Tính bán kính **vùng Fresnel 1** $r_1$ (`m`) và **khoảng thoáng 60% Fresnel 1** (`m`).
2. Tính **độ lồi Trái Đất** $h_{\text{lồi}}$ (`m`) tại trung điểm tuyến.
3. Nếu tại trung điểm có một quả đồi cao **`25 m`** so với đường thẳng nối chân hai tháp, thì đường tia thẳng (**LOS**) phải đi cao tối thiểu bao nhiêu mét so với đường nối chân tháp để tuyến không bị suy hao nhiễu xạ?

---

### Câu 8 (1.0 điểm) — *Mô phỏng HFSS & Thiết kế PCB RF Altium (Bài 09 & Bài 10)*
1. **(HFSS 2020 R1):** Phân biệt chính xác hai đại lượng **`GainTotal`** và **`RealizedGainTotal`**. Giải thích bằng khái niệm vật lý tại sao **tuyệt đối cấm bật `Solve Inside`** trên lớp đồng 3D dày `35 µm` ở tần số `5.8 GHz`.
2. **(Altium PCB RF):** Khi nhận lô mạch thử nghiệm về phòng Lab, kỹ sư đo đoạn đường chuẩn **`Thru Line`** dài $L = 40\ \text{mm}$ trên máy VNA và thấy pha unwrapped $\angle S_{21}$ trượt đi đúng $|\Delta\phi| = 100.8^\circ$ khi tần số tăng $\Delta f = 1.0\ \text{GHz}$. Hãy tính **hằng số điện môi hiệu dụng $\varepsilon_{reff}$ thực tế** của lô mạch. Đồng thời nêu **2 quy tắc sống còn** liên quan đến lớp mạ **`ENIG`** và chế độ **`Thermal Relief`** khi layout mạch RF `5.8 GHz`.

---

### Câu 9 (1.0 điểm) — *Đo Kiểm Phòng Lab VNA & Bẫy Dummy Load (Bài 11)*
1. Hai ăng-ten tự chế giống hệt nhau được đo theo phương pháp **2-ăng-ten** bằng máy VNA 2 cổng ở $f = 5.80\ \text{GHz}$, đặt cách nhau $R = 3.00\ \text{m}$ (đã hiệu chuẩn `SOLT` đầy đủ và lọc phản xạ phòng bằng `Time-Domain Gating`). Giá trị đọc được trên máy là $S_{21} = -42.0\ \text{dB}$. Tính **tăng ích tuyệt đối (`dBi`)** của mỗi ăng-ten.
2. **(Bẫy `Dummy Load Trap`):** Trong một mạch phối hợp thực tế tại $f = 2.45\ \text{GHz}$, một cuộn cảm nối tiếp $L = 3.9\ \text{nH}$ có hệ số phẩm chất thấp $Q_L = 12$ được mắc nối tiếp với phần điện trở bức xạ/vào của ăng-ten $R_{\text{ant}} = 25\ \Omega$. Hãy tính **tỷ lệ công suất bị đốt thành nhiệt (`%`)** và **suy hao xen tương ứng (`dB`)**.
3. Khi kỹ sư giảm băng thông bộ lọc trung tần **`IFBW`** của VNA từ **`10 kHz` xuống `1 kHz`**, **sàn nhiễu** và **thời gian quét** thay đổi như thế nào?

---

### Câu 10 (1.0 điểm) — *Hệ Thống 5G Massive MIMO & Chuỗi Thu/Phát TRM (Bài 12)*
1. Một chuỗi thu **`TRM`** 5G băng `3.5 GHz` có băng thông $B = 50\ \text{MHz}$ và yêu cầu $\text{SNR}_{\min} = 8.0\ \text{dB}$, gồm 3 tầng mắc nối tiếp theo thứ tự:
   - Tầng 1: `Switch + cáp` có suy hao $L_1 = 1.5\ \text{dB}$
   - Tầng 2: `LNA` có $G_2 = 20.0\ \text{dB}$, $NF_2 = 1.2\ \text{dB}$
   - Tầng 3: `Mixer` có $NF_3 = 10.0\ \text{dB}$

   Tính hệ số nhiễu tổng **`NF_tot` (`dB`)** và **độ nhạy máy thu $S_{\min}$ (`dBm`)**.
2. Một mảng phát chủ động gồm **$N = 64$** phần tử giống hệt nhau, mỗi kênh có `PA` công suất $P_{1\text{PA}} = 30.0\ \text{dBm}$, tăng ích mỗi phần tử $G_{\text{elem}} = 5.0\ \text{dBi}$ và suy hao đường cấp sau `PA` là $L_{\text{feed}} = 1.5\ \text{dB}$. Tính công suất bức xạ đẳng hướng tương đương **`EIRP` (`dBm`)** của toàn mảng theo hướng pháp tuyến.
3. Với một mẫu ăng-ten MIMO 2 cổng đối xứng đo được $|S_{11}| = |S_{22}| = -12\ \text{dB}$ và $|S_{21}| = |S_{12}| = -18\ \text{dB}$, hãy tính **cận trên toán học `ECC_S,max`**.

---

*Hết đề thi — Chúc bạn bình tĩnh, chính xác và đạt điểm tuyệt đối `10.0/10.0`!*
