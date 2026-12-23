# BÀI 08: TRUYỀN SÓNG VÔ TUYẾN, MIỀN FRESNEL, MẶT ĐẤT (VEDENSKI), TẦNG ĐỐI LƯU, TẦNG ĐIỆN LY & LINK BUDGET HỆ THỐNG VIỄN THÔNG

> **Mục tiêu bài học:** Sau bài này, bạn sẽ đi từ việc *"chưa biết sóng radio chạy đường nào ngoài trời"* đến việc **tự thiết kế chiều cao cột vi ba vượt chướng ngại vật**, **tính cường độ sóng trên mặt đất cong có khúc xạ khí quyển**, **chứng minh vì sao sóng vệ tinh xuyên tầng điện ly còn sóng ngắn bị dội ngược**, và **lập bảng Link Budget hoàn chỉnh đúng chuẩn kỹ sư RF/Viễn thông Viettel**!
>
> **Nguồn kiến thức gốc:** Bám sát Slide **ET3280 (ĐHBKHN) Chương 7 (39 tr.) + Chương 8 (25 tr.)**, *Tóm tắt lí thuyết*, *Lý thuyết và bài tập truyền sóng*, bản viết tay tr.11 và tiêu chuẩn thiết kế tuyến vi ba/vô tuyến thực chiến.

---

## 🧭 Bản đồ nhanh Bài 08

1. **5 dải sóng vô tuyến & 3 phương thức truyền sóng** (Sóng đất, Sóng trời & Miền im lặng, Sóng không gian) + **Bẫy đơn vị kinh điển $80.8 N_e / f^2$**
2. **Nguyên lý Huygens–Fresnel & Miền Fresnel thứ nhất ($F_1$)** + cách tính chiều cao cột thu $h_2$
3. **Truyền sóng trên mặt đất:** Trường tự do, Mô hình 2 tia, **Công thức Vedenski** & Mặt đất cong ($a = 6{,}370\text{ km}$)
4. **Ảnh hưởng của Tầng đối lưu:** Khúc xạ ($k = 4/3$, **đính chính lỗi Slide Ch.8 tr.19: $R = 25{,}000\text{ km}$**), hấp thụ khí quyển, suy hao mưa & Pha-đinh (Fading)
5. **Link Budget Hệ thống Viễn thông hoàn chỉnh** ($EIRP, FSPL, P_{rx}, N, MDS$, Biên dự trữ **Fade Margin**)
6. **3 Ví dụ mẫu từng bước** (từ siêu dễ → trung bình → thực chiến Viettel, đã kiểm chứng bằng Python)
7. **Bảng tổng hợp công thức & bẫy đổi đơn vị trước khi làm bài kiểm tra**

---

## PHẦN 1. 5 DẢI SÓNG & 3 PHƯƠNG THỨC TRUYỀN SÓNG VÔ TUYẾN

![3 phương thức truyền sóng, tầng điện ly, miền im lặng và bảng 5 dải sóng](images/fig01_3_phuong_thuc_va_mien_im_lang.png)

### 1.1. Hình dung đời thường (như dạy người chưa biết gì về điện)

Hãy tưởng tượng bạn đứng ở sân trường Hà Nội muốn **gửi một tiếng hô** tới bạn bè ở xa. Bạn có **3 cách gửi**:

1. **Sóng đất (đi sát mặt đất):** Giống như tiếng trống trầm (tần số thấp) lăn sát trên mặt sân, **dễ vòng qua gờ tường, đồi núi** (hiện tượng nhiễu xạ). Nhưng càng đi xa nó càng bị mặt đất "hút" mất sức, và nếu bạn hô giọng quá cao (tần số cao) thì mặt đất hút sạch cực nhanh!
2. **Sóng trời (bắn lên "mái nhà gương" trên cao rồi dội xuống):** Trên độ cao $60\text{–}600\text{ km}$ có một lớp không khí bị Mặt Trời chiếu ion hóa gọi là **tầng điện ly** — đóng vai trò như một **tấm gương khổng lồ** đối với sóng ngắn ($3\text{–}30\text{ MHz}$). Sóng bắn xéo lên sẽ bật ngược xuống mặt đất cách xa hàng nghìn km!
   - **Tại sao lại có "Miền im lặng" (Skip Zone)?** Hãy tưởng tượng bạn cầm vòi nước tưới vườn: gần chân bạn bị ướt (nhờ **sóng đất**). Bạn xịt nước vút lên cao rơi xuống tít ngoài xa (nhờ **sóng trời**). Thế thì ở **khoảng giữa** — nơi nước chảy dưới chân không tới mà tia nước bay trên trời chưa kịp rơi xuống — sẽ có một **vành đai khô ráo**! Đó chính là **Miền im lặng hình xuyến** quanh đài phát!
   - **Tại sao có "Hồi âm" ($\tau \approx 0.13\text{ s}$)?** Vì sóng trời có thể dội qua lại nhiều lần giữa mặt đất và tầng điện ly, chạy **một vòng quanh Trái Đất** ($\approx 40{,}000\text{ km}$) rồi quay lại đúng tai bạn sau $\tau = \frac{40{,}000\text{ km}}{300{,}000\text{ km/s}} \approx 0.133\text{ s}$!
3. **Sóng không gian (bắn thẳng như đèn pin laser):** Khi tần số cao ($> 30\text{ MHz}$, như Wi-Fi, 4G/5G, vi ba, vệ tinh), bước sóng ngắn xíu nên nó **đâm xuyên thẳng qua tầng điện ly** như tia nắng xuyên qua tấm kính. Dưới mặt đất, hai anten phải "nhìn thấy nhau" (**LOS — Line of Sight**).

---

### 1.2. Bản chất vật lý, Công thức chuẩn ET3280 & Bảng 5 dải sóng

| STT | Tên dải sóng | Tần số $f$ | Bước sóng $\lambda$ | Phương thức chính | Ứng dụng thực tế |
|:---:|---|---|---|---|---|
| 1 | **Sóng cực dài** (VLF/SLF) | $< 30\text{ kHz}$ | $> 10\text{ km}$ | Sóng đất & ống dẫn Trái Đất–Điện ly | Liên lạc tàu ngầm, định vị hàng hải |
| 2 | **Sóng dài** (LF) | $30\text{–}300\text{ kHz}$ | $1\text{–}10\text{ km}$ | Sóng đất (nhiễu xạ rất tốt) | Hải đăng vô tuyến, đồng hồ chuẩn |
| 3 | **Sóng trung** (MF) | $300\text{ kHz–}3\text{ MHz}$ | $100\text{ m–}1\text{ km}$ | Ngày: sóng đất; Đêm: thêm sóng trời | Phát thanh AM, hàng hải |
| 4 | **Sóng ngắn** (HF) | $3\text{–}30\text{ MHz}$ | $10\text{–}100\text{ m}$ | Sóng trời (phản xạ điện ly) | Quân sự, hàng không, xuyên lục địa |
| 5 | **Sóng cực ngắn** (VHF→EHF) | $30\text{ MHz–}300\text{ GHz}$ | $1\text{ mm–}10\text{ m}$ | Sóng không gian (LOS, xuyên điện ly) | FM, TV, 4G/5G, Wi-Fi, Radar, Vi ba, Vệ tinh |

#### Đặc điểm chính của 3 phương thức:
- **Sóng đất (Ground wave, thường $< 1\text{–}2\text{ MHz}$):** **Bắt buộc dùng phân cực đứng** (vì thành phần điện trường nằm ngang $E_\parallel$ bị mặt đất dẫn điện làm ngắn mạch, tắt ngay!). Càng lên tần số cao, tổn hao đất càng lớn.
- **Sóng trời (Sky wave, $3\text{–}30\text{ MHz}$) & Cấu trúc tầng điện ly:**
  - **Lớp D ($60\text{–}90\text{ km}$):** Chỉ xuất hiện ban ngày, mật độ điện tử thấp nhưng va chạm cao $\implies$ chủ yếu **hấp thụ** sóng trung/sóng ngắn ban ngày (nên ban đêm đài AM nghe xa hơn hẳn!).
  - **Lớp E ($90\text{–}140\text{ km}$):** Phản xạ sóng trung ban đêm và một phần sóng ngắn.
  - **Lớp F1 ($140\text{–}220\text{ km}$):** Chỉ xuất hiện ban ngày (ban đêm nhập chung với F2 thành lớp F).
  - **Lớp F2 ($220\text{–}500\text{ km}$):** Tồn tại cả ngày lẫn đêm, mật độ điện tử cao nhất $\implies$ **gương phản xạ chính** cho liên lạc xuyên lục địa!

#### Chiết suất điện ly & Góc tới hạn nội phản xạ toàn phần:

Bỏ qua va chạm và từ trường Trái Đất, tầng điện ly có mật độ điện tử tự do $N_e$ hoạt động như một môi trường plasma với **tần số plasma**:
$$f_p \approx 8.98\sqrt{N_e\ (\text{m}^{-3})} \implies f_p^2 \approx 80.8\, N_e\ (\text{m}^{-3})$$

Chiết suất của tầng điện ly luôn **nhỏ hơn 1**:
$$n = \sqrt{1 - \frac{f_p^2}{f^2}} = \sqrt{1 - \frac{80.8\, N_e\ (\text{m}^{-3})}{f_{\text{Hz}}^2}}$$

