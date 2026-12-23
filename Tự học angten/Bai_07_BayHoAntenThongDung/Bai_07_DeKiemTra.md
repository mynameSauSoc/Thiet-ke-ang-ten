# 📝 BÀI 07 — ĐỀ KIỂM TRA TỔNG HỢP
### *(Chủ đề: 7 Họ Anten Thông dụng, Microstrip Patch RO4003, Helical, Yagi-Uda, Horn, PCB IFA)*

> **Thời gian làm bài gợi ý:** 45–60 phút · **Tổng điểm:** 10.0 điểm
> **Quy định:** Tự tư duy 100%, không mở giáo trình khi làm bài. Ghi rõ từng bước tính toán, đơn vị và lời giải thích ngắn gọn. Lấy tốc độ ánh sáng $c = 3 \times 10^8\ \text{m/s}$.

---

## Câu 1 (1.5 điểm) — Chọn đúng họ anten cho 4 dự án thực tế
Cho 4 dự án kỹ thuật sau đây. Hãy **chọn đúng 1 họ/loại anten phù hợp nhất** cho từng dự án và **giải thích lý do trong 1–2 câu**:

- **(a)** Bo mạch cảm biến IoT Wi-Fi 2.4 GHz sản xuất hàng loạt giá siêu rẻ, diện tích dành cho anten trên PCB chỉ có $25 \times 10\ \text{mm}$.
- **(b)** Anten chuẩn dùng để hiệu chuẩn trong phòng đo câm (anechoic chamber) ở băng rộng $8.2\text{–}12.4\ \text{GHz}$, yêu cầu độ lợi ổn định và độ tinh khiết phân cực cao.
- **(c)** Anten liên lạc vệ tinh quỹ đạo thấp băng UHF ($435\ \text{MHz}$), cần phát phân cực tròn (CP) và độ lợi khoảng $12\ \text{dBic}$.
- **(d)** Trạm thu vệ tinh mặt đất băng Ka-band ($30\ \text{GHz}$), yêu cầu độ lợi rất cao ($> 60\ \text{dBi}$), đồng thời muốn đặt khối khuếch đại nhiễu thấp/công suất cao ngay sau lưng mặt phản xạ chính.

---

## Câu 2 (3.0 điểm) — Thiết kế Microstrip Patch RO4003 *(Bài tập Slide ET3280 Ch.5 tr.37–38)*
Thiết kế một **anten Microstrip Patch hình chữ nhật** trên đế **Rogers RO4003** có hằng số điện môi $\varepsilon_r = 3.38$, độ dày $h = 3.048\ \text{mm}$, hoạt động tại tần số cộng hưởng **$f_r = 5.5\ \text{GHz}$**.

Tính chính xác từng bước (kết quả chiều dài ghi theo đơn vị **mm**, làm tròn 2–3 chữ số thập phân):
- **(a)** Bề rộng tấm bức xạ **$W$** (mm).
- **(b)** Hằng số điện môi hiệu dụng **$\varepsilon_{reff}$**.
- **(c)** Độ kéo dài rìa hiệu dụng mỗi mép **$\Delta L$** (mm).
- **(d)** Chiều dài vật lý **$L$** (mm).
- **(e)** Giả sử trở kháng vào tại mép ngoài của Patch là $R_{in}(0) = 200\ \Omega$. Muốn phối hợp về đúng đường truyền **$50\ \Omega$** bằng kỹ thuật **Inset-feed**, phải xẻ rãnh chọc đường dây sâu vào một đoạn **$y_0$** bằng bao nhiêu **mm**?

---

## Câu 3 (2.0 điểm) — Thiết kế Anten Xoắn lò xo (Helical Axial-mode)
Một kỹ sư thiết kế anten **Helical hoạt động ở Axial mode** tại tần số **$f = 1.5\ \text{GHz}$** với các thông số:
- Chu vi một vòng xoắn: $C = \lambda$
- Khoảng cách giữa hai vòng liên tiếp: $S = 0.25\lambda$
- Số vòng xoắn: $n = 10$

Hãy tính:
- **(a)** Đường kính vòng xoắn $D_{\text{vòng}} = C/\pi$ (**mm**) và tổng chiều dài ống xoắn $L_{\text{ống}} = nS$ (**mm**). *(Nêu thêm góc nghiêng bước xoắn $\alpha$ và nhận xét xem thiết kế có thỏa mãn điều kiện Axial mode không?)*
- **(b)** Độ rộng búp sóng nửa công suất **$HPBW$** (độ), hệ số định hướng **$D$** (cả **lần** và **dBi**), tỷ số trục **$AR$** (cả **lần** và **dB** — nhận xét có đạt chuẩn phân cực tròn $AR \le 3\ \text{dB}$ không?), và trở kháng vào gần đúng **$R_A$** ($\Omega$).

---

## Câu 4 (1.5 điểm) — Bản chất Yagi-Uda & Soi lỗi báo cáo kỹ thuật
- **(a)** Trong một anten **Yagi-Uda 5 phần tử**, hãy phân biệt chiều dài (so với $\lambda/2$), tính chất phản kháng (cảm hay dung) và vai trò vật lý của 3 loại phần tử: **Phản xạ (Reflector)**, **Chủ động (Driven)** và **Dẫn xạ (Director)**. Nếu muốn tăng độ lợi (Gain) của anten Yagi lên nữa thì ta phải tăng số lượng phần tử nào?
- **(b)** Kiểm chéo độc lập và chỉ rõ **2 lỗi toán** trong [Báo cáo Horn Antenna_Mẫu.pdf](file:///D:/Thiết%20kế%20ăng%20ten/Slides/Báo%20cáo%20Horn%20Antenna_Mẫu.pdf) trang 16:
  1. `G0 = 18.63 dB → 74.95`
  2. Công thức $p_h = (a_1 - a)\sqrt{(\rho_h / a_1)^2 - 1}$ *(với $a = 1.575\ \text{cm}$, $a_1 = 7.4555\ \text{cm}$, $\rho_h = 9.2642\ \text{cm}$ báo cáo ghi kết quả $9.26\ \text{cm}$)*.
  Hãy viết lại **giá trị số đúng** và **công thức đúng** cho cả hai mục!

---

## Câu 5 (2.0 điểm) — Phỏng vấn Kỹ sư RF Viettel (Mức lương 20 triệu)
- **(a)** Trên anten PCB **IFA (Inverted-F Antenna)** cho bo IoT 2.4 GHz, tại sao chỉ cần **dịch chuyển vị trí điểm cấp nguồn (chân tap feed)** lại gần hoặc ra xa chân nối mass ngắn mạch là đã có thể đưa trở kháng vào $R_{in}$ về đúng $50\ \Omega$ mà không cần mạch phối hợp $L/C$ rời? *(Giải thích dựa trên phân bố điện áp $V$, dòng điện $I$ và vai trò của nhánh nối mass.)*
- **(b)** Một kỹ sư muốn **tăng băng thông** của anten Microstrip Patch từ $3\%$ lên $> 8\%$ mà không làm thay đổi tần số trung tâm $f_r$. Hãy nêu ít nhất **3 biện pháp kỹ thuật** (bao gồm cả giải pháp về vật lý đế và giải pháp về cấu trúc đồng) và giải thích **nhược điểm đánh đổi (trade-off)** nếu ta cố tình tăng độ dày đế $h$ lên quá lớn!

---
*Chúc bạn hoàn thành bài kiểm tra thật tự tin và chính xác!*
