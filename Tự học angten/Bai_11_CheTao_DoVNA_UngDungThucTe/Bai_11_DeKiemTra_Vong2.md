# BÀI KIỂM TRA VÒNG 2 (NÂNG CẤP THỰC CHIẾN LAB VNA) — BÀI 11
## Đo Gain Tuyệt Đối `S21`, `Time-Domain Gating`, Bẫy `Dummy Load`, `IFBW` & Thao Tác Vàng Ngoài Lab

- **Thời gian làm bài gợi ý:** 35 – 45 phút
- **Tổng điểm:** **10.0 điểm**
- **Hình thức:** Tự luận + tính toán kỹ thuật (ghi rõ công thức, đơn vị và các bước trung gian; **KHÔNG mở giáo trình khi làm bài**).
- **Hằng số sử dụng:** $c_0 = 2.99792458 \times 10^8\ \text{m/s}$.

---

### Câu 1 (3.0 điểm) — Đo Gain tuyệt đối bằng phương pháp 2 ăng-ten giống hệt nhau (`S21`) & `Time-Domain Gating`
Bạn chế tạo được **2 ăng-ten Patch `5.80 GHz` giống hệt nhau** và muốn đo **Gain tuyệt đối (`dBi`)** ngay trong phòng Lab bình thường (có tường bê tông và bàn kim loại xung quanh) bằng máy VNA 2 cổng (đã hiệu chuẩn `SOLT` đầy đủ và cả 2 ăng-ten đều phối hợp tốt $S_{11} < -15\ \text{dB}$). Bạn đặt 2 ăng-ten đối mặt nhau cùng phân cực ở khoảng cách **$R = 2.50\ \text{m}$** (đã đảm bảo trường xa). Sau khi bật `Time-Domain Gating`, VNA đọc được mức truyền qua **$S_{21} = -40.2\text{ dB}$**.

1. **(1.8 điểm)** Tính bước sóng $\lambda_0$ (`cm`), suy hao không gian tự do `FSPL` (`dB`) và **độ lợi tuyệt đối $G$ (`dBi`)** của mỗi chiếc ăng-ten.
2. **(1.2 điểm)** Giải thích rõ **vai trò của `Time-Domain Gating`** trong tình huống đo trên (so sánh thời gian bay của tia truyền thẳng `LOS` với một tia phản xạ tường đi xa hơn `1.50 m` — tính cụ thể thời gian trễ từng tia theo **`ns`** để chỉ rõ ta cần đặt cửa sổ *Gate* giữ lại đỉnh nào và cắt bỏ đỉnh nào!).

---

### Câu 2 (3.0 điểm) — Bẫy `"S11 đẹp = Tải giả đốt nhiệt"` (`Dummy Load Trap`) & Trade-off `C–C` vs `C–L`
Một kỹ sư trẻ hàn cuộn cảm nối tiếp **$L = 4.7\ \text{nH}$** vào mạch phối hợp cho một ăng-ten **`f₀ = 2.45 GHz`** có điện trở bức xạ/tải **$R_{\text{ant}} = 22.0\ \Omega$**.

1. **(1.6 điểm)** Tính cảm kháng $X_L = \omega L$ (`Ω`). Sau đó tính **điện trở tổn hao nối tiếp $R_{\text{loss}}$ (`Ω`)**, **hiệu suất mạng phối hợp $\eta_{\text{match}}$ (`%`)**, phần trăm công suất bị đốt thành nhiệt và **suy hao xen (`dB`)** cho 2 trường hợp:
   - Trường hợp A: Mua nhầm cuộn cảm thường chất lượng thấp có **$Q_L = 10$**.
   - Trường hợp B: Dùng đúng cuộn cảm **High-Q RF** có **$Q_L = 60$**.
   Cho biết hai trường hợp chênh nhau bao nhiêu `dB` công suất phát ra không khí?
2. **(0.7 điểm)** Giải thích tại sao trên màn hình VNA, cuộn cảm rẻ `Q = 10` thậm chí có thể hiển thị đường **`S11` rất đẹp (`< -20 dB`)**, nhưng khi mang ra ngoài sân trường thì tầm phủ sóng lại tụt rõ rệt?
3. **(0.7 điểm)** Khi thiết kế mạch phối hợp có cả 2 nghiệm **`C–C`** và **`C–L`** (với cuộn cảm nối song song xuống đất `GND`), hãy so sánh ưu/nhược điểm và chỉ rõ **ứng dụng nào nên chọn `C–C`, ứng dụng nào nên chọn `C–L`**.

---

### Câu 3 (2.0 điểm) — Làm chủ `IF Bandwidth (IFBW)`, Sàn nhiễu & Tốc độ quét trên VNA
Bạn đang đo độ truyền qua yếu **`S21 = -58 dB`** trên VNA với cài đặt mặc định **`IFBW = 100 kHz`**. Ở mức này, **sàn nhiễu (`Noise Floor`)** hiện đang ở mức **`-62 dB`** và thời gian quét 1 lần là **`20 ms`** (tín hiệu gần như bị chìm trong nhiễu!).

1. **(1.2 điểm)** Để hạ sàn nhiễu xuống **`-82 dB`** (đạt tỷ số tín hiệu trên nhiễu **`SNR = 24 dB`**), bạn cần cài đặt **`IFBW` mới** bằng bao nhiêu `kHz`? Ghi rõ công thức quy đổi.
2. **(0.8 điểm)** Khi đổi sang `IFBW` mới đó, **thời gian quét 1 lượt** trên VNA tăng lên xấp xỉ bao nhiêu `ms` (hoặc giây)? Trong thực tế phòng Lab, khi nào nên để `IFBW` rộng (~`10 kHz`) và khi nào bắt buộc hạ `IFBW` hẹp (~`1 kHz`)?

---

### Câu 4 (2.0 điểm) — 3 Thao tác vàng phòng Lab VNA chuẩn kỹ sư Viettel
1. **(0.7 điểm)** Sau khi đã chỉnh `Port Extension` bằng cách chừa hở **`Open`** tại chân mạng $\Pi$ và thấy chấm gom sát điểm bên phải Smith Chart, bạn cần thực hiện thêm bước **kiểm chứng chéo bằng `Short`** như thế nào, và kết quả đạt chuẩn phải hiện ra ở đâu trên Smith Chart?
2. **(0.7 điểm)** Mô tả chính xác **kỹ thuật 2 tay siết đầu nối SMA bằng cờ-lê lực `0.9 N·m`** (tay nào giữ cái gì, tay nào vặn cái gì, dừng lại khi nào) và giải thích tại sao xoay thân cáp/đầu nối lại có thể phá hỏng bộ Cal Kit.
3. **(0.6 điểm)** Khi cầm một bo ăng-ten thấy **`S11 = -25 dB` rất đẹp** nhưng nghi ngờ nó đang mắc bẫy "tải giả đốt nhiệt", hãy nêu **2 phương pháp kiểm chứng thực tế** để phân biệt rõ `$S_{11}$ đẹp THẬT` hay `$S_{11}$ đẹp GIẢ`.

---
*Chúc bạn bứt phá vượt mốc 9.0/10.0 và làm chủ hoàn toàn phòng Lab VNA!*