Theo định luật Snell ($n_0 \sin\theta_{th} = n \sin 90^\circ$ với $n_0 = 1$), **góc tới hạn $\theta_{th}$** (tính từ phương thẳng đứng/pháp tuyến) để tia sóng bị phản xạ ngược về Trái Đất là:
$$\sin\theta_{th} = \sqrt{1 - \frac{80.8\, N_e\ (\text{m}^{-3})}{f_{\text{Hz}}^2}}$$

- **Giải thích từng ký hiệu:**
  - $\theta_{th}$: Góc tới hạn so với đường thẳng đứng (độ/rad). Nếu tia bắn **dốc hơn** ($\theta < \theta_{th}$) $\implies$ **xuyên thoát ra vũ trụ**! Nếu bắn **thoải hơn** ($\theta \ge \theta_{th}$) $\implies$ **phản xạ trở lại mặt đất**!
  - $N_e$: Mật độ điện tử tự do.
  - $f$: Tần số sóng vô tuyến.
- **Tần số tới hạn $f_c$** (khi bắn thẳng đứng $\theta = 0 \implies \sin\theta_{th} = 0$):
  $$f_c = f_p \approx 9\sqrt{N_{e,\max}\ (\text{m}^{-3})}\ \text{[Hz]}$$
  - Nếu $f \le f_c$: Mọi góc bắn (kể cả thẳng đứng) đều bị dội lại!
  - Nếu $f \gg f_c$ (như vệ tinh băng C/Ku/Ka $4\text{–}30\text{ GHz}$): $\frac{80.8 N_e}{f^2} \approx 10^{-7} \approx 0 \implies n \approx 1$, tầng điện ly **trong suốt**, sóng xuyên thẳng ra không gian!

> [!CAUTION]
> **BẪY ĐƠN VỊ KINH ĐIỂN TRONG TÀI LIỆU CŨ (`80.8 N_e / f²`)!**
> Vì $1\text{ e/cm}^3 = 10^6\text{ e/m}^3$ và $f_{\text{Hz}}^2 = (10^3 f_{\text{kHz}})^2 = 10^6 f_{\text{kHz}}^2$, bạn **CHỈ** được dùng đúng **1 trong 3 cặp đơn vị đồng bộ** dưới đây:
> | Cặp đơn vị | Công thức ĐÚNG | Ghi chú |
> |---|---|---|
> | **$N_e$ [e/m³]**, **$f$ [Hz]** | $\dfrac{80.8\, N_e(\text{e/m}^3)}{f_{\text{Hz}}^2}$ | Chuẩn SI — khuyên dùng nhất! |
> | **$N_e$ [e/cm³]**, **$f$ [kHz]** | $\dfrac{80.8\, N_e(\text{e/cm}^3)}{f_{\text{kHz}}^2}$ | Triệt tiêu đúng $10^6 / 10^6 = 1$! |
> | **$N_e$ [e/cm³]**, **$f$ [MHz]** | $\dfrac{80.8 \times 10^{-6}\, N_e(\text{e/cm}^3)}{f_{\text{MHz}}^2}$ | Tiện khi bấm máy tính với $f$ theo MHz |
>
> **SAI CHẾT NGƯỜI:** Nếu lấy $N_e$ [e/cm³] chia cho $f_{\text{Hz}}^2$, bạn bị lệch **$10^6$ lần** trong căn (tức lệch **1000 lần** về tần số)! Luôn viết rõ đơn vị cạnh số trước khi bấm máy!

- **Giới hạn áp dụng:** Công thức trên bỏ qua từ trường Trái Đất (làm tách sóng thường/bất thường) và bỏ qua va chạm electron–phân tử (nhất là ở lớp D ban ngày).
- **Sóng không gian (Space wave, $> 30\text{ MHz}$):** Gồm tia trực tiếp và tia phản xạ mặt đất trong tầm nhìn thẳng (LOS). Khi xuyên tầng điện ly ở tần số GHz, chỉ bị trễ pha nhẹ/xoay phân cực Faraday nhỏ chứ không bị phản xạ.

---

## PHẦN 2. NGUYÊN LÝ HUYGENS–FRESNEL & MIỀN FRESNEL THỨ NHẤT ($F_1$)

![Quả bóng bầu dục Fresnel F1 và cách tính chiều cao cột thu h2 vượt vật cản](images/fig02_qua_bong_fresnel_va_chieu_cao_cot.png)

### 2.1. Hình dung đời thường (tại sao "nhìn thấy nhau" vẫn mất sóng?)

Sai lầm phổ biến nhất của người mới là nghĩ sóng radio giống **một sợi chỉ mảnh** căng thẳng từ anten phát sang anten thu: cứ thấy đỉnh cột bên kia không bị nhà che là yên tâm!

**Sự thật không phải vậy!** Sóng vô tuyến giống như **một quả bóng bầu dục (ellipsoid) bằng ánh sáng** phồng to ở giữa hai cột anten. Các sóng đi lệch khỏi đường thẳng ở rìa quả bóng vẫn vòng tới anten thu và **cộng năng lượng** với tia chính.
- Nếu một tòa nhà hay ngọn đồi **chọc sâu vào bên trong quả bóng**, nó không chỉ cản tia lệch mà còn **làm lệch pha sóng nhiễu xạ** khiến sóng ở đầu thu **tự triệt tiêu lẫn nhau**!
- Thực nghiệm cho thấy: **cạ đúng vào sợi chỉ thẳng LOS ($\Delta h = 0$) vẫn bị mất tới $\approx 6\text{ dB}$** (tức bay màu **75% công suất**!) dù mắt thường vẫn nhìn thấy anten bên kia rõ mồn một!

---

### 2.2. Bản chất vật lý & Công thức chuẩn ET3280 (Ch.7 tr.19–23 & Viết tay tr.11)

Theo nguyên lý Huygens–Fresnel, **miền Fresnel thứ $n$** là tập hợp các điểm $M$ trong không gian sao cho độ lệch đường đi $(d_1 + d_2) - (l_1 + l_2) = n\frac{\lambda}{2}$.

Tại mặt cắt đặt vật cản (cách trạm phát $l_1$, cách trạm thu $l_2$), **bán kính miền Fresnel thứ $n$** là:
$$F_n = \sqrt{\frac{n \cdot l_1 \cdot l_2 \cdot \lambda}{l_1 + l_2}}\ \text{[m]}$$

Đặc biệt với **miền Fresnel thứ nhất ($n = 1$)** — miền chứa phần lớn năng lượng chính:
$$F_1 = \sqrt{\frac{l_1 \cdot l_2 \cdot \lambda}{l_1 + l_2}}\ \text{[m]}$$

- **Giải thích từng ký hiệu & đơn vị (BẮT BUỘC đồng nhất theo MÉT!):**
  - $l_1$: Khoảng cách từ trạm phát đến vật cản **[m]** (nếu đề cho km phải nhân 1000!).
  - $l_2$: Khoảng cách từ vật cản đến trạm thu **[m]**.
  - $\lambda = \frac{c}{f} = \frac{3\times 10^8}{f_{\text{Hz}}}$: Bước sóng **[m]**.
  - $F_1$: Bán kính quả bóng Fresnel thứ nhất tại đúng vị trí vật cản **[m]**.
- **Giới hạn áp dụng:** Đúng khi $l_1, l_2 \gg F_1$ và $l_1, l_2 \gg \lambda$ (góc lệch nhỏ — luôn thỏa mãn trong tuyến vi ba ngoài trời).

#### Quy tắc vàng vi ba (Khoảng hở Fresnel tối thiểu):
Để đường truyền coi như **thông thoáng hoàn toàn** (suy hao nhiễu xạ $\approx 0\text{ dB}$), phía trên đỉnh vật cản (cao $h$) phải còn trống tối thiểu **60% bán kính $F_1$**:
$$\Delta h \ge 0.6\, F_1\ \text{[m]}$$
*(Tại điểm giữa tuyến $l_1 = l_2 = L/2$, quả bóng phình to nhất: $F_{1,\max} = \frac{1}{2}\sqrt{L\lambda}$.)*

#### Công thức tam giác đồng dạng tính chiều cao tối thiểu cột thu ($h_2$):
Nhìn **Hình 02**, kẻ đường ngang tham chiếu từ đỉnh cột phát ($h_1$). Tại vị trí vật cản, tia LOS phải cao tối thiểu **$y_{\text{LOS}} = h + \Delta h$**. Áp dụng tam giác đồng dạng:
$$\frac{h_2 - h_1}{l_1 + l_2} = \frac{(h + \Delta h) - h_1}{l_1} \implies \boxed{h_2 = h_1 + \left[(h + \Delta h) - h_1\right]\frac{l_1 + l_2}{l_1}}$$
*(Lưu ý: công thức này áp dụng cho mô hình **mặt đất phẳng**; nếu tuyến rất dài $> 10\text{–}15\text{ km}$, kỹ sư thực chiến sẽ cộng thêm **độ vồng Trái Đất** $b = \frac{l_1 l_2}{2 k a}$ với $k = 4/3$ — xem Phần 4!)*

