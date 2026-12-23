# BÀI KIỂM TRA VÒNG 2 — BÀI 12
## Vũ khí Cấp Hệ thống (`S_min`, `EIRP`, `G/T`), `Unit-Cell` HFSS 2020 R1, Ma trận `Decoupling` & Kiểm chứng `ECC_S,max`

- **Thời gian làm bài gợi ý:** 35 – 45 phút
- **Tổng điểm:** **10.0 điểm**
- **Hình thức:** Tự luận + tính toán kỹ thuật (ghi rõ công thức, đơn vị, các bước đổi `dB ↔ tuyến tính` và bước trung gian; tự lực hoàn thành 100%, không mở giáo trình khi làm bài).
- **Hằng số tham chiếu:** Nhiệt độ chuẩn $T_0 = 290\text{ K}$, $kT_0 = -174\text{ dBm/Hz}$.

---

### Câu 1 (3.0 điểm) — 3 thông số quyền lực cấp hệ thống 5G / Radar / Vệ tinh
1. **(1.0 điểm) Độ nhạy máy thu (`Receiver Sensitivity` / `MDS`):** Một máy thu 5G / Radar băng rộng có băng thông **$B = 100\text{ MHz}$**, hệ số nhiễu toàn chuỗi **$NF_{\text{tot}} = 4.2\text{ dB}$**, và yêu cầu tỷ số tín-tạp tối thiểu **$\text{SNR}_{\min} = 10.0\text{ dB}$**.
   - Tính độ nhạy máy thu **$S_{\min}$** (`dBm`).
   - Nếu đội RF tối ưu đầu thu hạ được **`NF_tot` xuống còn `1.2 dB`** (giảm `3.0 dB`), hãy tính $S_{\min}$ mới và cho biết **tầm phủ sóng tối đa trong không gian tự do** tăng lên gấp mấy lần (tính cả phần trăm tăng thêm).
2. **(1.0 điểm) `EIRP` mảng chủ động `AESA`:** Một mảng Radar `X-band` gồm **$N = 256$** phần tử (`16×16`), **mỗi phần tử gắn 1 PA riêng** công suất **$P_{1\text{PA}} = +33.0\text{ dBm}$** *(xấp xỉ `2 W`)*, độ lợi mỗi phần tử **$G_{\text{elem}} = 4.5\text{ dBi}$**, và suy hao đường nối/T/R sau PA **$L_{\text{feed}} = 2.0\text{ dB}$**.
   - Tính **`EIRP`** theo cả **`dBm`** và **`W` / `kW`**.
   - Giải thích ngắn gọn tại sao công thức dùng **`20 log10(N)`** chứ không phải **`10 log10(N)`** (khi nào thì mới dùng `10 log10(N)`?).
3. **(1.0 điểm) Hệ số phẩm chất thu vệ tinh `G/T`:** Một trạm mặt đất thu vệ tinh có độ lợi anten thu **$G_{\text{rx}} = 36.0\text{ dBi}$**, nhiệt độ nhiễu anten hướng trời **$T_A = 45\text{ K}$**, và hệ số nhiễu toàn chuỗi thu **$NF_{\text{tot}} = 2.2\text{ dB}$** (tại $T_0 = 290\text{ K}$).
   - Tính nhiệt độ nhiễu quy đổi đầu thu $T_{\text{rx}}$ (`K`), nhiệt độ nhiễu hệ thống $T_{\text{sys}}$ (`K`), và **`G/T`** (`dB/K`).

---

### Câu 2 (2.5 điểm) — Thiết lập `Unit-Cell` trên HFSS 2020 R1 & Xử lý `Scan Blindness`
1. **(1.5 điểm)** Trình bày rõ ràng **4 bước dựng mô phỏng mảng vô hạn (`Unit-Cell`) trên ANSYS HFSS 2020 R1**, trong đó bắt buộc nêu rõ:
   - Cách khai báo **2 cặp biên `Master / Slave`** trên các mặt nào của mô hình và mục đích của góc $(\theta, \phi)$.
   - Khoảng cách tối thiểu đặt **`Floquet Port`** so với mặt bức xạ, ý nghĩa của **`De-embed`**, và **2 mode sóng cơ bản** cần kích hoạt.
   - Đại lượng đồ thị cần quét để đánh giá khả năng quét tia của mảng.
2. **(1.0 điểm)** Hiện tượng **`Scan Blindness` (mù quét)** biểu hiện như thế nào trên đồ thị **`Active S11(θ)`** và bản chất vật lý nào gây ra nó? Hãy đề xuất **ít nhất 2 cách xử lý cụ thể** để đẩy góc `Scan Blindness` ra ngoài vùng quét yêu cầu.

---

### Câu 3 (2.5 điểm) — Áp dụng Ma trận chọn nhanh `Decoupling` cho 3 bài toán thực tế Viettel
Với **mỗi tình huống PCB thực tế** dưới đây, hãy chọn **1 kỹ thuật `Decoupling` tối ưu nhất**, giải thích **vì sao chọn nó (dựa vào `s/λ₀` và ràng buộc `GND`/băng thông)**, và nêu **1 nhược điểm / lưu ý kỹ thuật** khi triển khai:
1. **(0.85 điểm) Tình huống A:** Bo IoT/thiết bị cầm tay siêu chật, 2 ăng-ten đặt cách nhau chỉ **$s = 0.04\lambda_0$**, mặt đất `GND` liền bên dưới không thể khoét khe.
2. **(0.85 điểm) Tình huống B:** Mảng anten 5G trên PCB đa lớp, khoảng cách mép–mép **$s = 0.22\lambda_0$**, nhưng ngay dưới lớp `L2 GND` là tầng **mạch số và cơ khí tản nhiệt** nên **CẤM TUYỆT ĐỐI khoét hở mặt đất `GND`**.
3. **(0.80 điểm) Tình huống C:** Trạm phát sóng di động `BTS 5G` cần băng thông rộng, **2 cổng đặt trùng cùng 1 vị trí tâm**, yêu cầu cô lập tự nhiên **`> 25 dB`** và cân bằng công suất thu trung bình trong môi trường đô thị đa đường.

---

### Câu 4 (2.0 điểm) — Bẫy cận trên `ECC_S,max` & Ứng xử trung thực trong phòng phỏng vấn
1. **(1.0 điểm)** Một bản báo cáo nội bộ đưa số liệu đo của ăng-ten MIMO 2 cổng đối xứng: **`|S11| = |S22| = -14.0 dB`**, **`|S21| = |S12| = -16.0 dB`**, và khẳng định kết quả bấm máy **`ECC_S = 0.015`**.
   - Hãy tính **cận trên toán học tối đa `ECC_S,max`** bằng bất đẳng thức tam giác và kết luận tuyên bố trên **hợp lệ hay bất hợp lệ** (kèm con số chênh lệch/tỷ lệ rõ ràng).
2. **(1.0 điểm)** Giả sử trong buổi phỏng vấn Viettel VHT, Trưởng phòng RF hỏi xoáy một kỹ thuật chuyên sâu vượt ngoài phạm vi bạn từng tự làm (ví dụ: *"Bạn đã cân chỉnh sai số pha nội bộ TRM ở nhiệt độ `-40°C` đến `+85°C` trên buồng nhiệt chưa?"*). Hãy viết **kịch bản trả lời ngắn gọn theo đúng 4 nhịp `"3 giây xoay trục trung thực"`**.

---
*Chúc bạn bứt phá ngoạn mục đạt chuẩn **10/10 tuyệt đối** cho Bài 12!*