---

## PHẦN 3. TRUYỀN SÓNG TRÊN MẶT ĐẤT: MÔ HÌNH 2 TIA, VEDENSKI & MẶT ĐẤT CONG

![Đồ thị giao thoa 2 tia Vedenski và mô hình mặt đất cong khúc xạ tầng đối lưu](images/fig03_giao_thoa_2_tia_vedenski_va_doi_luu.png)

### 3.1. Hình dung đời thường (tại sao sóng lúc mạnh vọt, lúc tắt ngấm, đi xa tụt dốc thê thảm?)

Hãy tưởng tượng bạn soi đèn pin qua một **mặt hồ phẳng như gương** tới mắt người bạn đứng bên kia:
- Mắt bạn nhận được **2 tia**: (1) **tia bay thẳng** và (2) **tia đập xuống mặt hồ nảy lên**.
- Vì tia nảy bị **lật ngược pha $180^\circ$** khi chạm mặt đất (như sợi dây thừng buộc chặt vào tường bị hất ngược lại!), nên tùy khoảng cách mà hai tia này:
  - Khi đi lệch nhau nửa bước sóng: $180^\circ + 180^\circ = 360^\circ$ $\implies$ **cộng hưởng gấp đôi ($2 E_{h0}$)**!
  - Khi đi lệch nhau đúng 1 bước sóng: vẫn ngược pha $180^\circ$ $\implies$ **triệt tiêu gần bằng 0** (tín hiệu rớt sầm xuống hố)!
- Khi đi **rất xa**, đường bay của tia thẳng và tia phản xạ gần như song song và bằng nhau $\implies$ độ lệch đường đi $\delta r$ siêu nhỏ $\implies$ hai tia **ngược pha gần như hoàn toàn**, kéo nhau tự hủy! Kết quả là cường độ trường không còn giảm êm ái theo $1/r$ nữa mà **lao dốc theo $1/r^2$**, tức công suất rơi tự do theo **$1/r^4$** (cứ đi xa gấp đôi là công suất giảm **16 lần = −12 dB**)! Đó chính là **hiện tượng Vedenski**!

---

### 3.2. Bản chất vật lý & Hệ thống công thức chuẩn ET3280 (Ch.8 tr.4–15)

#### (a) Cường độ điện trường trong không gian tự do (tham chiếu gốc)
Từ mật độ công suất $S = \frac{PG}{4\pi r^2} = \frac{E_h^2}{120\pi}$, ta rút ra cường độ điện trường **hiệu dụng (RMS)**:
$$E_{h0} = \frac{\sqrt{30 P_{\text{W}} G}}{r_{\text{m}}}\ \text{[V/m]} = \boxed{\frac{173\sqrt{P_{\text{kW}} G}}{r_{\text{km}}}\ \text{[mV/m]}}$$
*(Biên độ **đỉnh**: $E_0 = \sqrt{2}\,E_{h0} = \frac{245\sqrt{P_{\text{kW}} G}}{r_{\text{km}}}\ \text{[mV/m]}$. Giá trị chính xác là $173.2$ và $244.95$.)*

> **Lưu ý anten đặt sát mặt đất dẫn điện lý tưởng (PEC):**
> - Nếu xét **cùng một công suất phát $P$** và **giữ nguyên $G$ trong không gian tự do**, năng lượng chỉ bức xạ lên **nửa không gian phía trên** nên mật độ công suất tăng gấp **2 lần** $\implies$ $E_h$ tăng gấp **$\sqrt{2}$ lần** ($E_h = \frac{245\sqrt{P_{\text{kW}} G_{\text{fs}}}}{r_{\text{km}}}$).
> - Nếu xét **tia trực tiếp + tia ảnh đồng pha** ở góc ngẩng nhỏ (khi điện trường cộng nhau), biên độ nhân **2** ($2 E_{h0}$ — nhưng chú ý lúc đó tổng công suất chỉ tích phân trên nửa mặt cầu nên nếu giữ $P$ không đổi thì định hướng $D_{\text{nửa KG}} = 2 D_{\text{KGTD}}$; ví dụ lưỡng cực ngắn Hertz $D = 1.5 \implies 173.2\sqrt{2\times 1.5} = 300\text{ mV/m}$!). Luôn kiểm tra rõ đề dùng $G$ không gian tự do hay $G$ nửa không gian!

#### (b) Mô hình 2 tia trên mặt đất phẳng ($r \gg h_1, h_2$, hệ số phản xạ $R \approx 1, \phi \approx 180^\circ$)
- Hiệu đường đi: $\delta r = r_2 - r_1 \approx \dfrac{2 h_1 h_2}{r}$
- Hiệu pha tổng cộng: $\Delta\Phi = \dfrac{2\pi}{\lambda}\delta r + \pi = \dfrac{4\pi h_1 h_2}{r\lambda} + \pi$
- Tổng hợp 2 tia ($2 \times 173.2 \approx 346$):
  $$\boxed{E_h = \frac{346\sqrt{P_{\text{kW}} G}}{r_{\text{km}}}\left|\sin\!\left(\frac{2\pi h_{1m} h_{2m}}{r_m \lambda_m}\right)\right|\ \text{[mV/m]}}$$

**Các mốc vàng trên Hình 03A:**
- **Cực đại giao thoa cuối cùng (Breakpoint $r_b$):** khi $\frac{2\pi h_1 h_2}{r\lambda} = \frac{\pi}{2} \iff h_1 h_2 = \dfrac{\lambda r}{4} \iff \boxed{r_b = \dfrac{4 h_1 h_2}{\lambda}\ \text{[m]}}$. Tại đây $E_h = 2 E_{h0}$!
- **Bằng đúng trường tự do ($E_h = E_{h0}$):** khi $\sin(\dots) = \frac{1}{2} \iff \frac{2\pi h_1 h_2}{r\lambda} = \frac{\pi}{6} \iff h_1 h_2 = \dfrac{\lambda r}{12} \iff r_{eq} = \dfrac{12 h_1 h_2}{\lambda}\ \text{[m]}$.

#### (c) Công thức Vedenski (vùng xa — góc pha nhỏ)
Khi $\alpha = \frac{2\pi h_1 h_2}{r_m \lambda_m} \le \frac{\pi}{9}\ (20^\circ) \iff \mathbf{h_{1m} h_{2m} \le \dfrac{\lambda_m r_m}{18}}$, ta dùng xấp xỉ $\sin\alpha \approx \alpha$ (sai số $< 2\%$!):
$$\boxed{E_h = \frac{2.18\sqrt{P_{\text{kW}} G}\, h_{1m} h_{2m}}{r_{\text{km}}^2\, \lambda_m}\ \text{[mV/m]}}$$

- **Kiểm tra đơn vị từng biến (cực dễ nhầm!):**
  - $P_{\text{kW}}$: **[kW]** (chú ý $1\text{ kW} = 1000\text{ W}$).
  - $G$: hệ số tăng ích **tuyến tính (lần)** — nếu đề cho dBi phải đổi $G = 10^{G_{\text{dBi}}/10}$!
  - $h_{1m}, h_{2m}, \lambda_m$: **[m]**.
  - $r_{\text{km}}$: **[km]** ở mẫu số của Vedenski, NHƯNG khi **kiểm tra điều kiện $h_1 h_2 \le \frac{\lambda r}{18}$** thì phải đổi **$r$ sang [m]**!
- **Hệ quả thực chiến:** Sau điểm gãy $r_b$, $E_h \propto 1/r^2$ (**−40 dB/decade**) $\implies$ **Công suất $P_r \propto 1/r^4$**! Đó là lý do các mạng di động (4G/5G) càng nâng cao cột trạm BTS ($h_1$) thì phủ sóng càng khỏe gấp bội ($P_r \propto h_1^2 h_2^2$)!
- **Giới hạn áp dụng:** Chỉ đúng khi đất phẳng, góc lướt nhỏ (nên $R \approx -1$ đúng cho cả phân cực ngang và gần đúng cho phân cực đứng ở rất xa), $\alpha \le \pi/9$, và **trong tầm nhìn thẳng** (chưa bị mặt đất cong che khuất!).

#### (d) Ảnh hưởng của Mặt đất cong ($a = 6{,}370\text{ km}$)
Vì Trái Đất hình cầu, hai cột anten dù cao mấy cũng chỉ nhìn thấy nhau đến đường chân trời:
$$\boxed{r_0 = \sqrt{2a h_1} + \sqrt{2a h_2} = 3.57\left(\sqrt{h_{1m}} + \sqrt{h_{2m}}\right)\ \text{[km]}}$$
*(Với $a = 6{,}370\text{ km}$, $h_{1m}, h_{2m}$ tính bằng **mét**, kết quả $r_0$ ra **kilômét**!)*

Khi tính giao thoa trên mặt đất cong (với điểm phản xạ $C$ cách Tx đoạn $A_1 C$ và cách Rx đoạn $A_2 C$), ta hạ thấp chiều cao anten xuống **chiều cao hiệu dụng**:
$$h_1' = h_1 - \delta h_1,\quad h_2' = h_2 - \delta h_2 \qquad \text{với} \qquad \delta h_1 = \frac{(A_1 C)^2}{2a},\quad \delta h_2 = \frac{(A_2 C)^2}{2a}$$
*(Chú ý đồng nhất đơn vị $A_1 C$ và $a$ cùng theo mét hoặc cùng theo km!)*

---

## PHẦN 4. ẢNH HƯỞNG CỦA TẦNG ĐỐI LƯU ($0\text{–}12\text{ km}$)

### 4.1. Hình dung đời thường (tại sao sóng vô tuyến nhìn "xa hơn" mắt thường?)

Không khí sát mặt đất thì **dày và ẩm**, càng lên cao càng **loãng và khô**. Vì vậy **chiết suất $n$ giảm dần theo độ cao** (giống như một cái lăng kính khổng lồ nằm úp).
- Khi sóng bay ngang, phần **đỉnh sóng** (ở cao hơn, không khí loãng hơn) chạy **nhanh hơn** phần **chân sóng** (ở thấp hơn, không khí đặc hơn).
- Giống như chiếc xe có bánh trái chạy nhanh hơn bánh phải, **tia sóng tự động uốn cong xuống ôm theo mặt cong Trái Đất**!
- Vì vậy, sóng vô tuyến "nhìn vòng qua" đường chân trời xa hơn so với đường thẳng hình học thêm **15%**!

### 4.2. Khúc xạ đối lưu chuẩn, Trái Đất tương đương $k = 4/3$ & Đính chính Slide

Trong tầng đối lưu chuẩn, chỉ số khúc xạ $N = (n - 1)\times 10^6$ giảm theo độ cao với gradient:
$$\frac{dN}{dh} = -4.0 \times 10^{-2}\ \text{N-unit/m} = -40\ \text{N-unit/km} \quad \left(\text{tức } \frac{dn}{dh} = -4.0 \times 10^{-8}\ \text{m}^{-1}\right)$$

**Bán kính cong của tia sóng:**
$$R = \frac{1}{-dn/dh} = \frac{10^6}{-dN/dh\ (\text{N-unit/km})} = \frac{10^6}{40} = \boxed{25{,}000\ \text{km}}$$

> [!IMPORTANT]
> **ĐÍNH CHÍNH LỖI ĐÁNH MÁY Ở SLIDE ET3280 CH.8 TR.19!**
> Slide gốc viết nhầm **`R = 2500 km`** (bị mất một số 0!). Bạn có thể kiểm chứng logic ngay lập tức: bán kính Trái Đất là $a = 6{,}370\text{ km}$. Nếu $R = 2{,}500\text{ km} < a$, tia sóng sẽ cong **gấp hơn cả mặt đất** và đâm sầm xuống đất sau vài km (hiện tượng ống dẫn sóng siêu khúc xạ — *ducting*), **KHÔNG THỂ** ra hệ số $k = 4/3$! Với **$R = 25{,}000\text{ km}$**:
> $$\frac{1}{a_{td}} = \frac{1}{a} - \frac{1}{R} = \frac{1}{6370} - \frac{1}{25000} \implies a_{td} \approx 8{,}548 \approx \frac{4}{3}a \approx 8{,}500\ \text{km}\quad \left(k = \frac{4}{3}\right)$$

**Mẹo kỹ sư "ép thẳng tia sóng":** Thay vì vẽ tia cong trên Trái Đất $a = 6{,}370\text{ km}$, ta **giữ tia thẳng** nhưng thay Trái Đất bằng **Trái Đất tương đương "phẳng hơn"** có bán kính $a_{td} = \frac{4}{3}a \approx 8{,}500\text{ km}$! Khi đó, **cự ly tầm nhìn thẳng có khúc xạ đối lưu** tăng thêm $\sqrt{4/3} - 1 \approx \mathbf{15.5\%}$:
$$\boxed{r_0' = 4.15\left(\sqrt{h_{1m}} + \sqrt{h_{2m}}\right)\ \text{[km]}}$$
*(Ghi chú làm tròn: tính chính xác $\sqrt{2\times 8500}/1000$ với đơn vị m cho $4.12$, còn từ $\sqrt{4/3}\times 3.57$ cho $4.122$, với $a_{td}=8548\text{ km}$ cho $4.135$; giáo trình ET3280 chuẩn hóa lấy **$4.15$**.)*

- **Giới hạn áp dụng:** Chỉ đúng trong điều kiện khí quyển chuẩn (khô ráo, áp suất & nhiệt độ giảm đều). Khi nghịch nhiệt ven biển hoặc sương mù dày, $k$ có thể lệch mạnh (thậm chí $k < 1$ làm "đất phồng lên" chặn mất tia LOS!).

### 4.3. Hấp thụ khí quyển, Suy hao mưa & Pha-đinh (Fading)
1. **Hấp thụ cộng hưởng của khí quyển (chỉ đáng kể ở tần số rất cao):**
   - **Hơi nước ($H_2O$):** Đỉnh hấp thụ mạnh đầu tiên ở **$f \approx 22\text{ GHz}$**.
   - **Khí Oxy ($O_2$):** Đỉnh hấp thụ cực mạnh ở **$f \approx 60\text{ GHz}$** (nên sóng 60 GHz chỉ dùng cự ly ngắn trong nhà, khó bị nghe trộm từ xa!).
2. **Suy hao do mưa:** Trở nên nghiêm trọng khi **bước sóng $\lambda < 10\text{ cm}$ ($f > 3\text{ GHz}$), đặc biệt rất nặng khi $f > 10\text{ GHz}$** (các giọt mưa hấp thụ và tán xạ năng lượng sóng, làm rớt mạnh tuyến vi ba 18 GHz/23 GHz hoặc vệ tinh Ku/Ka!).
3. **Hiện tượng Pha-đinh (Fading — tín hiệu thu trồi sụt thất thường theo thời gian):**
   Do thay đổi nhiệt độ/độ ẩm làm tia sóng đổi hướng, hoặc giao thoa đa đường giữa tia trực tiếp và tia phản xạ (từ mặt đất, lớp khí quyển, tòa nhà). **3 biện pháp khắc phục kinh điển:**
   - **Phân tập không gian (Space Diversity):** Lắp 2 anten thu ở **2 độ cao khác nhau** (hoặc cách nhau $\ge 10\lambda$–vài trăm $\lambda$). Khi anten trên rơi vào hố triệt tiêu, anten dưới vẫn đang ở đỉnh sóng!
   - **Phân tập tần số (Frequency Diversity):** Phát đồng thời trên **2 tần số cách nhau** (một kênh bị fading sâu thì kênh kia vẫn sống).
   - **Dự trữ Biên fading (Fade Margin):** Thiết kế công suất thu dư ra **$10\text{–}20\text{ dB}$** (hoặc hơn với tuyến vi ba quan trọng) trên mức ngưỡng tối thiểu! *(Thực tế Viettel còn kết hợp thêm **ATPC** — tự động tăng công suất phát khi trời mưa, **ACM** — tự hạ bậc điều chế 256-QAM $\to$ QPSK để giữ tuyến không đứt, và **bảo vệ tuyến vòng / định tuyến dự phòng**!)*

---

## PHẦN 5. LINK BUDGET HỆ THỐNG VIỄN THÔNG HOÀN CHỈNH (CHUẨN KỸ SƯ VIETTEL)

![Biểu đồ thác nước Link Budget tuyến vi ba 5.8 GHz 15 km](images/fig04_thac_nuoc_link_budget_vien_thong.png)

### 5.1. Hình dung đời thường ("Bảng thu – chi tiền lương" của mỗi decibel)

Hãy tưởng tượng **Link Budget** giống như **sổ thu chi tiền**:
- Bạn lãnh lương **$P_{tx}$** từ máy phát (đổi sang **dBm** để cộng trừ cho sướng tay!).
- Đi qua dây cáp phát bị "rơi ví" mất **$-L_{tx}$** dB.
- Lắp cái loa định hướng (**anten phát**) khuếch đại tập trung lên **$+G_{tx}$** dBi $\implies$ tổng sức mạnh bắn ra khỏi anten là **$EIRP$**.
- Ra ngoài trời, khoảng cách càng xa càng "hao xăng" kinh khủng (**$-FSPL$**, thường mất tới $100\text{–}140\text{ dB}$!).
- Gặp mưa, lệch phân cực, vật cản bị trừ thêm **$-L_{\text{môi trường/PLF}}$**.
- Về tới anten thu được "bơm lại" **$+G_{rx}$** dBi, qua dây cáp thu rơi mất **$-L_{rx}$** dB $\implies$ tiền còn lại trong ví máy thu là **$P_{rx}$ (dBm)**.
- Trong phòng máy thu luôn có tiếng **nhiễu nhiệt nền ($N$)** rè rè; tín hiệu phải cao hơn nền nhiễu ít nhất **$SNR_{\min}$** mới giải mã được (đó là ngưỡng tối thiểu **$MDS$**).
- Khoảng dư **$M = P_{rx} - MDS$** gọi là **Biên dự trữ đường truyền (Link Margin / Fade Margin)** — chính là "quỹ tiết kiệm" để sống sót khi trời mưa to gió lớn!

---

### 5.2. Chuỗi 5 công thức vàng Link Budget (cộng trừ 100% theo dB / dBm!)

1. **Công suất bức xạ đẳng hướng tương đương ($EIRP$):**
   $$EIRP_{\text{dBm}} = P_{tx,\text{dBm}} - L_{\text{cáp,tx}} + G_{tx,\text{dBi}}$$
   *(Mẹo đổi W/mW $\leftrightarrow$ dBm: $P_{\text{dBm}} = 10\log_{10}(P_{\text{mW}}) = 10\log_{10}(P_{\text{W}}) + 30$. Ví dụ: $1\text{ mW} = 0\text{ dBm}$, $1\text{ W} = 30\text{ dBm}$.)*

2. **Suy hao đường truyền không gian tự do ($FSPL$):**
   $$FSPL_{\text{dB}} = 20\log_{10}\!\left(\frac{4\pi R}{\lambda}\right) = \begin{cases} 32.44 + 20\log_{10}(f_{\text{MHz}}) + 20\log_{10}(R_{\text{km}}) \\ 92.45 + 20\log_{10}(f_{\text{GHz}}) + 20\log_{10}(R_{\text{km}}) \end{cases}$$

3. **Công suất tín hiệu về tới đầu vào máy thu ($P_{rx}$):**
   $$P_{rx,\text{dBm}} = EIRP_{\text{dBm}} - FSPL_{\text{dB}} - L_{\text{môi trường/mưa/PLF}} + G_{rx,\text{dBi}} - L_{\text{cáp,rx}}$$

4. **Nhiễu nhiệt nền ($N$) & Độ nhạy máy thu ($MDS$ — Minimum Detectable Signal):**
   - Tại nhiệt độ phòng chuẩn $T_0 = 290\text{ K}$: $k_B T_0 = 4.00\times 10^{-21}\text{ W/Hz} \implies \mathbf{-174\text{ dBm/Hz}}$!
   $$N_{\text{dBm}} = -174 + 10\log_{10}(B_{\text{Hz}}) + NF_{\text{dB}}$$
   $$MDS_{\text{dBm}} = N_{\text{dBm}} + SNR_{\min,\text{dB}}$$
   *(Giải thích: $B_{\text{Hz}}$ là **băng thông tín hiệu** tính bằng **Hz** — $1\text{ MHz} = 10^6\text{ Hz}, 20\text{ MHz} = 20\times 10^6\text{ Hz}$! $NF_{\text{dB}}$ là hệ số tạp âm máy thu; $SNR_{\min,\text{dB}}$ là tỷ số tín/tạp tối thiểu để giải điều chế.)*

5. **Biên dự trữ đường truyền (Link Margin / Fade Margin):**
   $$\boxed{M_{\text{dB}} = P_{rx,\text{dBm}} - MDS_{\text{dBm}}}$$
   - **$M < 0$:** Đứt tuyến ngay cả khi trời nắng đẹp!
   - **$0 \le M < 10\text{ dB}$:** Rất mong manh, chỉ cần trời đổ mưa hay cây rung là rớt mạng!
   - **$M \ge 10\text{–}15\text{ dB}$:** Đạt chuẩn cơ bản (tuyến vi ba trục chính/Backhaul Viettel thường yêu cầu $15\text{–}30\text{ dB}$ tùy cự ly & vùng mưa!).

---

## PHẦN 6. 3 VÍ DỤ MẪU TỪNG BƯỚC (ĐÃ KIỂM CHỨNG BẰNG PYTHON)

*(Lưu ý: Toàn bộ số liệu dưới đây khác hoàn toàn với `Bai_08_DeKiemTra.md`!)*

### 🟢 Ví dụ 1 (Siêu dễ — Sóng trời & Bẫy đơn vị tầng điện ly)
**Đề bài:** Lớp F2 ban đêm có mật độ điện tử cực đại $N_e = 5\times 10^5\text{ e/cm}^3$ ($= 5\times 10^{11}\text{ e/m}^3$).
- (a) Tính tần số tới hạn $f_c$ khi bắn sóng thẳng đứng lên trời (đối chiếu bằng cả 2 cặp đơn vị).
- (b) Nếu phát sóng ngắn ở $f = 10\text{ MHz}$, góc tới hạn $\theta_{th}$ để phản xạ là bao nhiêu độ?
- (c) Với sóng vệ tinh băng Ku ($f = 12\text{ GHz}$), giá trị $80.8 N_e / f^2$ bằng bao nhiêu? Sóng có phản xạ được không?

**Giải từng bước:**
- **(a) Tần số tới hạn $f_c$ (bắn thẳng đứng $\sin\theta_{th} = 0$):**
  - *Cách 1 (chuẩn SI: $N_e$ theo $\text{e/m}^3$, $f$ theo $\text{Hz}$):*
    $$f_c = \sqrt{80.8 \times 5\times 10^{11}} = \sqrt{4.04\times 10^{13}} \approx 6{,}356{,}099\text{ Hz} \approx \mathbf{6.36\text{ MHz}}$$
  - *Cách 2 (cặp $\text{e/cm}^3$ & $\text{kHz}$):*
    $$f_c\ (\text{kHz}) = \sqrt{80.8 \times 5\times 10^5} = \sqrt{4.04\times 10^7} \approx 6{,}356.10\text{ kHz} = \mathbf{6.36\text{ MHz}}$$
  $\rightarrow$ Hai cách khớp nhau **tuyệt đối**!
- **(b) Góc tới hạn tại $f = 10\text{ MHz} = 10^7\text{ Hz}$:**
  $$\frac{80.8\, N_e}{f_{\text{Hz}}^2} = \frac{80.8 \times 5\times 10^{11}}{(10^7)^2} = \frac{4.04\times 10^{13}}{10^{14}} = 0.4040$$
  $$\sin\theta_{th} = \sqrt{1 - 0.4040} = \sqrt{0.5960} \approx 0.7720 \implies \theta_{th} = \arcsin(0.7720) \approx \mathbf{50.53^\circ}$$
  *(Mọi tia bắn xiên hơn $50.53^\circ$ so với phương thẳng đứng sẽ dội ngược về Trái Đất!)*
- **(c) Kiểm tra sóng vệ tinh Ku ($f = 12\text{ GHz} = 1.2\times 10^{10}\text{ Hz}$):**
  $$\frac{80.8\, N_e}{f_{\text{Hz}}^2} = \frac{4.04\times 10^{13}}{(1.2\times 10^{10})^2} = \mathbf{2.81 \times 10^{-7}} \approx 0 \implies n \approx 1$$
  $\rightarrow$ Tầng điện ly hoàn toàn trong suốt, sóng vệ tinh **xuyên thẳng** ra không gian!

---

### 🟡 Ví dụ 2 (Trung bình — Miền Fresnel, Giao thoa 2 tia, Vedenski & Mặt đất cong)

#### Phần A — Thiết kế cột thu vi ba vượt ngọn đồi (Fresnel)
**Đề bài:** Tuyến vi ba ở $f = 7.5\text{ GHz}$ ($\lambda = \frac{3\times 10^8}{7.5\times 10^9} = 0.04\text{ m}$), tổng chiều dài $L = 8\text{ km}$. Có ngọn đồi cao $h = 35\text{ m}$ cách trạm phát $l_1 = 3\text{ km}$, cách trạm thu $l_2 = 5\text{ km}$. Cột phát cao $h_1 = 20\text{ m}$ (coi mặt đất phẳng). Tính $F_1$, $\Delta h = 0.6 F_1$, và chiều cao tối thiểu cột thu $h_2$.

**Giải từng bước:**
1. *Đổi đơn vị sang mét:* $l_1 = 3{,}000\text{ m}$, $l_2 = 5{,}000\text{ m}$, $l_1 + l_2 = 8{,}000\text{ m}$, $\lambda = 0.04\text{ m}$.
2. *Bán kính Fresnel thứ nhất tại đỉnh đồi:*
   $$F_1 = \sqrt{\frac{3000 \times 5000 \times 0.04}{8000}} = \sqrt{75} \approx \mathbf{8.66\text{ m}}$$
3. *Khoảng hở tối thiểu:*
   $$\Delta h = 0.6\, F_1 = 0.6 \times 8.660 \approx \mathbf{5.20\text{ m}}$$
4. *Chiều cao tối thiểu cột thu (tam giác đồng dạng):*
   $$h_2 = 20 + \left[(35 + 5.196) - 20\right] \times \frac{8000}{3000} = 20 + 20.196 \times 2.6667 \approx \mathbf{73.86\text{ m}}$$

#### Phần B — Giao thoa 2 tia, Vedenski & Đối lưu
**Đề bài:** Tuyến VHF ở $f = 150\text{ MHz}$ ($\lambda = 2\text{ m}$), $P = 2\text{ kW}$, $G = 2$, $h_1 = 25\text{ m}$, $h_2 = 9\text{ m}$, cự ly $r = 12\text{ km}$.
- (1) Kiểm tra tầm nhìn thẳng không khúc xạ ($r_0$) và có khúc xạ đối lưu ($r_0'$).
- (2) Kiểm tra điều kiện Vedenski ($h_1 h_2 \le \lambda r / 18$), tính $E_{h0}$ (tự do) và $E_h$ (Vedenski), rồi đối chiếu với công thức 2 tia gốc.

**Giải từng bước:**
1. *Tầm nhìn thẳng:*
   $$r_0 = 3.57(\sqrt{25} + \sqrt{9}) = 3.57 \times 8 = \mathbf{28.56\text{ km}}$$
   $$r_0' = 4.15(\sqrt{25} + \sqrt{9}) = 4.15 \times 8 = \mathbf{33.20\text{ km}}$$
   *(Lưu ý: nếu tính đúng từ $\sqrt{4/3}\times 3.57$ sẽ ra $32.98\text{ km}$, sai lệch $< 1\%$ so với hệ số $4.15$ của slide.)* Vì $r = 12\text{ km} < r_0 < r_0'$, hai trạm nằm **hoàn toàn trong tầm nhìn thẳng**!
2. *Kiểm tra điều kiện Vedenski (BẪY: đổi $r = 12\text{ km} = 12{,}000\text{ m}$!):*
   - Vế trái: $h_1 h_2 = 25 \times 9 = 225\text{ m}^2$.
   - Vế phải: $\dfrac{\lambda r}{18} = \dfrac{2 \times 12{,}000}{18} = 1{,}333.3\text{ m}^2$.
   - So sánh: $225 \le 1{,}333.3$ (**THỎA MÃN**, góc $\alpha = \frac{2\pi\cdot 225}{12000\cdot 2} \approx 3.38^\circ \ll 20^\circ$!).
3. *Trường không gian tự do vs Vedenski:*
   $$E_{h0} = \frac{173\sqrt{2 \times 2}}{12} = \frac{346}{12} \approx \mathbf{28.83\text{ mV/m}}$$
   $$E_{h,\text{Ved}} = \frac{2.18\sqrt{2 \times 2}\times 25 \times 9}{12^2 \times 2} = \frac{2.18 \times 2 \times 225}{288} \approx \mathbf{3.41\text{ mV/m}}$$
   *Kiểm chứng chéo bằng công thức 2 tia gốc:* $E_h = \frac{346.4\sqrt{4}}{12}\left|\sin\!\left(\frac{2\pi\cdot 225}{24000}\right)\right| \approx \mathbf{3.40\text{ mV/m}}$ (sai số chỉ **$0.22\%$**!). Thấy rõ: nhờ mặt đất triệt tiêu, trường tụt từ $28.8\text{ mV/m}$ xuống còn $3.4\text{ mV/m}$ (mất gần $18.5\text{ dB}$!).

---

### 🔴 Ví dụ 3 (Thực chiến Viettel — Link Budget tuyến vi ba 5.8 GHz / 15 km, khớp đúng **Hình 04**)
**Đề bài:** Thiết kế tuyến vi ba Backhaul ở **$f = 5.8\text{ GHz}$**, cự ly **$R = 15\text{ km}$**, băng thông **$B = 20\text{ MHz}$**. Máy phát $P_{tx} = 27\text{ dBm}$ ($0.5\text{ W}$), cáp phát $L_{tx} = 2\text{ dB}$, anten phát $G_{tx} = 24\text{ dBi}$. Suy hao mưa + lệch phân cực $L_{\text{env}} = 6\text{ dB}$. Anten thu $G_{rx} = 24\text{ dBi}$, cáp thu $L_{rx} = 2\text{ dB}$, tạp âm máy thu $NF = 5\text{ dB}$, yêu cầu $SNR_{\min} = 14\text{ dB}$.

**Giải từng bước:**
1. **$EIRP$:**
   $$EIRP = 27.0 - 2.0 + 24.0 = \mathbf{+49.00\text{ dBm}}$$
2. **$FSPL$ (đối chiếu 2 công thức):**
   $$FSPL = 92.45 + 20\log_{10}(5.8) + 20\log_{10}(15) = 92.45 + 15.27 + 23.52 = \mathbf{131.24\text{ dB}}$$
   *(Kiểm tra bằng MHz: $32.44 + 20\log_{10}(5800) + 20\log_{10}(15) = 131.23\text{ dB}$ — khớp hoàn hảo!)*
3. **Công suất thu $P_{rx}$:**
   $$P_{rx} = 49.00 - 131.24 - 6.00 + 24.00 - 2.00 = \mathbf{-66.24\text{ dBm}}$$
4. **Sàn nhiễu nhiệt $N$ & Độ nhạy $MDS$:**
   $$N = -174 + 10\log_{10}(20\times 10^6) + 5 = -174 + 73.01 + 5 = \mathbf{-95.99\text{ dBm}}$$
   $$MDS = -95.99 + 14.0 = \mathbf{-81.99\text{ dBm}}$$
5. **Biên dự trữ Fade Margin $M$:**
   $$M = (-66.24) - (-81.99) = \mathbf{+15.75\text{ dB}}\quad (\ge 15\text{ dB} \implies \text{ĐẠT!})$$
6. **Câu hỏi phỏng vấn Viettel:** *Nếu gặp cơn mưa giông lớn làm suy hao tăng thêm $18\text{ dB}$ thì chuyện gì xảy ra?*
   - Margin mới: $M_{\text{mưa}} = 15.75 - 18 = \mathbf{-2.25\text{ dB} < 0} \implies$ **ĐỨT TUYẾN!**
   - **Cách xử lý chuẩn kỹ sư:** (1) Nâng đường kính chảo parabol (tăng $G_{tx}, G_{rx}$ mỗi bên $+3\text{–}6\text{ dBi}$), (2) Rút ngắn cáp RF hoặc đưa khối vô tuyến **ODU** lên sát anten, (3) Bật **ACM** tự hạ điều chế để giảm $SNR_{\min}$, hoặc (4) Lắp **phân tập không gian / tuyến dự phòng**!

---

## PHẦN 7. BẢNG CHECKLIST "CHỐNG SAI NGU" TRƯỚC KHI LÀM BÀI KIỂM TRA

| Hạng mục | Công thức nhớ nhanh | Bẫy đơn vị hay mất điểm nhất! |
|---|---|---|
| Tần số điện ly | $\sin\theta_{th} = \sqrt{1 - 80.8 N_e / f^2}$ | **$N_e$[e/m³] đi với $f$[Hz]**; **$N_e$[e/cm³] đi với $f$[kHz]**! |
| Miền Fresnel | $F_1 = \sqrt{\frac{l_1 l_2 \lambda}{l_1+l_2}}$, $\Delta h \ge 0.6 F_1$ | Đổi $l_1, l_2$ từ **km → m** trước khi tính $F_1$! |
| Chiều cao cột thu | $h_2 = h_1 + [(h+\Delta h) - h_1]\frac{l_1+l_2}{l_1}$ | Tỷ số $\frac{l_1+l_2}{l_1}$ cùng đơn vị là được |
| 2 tia / Vedenski | $E_h = \frac{2.18\sqrt{PG}\,h_1 h_2}{r_{\text{km}}^2 \lambda_m}$ | $P$ theo **kW**, $G$ **lần**, $r$ ở mẫu số **km**, nhưng check $h_1 h_2 \le \frac{\lambda r}{18}$ phải đổi **$r$ sang m**! |
| Mặt đất cong | $r_0 = 3.57(\sqrt{h_1}+\sqrt{h_2})$, $r_0' = 4.15(\sqrt{h_1}+\sqrt{h_2})$ | $h_1, h_2$ theo **m**, $r_0$ ra **km**! Nhớ $R = \mathbf{25{,}000\text{ km}}$ (không phải $2500$!) |
| Link Budget | $P_{rx} = EIRP - FSPL - L + G_{rx} - L_{rx}$ | $FSPL$: $92.45$ dùng **$f_{\text{GHz}}$**, $32.44$ dùng **$f_{\text{MHz}}$**; $N$: $B$ đổi sang **Hz**! |
| Margin | $M = P_{rx} - MDS$ | Trừ 2 số âm cẩn thận: $(-66) - (-82) = +16\text{ dB}$! |

---
*Chúc bạn học chắc như đinh đóng cột! Khi đã nắm rõ từng hình ảnh và tự bấm lại được 3 ví dụ trên, hãy mở file `Bai_08_DeKiemTra.md` để tự thử sức 100% không xem đáp án!*

---

## 8. 🩹 Góc Gỡ Rối & 3 Bài Toán Thực Chiến Viễn Thông Viettel (Độ cong Trái Đất, Cứu Link Budget & Faraday Vệ tinh)

> **Bối cảnh nâng cấp (Sau Vòng 1 — 8.50/10):** Bạn đã nắm cực chắc toàn bộ công thức nền và không sai bất kỳ đơn vị nào! Tuy nhiên, để chạm ngưỡng **10/10 chuẩn kỹ sư RF/Viễn thông Viettel**, cần vá triệt để **3 lỗ hổng thực chiến**:
> 1. **Độ lồi bụng Trái Đất ($h_{\text{lồi}}$)** trong bài Fresnel tuyến dài & **chiều cao hiệu dụng ($h_1', h_2'$)** trong Vedenski mặt đất cong.
> 2. **Giải ngược cự ly tối đa ($R_{\max}$)**, **cứu Link Budget UAV ngay tại Trạm mặt đất (không tốn pin bay)** & **cầu nối $E_h$ (RMS) $\to P_r$ (dBm)**.
> 3. **Hiệu ứng Faraday Rotation** (vì sao vệ tinh chuộng phân cực tròn CP) & **2 đỉnh hấp thụ khí quyển** $22.2\text{ GHz}$ ($H_2O$) / $60\text{ GHz}$ ($O_2$).

![Gỡ rối Vòng 1 Bài 08: Độ cong Trái Đất, Faraday vệ tinh, hấp thụ khí quyển và cứu Link Budget](./images/fix08_do_cong_trai_dat_faraday_va_cuu_tuyen.png)

---

### 8.1. Lỗ hổng 1 — Băm nhỏ Độ lồi bụng Trái Đất ($h_{\text{lồi}}$) & Chiều cao hiệu dụng ($h_1', h_2'$)

#### (a) Hình dung đời thường
Hãy tưởng tượng bạn và người bạn đứng trên hai đầu **cầu vồng khổng lồ** (mặt cong Trái Đất). Một tòa nhà cao $30\text{ m}$ xây ở giữa cầu **bị chính cái lưng cầu đẩy cao thêm** so với đường thẳng nối chân hai bạn! Nếu tuyến ngắn ($1\text{–}3\text{ km}$), cái lưng cầu chỉ lồi vài cm nên bỏ qua được. Nhưng với **tuyến vi ba dài $10\text{–}40\text{ km}$**, lưng cầu lồi lên **hàng mét tới hàng chục mét** — đủ để chọc thủng vùng $0.6\,F_1$ và **làm đứt tuyến hoàn toàn**!

#### (b) Quy trình 3 bước siêu dễ — Fresnel có xét Độ cong Trái Đất (Slide Ch.8 tr.22)
- **Bước 1 — Tính độ lồi bụng Trái Đất tại vị trí vật cản (hệ số đối lưu chuẩn $k = 4/3$, $a = 6{,}370\text{ km} \implies 2ka \approx 16{,}987\text{ km}$):**
  $$h_{\text{lồi}} = \frac{l_1 \cdot l_2}{2\,k\,a}\quad \text{(nếu cùng đơn vị mét)}$$
  Hoặc công thức bấm máy siêu nhanh (khi $l_{1,\text{km}}, l_{2,\text{km}}$ tính bằng **km**, kết quả ra **mét**!):
  $$\boxed{h_{\text{lồi}}\ \text{[m]} = \frac{l_{1,\text{km}} \cdot l_{2,\text{km}}}{12.74 \cdot k}} \qquad \left(\text{kiểm tra: } 2a = 12{,}740\text{ km} = 12.74 \times 10^3\text{ km}\right)$$
- **Bước 2 — Cộng độ lồi vào chiều cao vật cản thực:**
  $$h_{\text{eff}} = h + h_{\text{lồi}}\ \text{[m]}$$
- **Bước 3 — Tính $F_1$, $\Delta h = 0.6\,F_1$ và thay $h_{\text{eff}}$ vào công thức tam giác đồng dạng tính $h_2$:**
  $$h_2 = h_1 + \left[(h + h_{\text{lồi}} + \Delta h) - h_1\right]\frac{l_1 + l_2}{l_1}$$

#### (c) Quy trình 3 bước — Vedenski trên Mặt đất cong (Slide Ch.8 tr.15)
Khi mặt đất cong xuống quanh điểm phản xạ $C$ (bán kính Trái Đất tương đương $a_{td} = k a \approx 8{,}500\text{ km}$), độ cao hiệu dụng của 2 cột so với **mặt phẳng tiếp tuyến tại $C$** đều bị "sụt" đi:
- **Bước 1 — Tìm vị trí điểm phản xạ $C$ (từ tam giác đồng dạng theo độ cao 2 cột):**
  $$A_1 C = r\frac{h_1}{h_1 + h_2}, \qquad B_1 C = r\frac{h_2}{h_1 + h_2}$$
- **Bước 2 — Tính độ sụt chiều cao $\delta h_1, \delta h_2$ (chú ý đồng nhất đơn vị theo mét khi chia!):**
  $$\delta h_1 = \frac{(A_1 C)^2}{2\,a_{td}}, \qquad \delta h_2 = \frac{(B_1 C)^2}{2\,a_{td}}$$
- **Bước 3 — Hạ chiều cao hiệu dụng rồi thay vào Vedenski:**
  $$h_1' = h_1 - \delta h_1, \qquad h_2' = h_2 - \delta h_2 \implies E_h' = \frac{2.18\sqrt{P_{\text{kW}} G}\, h_{1m}'\, h_{2m}'}{r_{\text{km}}^2\,\lambda_m}\ \text{[mV/m]}$$
  *(Giới hạn: Nếu $h_1' \le 0$ hoặc $h_2' \le 0$, điểm phản xạ đã vượt khỏi chân trời $\implies$ mất tầm nhìn thẳng, không dùng được Vedenski nữa!)*

---

### 8.2. Lỗ hổng 2 — Giải ngược $R_{\max}$, Cứu tuyến UAV & Cầu nối $E_h$ (RMS) $\to P_r$ (dBm)

#### (a) Công thức vàng giải ngược cự ly tối đa $R_{\max}$
Trong không gian tự do, $FSPL$ tăng theo $20\log_{10}(R)$. Vì vậy, nếu tuyến ở cự ly $R$ bị **thiếu $\Delta M = M_{\text{yc}} - M_{\text{hiện tại}}$ [dB]**, ta cần kéo ngắn cự ly để giảm $FSPL$ đi đúng $\Delta M$ dB:
$$20\log_{10}\!\left(\frac{R_{\max}}{R}\right) = -\Delta M \implies \boxed{R_{\max} = R \cdot 10^{-\Delta M / 20}}$$
*(Nhẩm nhanh: **thiếu $6\text{ dB}$** $\implies$ phải cắt đôi cự ly ($R_{\max} = R/2$)! **thiếu $3\text{ dB}$** $\implies$ giảm còn $\approx 70.7\%$ cự ly!)*

#### (b) 4 đòn bẩy cứu Link Budget UAV (Ưu tiên Trạm mặt đất — 0 tốn pin, 0 nặng tải bay!)
1. **Tăng tăng ích anten thu $G_{rx}$:** Đổi anten omni trên mặt đất sang **Yagi / Patch Array / Parabol** (có thể thêm bộ tự bám *Antenna Tracker*), cứu ngay **$+3$ đến $+10\text{ dB}$**!
2. **Giảm tổn hao cáp thu $L_{rx}$ & hạ tạp âm $NF$:** Lắp **LNA (Low Noise Amplifier)** ngay sát chân anten mặt đất để bỏ đoạn cáp đồng trục dài suy hao cao (cứu ngay **$+1.5$ đến $+4\text{ dB}$**)!
3. **Giảm băng thông tín hiệu $B$ (nếu chấp nhận tốc độ bit thấp hơn):** Vì $N = -174 + 10\log_{10}(B) + NF$, cứ **giảm $B$ một nửa** là sàn nhiễu giảm ngay **$3\text{ dB}$**!
4. **Dùng kỹ thuật mã hóa kênh / hạ bậc điều chế (FEC / QPSK thay 16-QAM):** Giảm yêu cầu $SNR_{\min}$ để hạ ngưỡng $MDS$ xuống vài dB.

#### (c) Cầu nối chuẩn từ cường độ trường hiệu dụng $E_h$ (RMS) sang công suất thu $P_r$ (dBm)
Thực hiện đúng **3 bước** (không bao giờ quên đổi mV/m $\to$ V/m!):
1. **Bước 1 — Mật độ công suất sóng tới $W_i$ ($\text{W/m}^2$):**
   $$W_i = \frac{E_h^2}{\eta_0} = \frac{E_h^2}{120\pi}\quad \text{[W/m}^2\text{]}$$
   > **BẪY SỐ 1 (RMS vs Đỉnh):** Trong Vedenski và ET3280, **$E_h$ ĐÃ LÀ GIÁ TRỊ HIỆU DỤNG (RMS)** nên công thức là **$E_h^2 / (120\pi)$ — TUYỆT ĐỐI KHÔNG chia 2!** Chỉ khi đề cho **biên độ đỉnh $E_0 = \sqrt{2} E_h$** mới phải viết $W_i = \dfrac{E_0^2}{2 \cdot 120\pi}$!
2. **Bước 2 — Khẩu độ hiệu dụng anten thu $A_{em,r}$ ($\text{m}^2$):**
   $$A_{em,r} = \frac{\lambda^2}{4\pi}\,G_r\quad \text{[m}^2\text{]} \qquad (\text{với Dipole }\lambda/2:\; G_r = 1.643)$$
3. **Bước 3 — Công suất thu $P_r$ (W & dBm):**
   $$P_r = W_i \cdot A_{em,r}\ \text{[W]} \implies P_{r,\text{dBm}} = 10\log_{10}(P_r) + 30$$

---

### 8.3. Lỗ hổng 3 — Hiệu ứng Faraday Rotation & 2 Đỉnh Hấp thụ Khí quyển ($22.2\text{ GHz}$ & $60\text{ GHz}$)

#### (a) Faraday Rotation — Tại sao vệ tinh chuộng phân cực tròn (CP)?
- Khi sóng vô tuyến đi xuyên qua **tầng điện ly có từ trường Trái Đất $\vec{B}_0$**, một sóng **phân cực thẳng (LP)** có thể xem là tổng của 2 sóng tròn ngược chiều (RHCP + LHCP) chạy với **vận tốc pha khác nhau**!
- Kết quả là khi chui ra khỏi tầng điện ly, mặt phẳng phân cực của sóng LP **bị xoắn một góc $\Delta\Omega$**:
  $$\Delta\Omega \propto \frac{\int N_e\, B_\parallel\, ds}{f^2}$$
- Vì mật độ điện tử $N_e$ thay đổi liên tục (ngày/đêm, bão từ Mặt Trời), góc $\Delta\Omega$ nhảy loạn xạ (đặc biệt **rất mạnh ở băng thấp L/S** như GPS $1.5\text{ GHz}$!). Nếu anten thu dùng LP, hệ số phối hợp phân cực $PLF = \cos^2(\Delta\Omega)$ có thể tụt xuống gần **$0$ (mất sạch sóng!)**.
- **Giải pháp hoàn hảo:** Dùng **phân cực tròn (CP — RHCP/LHCP)** như **GPS, VinaSat, Starlink**! Vì sóng CP quay tròn đều đặn nên dù có bị trễ pha Faraday bao nhiêu độ đi nữa, **nó vẫn là sóng RHCP thuần khiết** $\implies PLF = 1$ (**mất 0 dB**)! *(Thêm một điểm cộng: người dùng cầm máy GPS nghiêng góc nào cũng vẫn bắt tốt sóng!)*

#### (b) Bản đồ hấp thụ khí quyển ($1\text{–}100\text{ GHz}$ — xem Panel 3 Hình gỡ rối!)
- **Các "cửa sổ vàng" (suy hao thấp, truyền xa):** dưới **$15\text{ GHz}$** (4G/5G, Wi-Fi, vi ba C/X/Ku), quanh **$35\text{ GHz}$** (radar) và quanh **$94\text{ GHz}$** (radar xuyên mây/sương mù).
- **Đỉnh hấp thụ 1 — Hơi nước ($H_2O$) tại $f = 22.2\text{ GHz}$:** suy hao riêng khoảng **$0.2\text{ dB/km}$** ở mực nước biển (làm các tuyến vi ba $23\text{ GHz}$ phải lưu ý cự ly & mưa ẩm).
- **Đỉnh hấp thụ 2 — Khí Oxy ($O_2$) khổng lồ tại $f = 60\text{ GHz}$:** suy hao riêng lên tới **$\sim 15\text{ dB/km}$** (đi $2\text{ km}$ là mất toi $30\text{ dB} = 1000$ lần công suất!).
  - **Vì sao nhược điểm này lại là "vũ khí bí mật"?** Chính vì tín hiệu **tự tắt ngấm sau vài trăm mét đến 1 km**, liên kết **$60\text{ GHz}$ (WiGig, liên kết tầm ngắn quân sự / vệ tinh–vệ tinh / phòng họp mật)** có tính **chống nghe lén cực cao (LPI — Low Probability of Intercept)** và **tái sử dụng tần số siêu dày** mà không lo nhiễu chéo giữa các trạm cách nhau vài km!

---

### 8.4. 2 Ví dụ mẫu gỡ rối (đã kiểm chứng bằng Python — khác hẳn số liệu đề Vòng 2!)

#### 🟢 Ví dụ gỡ rối A — Độ cong Trái Đất (Fresnel & Vedenski) + Đổi $E_h'$ sang $P_r$
1. **Phần A1 (Fresnel 20 km):** Tuyến **$f = 5\text{ GHz}$** ($\lambda = 0.06\text{ m}$), dài **$20\text{ km}$**, đồi chính giữa ($l_1 = l_2 = 10\text{ km}$) cao **$h = 28\text{ m}$**, cột phát **$h_1 = 30\text{ m}$**, $k = 4/3$ ($a = 6370\text{ km}$).
   - *Độ lồi bụng đất:* $h_{\text{lồi}} = \dfrac{10 \times 10}{12.74 \times (4/3)} \approx \mathbf{5.89\text{ m}}$.
   - *Bán kính Fresnel & khoảng hở:* $F_1 = \sqrt{\dfrac{10000 \times 10000 \times 0.06}{20000}} = \sqrt{300} \approx \mathbf{17.32\text{ m}} \implies \Delta h = 0.6 \times 17.32 \approx \mathbf{10.39\text{ m}}$.
   - *Chiều cao tối thiểu cột thu (đã cộng độ lồi):*
     $$h_2 = 30 + \left[(28 + 5.89 + 10.39) - 30\right]\frac{20}{10} = 30 + 14.28 \times 2 \approx \mathbf{58.56\text{ m}}$$
     *(Nếu quên $h_{\text{lồi}}$, bạn chỉ xây $46.78\text{ m}$ — **thấp hụt tới $11.77\text{ m}$**, làm đứt tuyến ngay!)*
2. **Phần A2 (Vedenski mặt đất cong $\to P_r$):** Tuyến **$f = 200\text{ MHz}$** ($\lambda = 1.5\text{ m}$), $P = 0.5\text{ kW}$, $G = 3$, $h_1 = 40\text{ m}$, $h_2 = 20\text{ m}$, $r = 18\text{ km}$, $a_{td} = 8500\text{ km}$.
   - *Điểm phản xạ $C$:* $A_1 C = 18\frac{40}{60} = \mathbf{12.00\text{ km}}$, $B_1 C = 18\frac{20}{60} = \mathbf{6.00\text{ km}}$.
   - *Độ sụt & chiều cao hiệu dụng:*
     $$\delta h_1 = \frac{(12{,}000)^2}{2\times 8{,}500{,}000} \approx \mathbf{8.47\text{ m}} \implies h_1' = 40 - 8.47 = \mathbf{31.53\text{ m}}$$
     $$\delta h_2 = \frac{(6{,}000)^2}{2\times 8{,}500{,}000} \approx \mathbf{2.12\text{ m}} \implies h_2' = 20 - 2.12 = \mathbf{17.88\text{ m}}$$
   - *Kiểm tra điều kiện Vedenski:* $h_1' h_2' = 563.8 \le \dfrac{1.5 \times 18{,}000}{18} = 1{,}500$ (**ĐẠT!**).
   - *Trường hiệu dụng Vedenski mặt đất cong:*
     $$E_h' = \frac{2.18\sqrt{0.5 \times 3}\times 31.53 \times 17.88}{18^2 \times 1.5} \approx \mathbf{3.10\text{ mV/m}} = 3.10\times 10^{-3}\text{ V/m}$$
     *(Thấp hơn hẳn so với $4.40\text{ mV/m}$ nếu quên độ cong Trái Đất!)*
   - *Đổi sang công suất thu (Dipole $\lambda/2$, $G_r = 1.643$, đồng phân cực, không tổn hao):*
     $$W_i = \frac{(3.097\times 10^{-3})^2}{120\pi} \approx \mathbf{2.55\times 10^{-8}\text{ W/m}^2}, \qquad A_{em,r} = \frac{1.5^2}{4\pi}\times 1.643 \approx \mathbf{0.2942\text{ m}^2}$$
     $$P_r = W_i \cdot A_{em,r} \approx \mathbf{7.49\times 10^{-9}\text{ W}} \implies P_{r,\text{dBm}} = 10\log_{10}(7.487\times 10^{-9}) + 30 \approx \mathbf{-51.26\text{ dBm}}$$

#### 🔴 Ví dụ gỡ rối B — Giải ngược $R_{\max}$ & Cứu tuyến drone không tốn pin
Một tuyến cảm biến drone ($f = 5.8\text{ GHz}$) ở cự ly $R = 8\text{ km}$ đang chỉ đạt **$M = +5.5\text{ dB}$** (thiếu **$\Delta M = 4.5\text{ dB}$** so với yêu cầu $10\text{ dB}$).
- **(a) Nếu giữ nguyên phần cứng, cự ly tối đa $R_{\max}$:**
  $$R_{\max} = 8 \times 10^{-4.5 / 20} = 8 \times 0.5957 \approx \mathbf{4.77\text{ km}}$$
  *(Kiểm tra ngược: $20\log_{10}(4.77/8) = -4.50\text{ dB} \implies$ đúng $M = 10\text{ dB}$!)*
- **(b) Cứu $+4.5\text{ dB}$ ngay tại Trạm mặt đất (giữ nguyên UAV):** Ví dụ nâng anten mặt đất từ Patch đơn ($G_{rx}=8\text{ dBi}$) lên mảng Patch 2×2 ($G_{rx}=12\text{ dBi}$) $\to \mathbf{+4\text{ dB}}$, cộng gắn LNA sát anten cắt cáp dài $\to \mathbf{+2\text{ dB}}$; tổng cứu **$\mathbf{+6\text{ dB} > 4.5\text{ dB}}$** $\implies$ bay xa đủ $8\text{ km}$ vẫn dư Margin **$+11.5\text{ dB}$**!

---
*Hoàn tất nâng cấp Vòng 1! Giờ hãy mở **`Bai_08_DeKiemTra_Vong2.md`** để chinh phục điểm **10/10 tuyệt đối** chuẩn kỹ sư Viễn thông Viettel!*
