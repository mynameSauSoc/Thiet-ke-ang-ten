# 📝 BÀI 07 — ĐỀ KIỂM TRA VÒNG 2 (CHUẨN KỸ SƯ THIẾT KẾ ANTEN VIETTEL)
### *(Chủ đề: 4 Kiểu Feed Patch, Phối hợp Helical, Tần số cắt Cổ Loa WR-62 & Nâng cấp Liang 2015)*

> **Thời gian làm bài gợi ý:** 40–50 phút · **Tổng điểm:** 10.0 điểm
> **Quy định:** Tự tư duy 100%, không mở giáo trình khi làm bài. Ghi rõ từng bước tính toán, đơn vị và lập luận vật lý ngắn gọn. Lấy $c = 3\times 10^8\ \text{m/s}$.

---

## Câu 1 (2.5 điểm) — Chọn phương pháp cấp nguồn cho Patch đế dày RO4003
Tiếp nối bài thiết kế Microstrip Patch RO4003 tại **$f_r = 5.5\ \text{GHz}$** có kích thước vật lý $W = 18.43\ \text{mm}$, $L = 13.27\ \text{mm}$, độ dày đế $h = 3.048\ \text{mm}$:
- **(a)** Giải thích rõ tại sao việc dùng **Microstrip Inset-feed** với đường truyền $50\ \Omega$ rộng $W_{50} \approx 7\ \text{mm}$ lại gặp sự cố thực tế nghiêm trọng trên chiếc Patch này!
- **(b)** Đề xuất **2 phương pháp cấp nguồn thay thế** (nêu rõ cấu tạo, ưu điểm và nhược điểm của từng phương pháp). Nếu dự án thực tế là **mảng anten 5G băng rộng cần băng thông 15–20%** thì bạn chọn phương pháp nào và tại sao?

---

## Câu 2 (2.5 điểm) — Phối hợp trở kháng Helical & Chiều xoắn phân cực
Một anten **Helical Axial-mode** hoạt động tại tần số **$f = 1.5\ \text{GHz}$** có chu vi vòng $C = \lambda$ và trở kháng vào gần đúng $R_A = 140\ \Omega$:
- **(a)** Nếu cắm thẳng cáp đồng trục $50\ \Omega$ vào chân vòng xoắn mà không có mạch phối hợp, hãy tính hệ số phản xạ **$|\Gamma|$** và độ lớn hệ số phản xạ **$|S_{11}|$ (dB)**. Kết quả có đạt chuẩn phối hợp trở kháng $|S_{11}| \le -10\ \text{dB}$ không?
- **(b)** Thiết kế một **đoạn biến áp $\lambda/4$** trên môi trường không khí ($\varepsilon_{reff} \approx 1$) nối giữa cáp $50\ \Omega$ và chân vòng xoắn $140\ \Omega$: tính trở kháng đặc tính **$Z_q$ ($\Omega$)** và chiều dài vật lý **$l_q$ (mm)** của đoạn biến áp.
- **(c)** Nếu muốn anten này phát sóng **phân cực tròn quay trái (LHCP)** dọc theo trục, phải quấn cuộn dây theo chiều đinh ốc tay phải hay tay trái?

---

## Câu 3 (2.5 điểm) — Kiểm tra Tần số cắt Cổ Loa WR-62 (băng Ku)
Anten loa hình chóp trong báo cáo mẫu sử dụng ống dẫn sóng chữ nhật chuẩn **WR-62** có kích thước trong **$a = 15.80\ \text{mm}$**, **$b = 7.90\ \text{mm}$**.
- **(a)** Tính tần số cắt của mode cơ bản **$f_{c,10} = \dfrac{c}{2a}$** (GHz) và mode bậc cao đầu tiên **$f_{c,20} = \dfrac{c}{a}$** (GHz). Đồng thời tính kiểm tra **$f_{c,01} = \dfrac{c}{2b}$** (GHz) để xác định mode bậc hai nào xuất hiện trước.
- **(b)** Kiểm tra xem dải làm việc đề bài **$12\text{–}18\ \text{GHz}$** có nằm an toàn trong vùng đơn mode $TE_{10}$ ($1.25 f_{c,10} \le f \le 0.95 \min(f_{c,20}, f_{c,01})$) không? Nếu một kỹ thuật viên cấp nhầm tín hiệu **$8\ \text{GHz}$** vào cổ loa này thì hiện tượng gì sẽ xảy ra?

---

## Câu 4 (2.5 điểm) — Nâng cấp Liang 2015 cho Đồ án tốt nghiệp & CV Viettel
Trong bài báo gốc **Liang 2015** ($42 \times 30 \times 0.8\ \text{mm}^3$ trên đế **FR-4** có $\varepsilon_r = 4.4$, $\tan\delta = 0.02$), băng thông phân cực tròn 3-dB ARBW ở băng thấp chỉ rộng `40 MHz` (`2.39–2.43 GHz`), chưa phủ hết băng Wi-Fi `2.400–2.4835 GHz` (`83.5 MHz`), và Gain đo thực tế `< 2 dBic`.

Đóng vai kỹ sư R&D Viettel, hãy giải thích rõ:
- **(a)** Vì sao khi đổi từ **FR-4** sang **Rogers RO4003C** ($\varepsilon_r = 3.55$, $\tan\delta = 0.0027$) lại giúp tăng mạnh **hiệu suất bức xạ $\eta_{\text{rad}}$** và **Gain**? Đồng thời, để giữ nguyên tần số cộng hưởng thì kích thước vật lý anten phải **điều chỉnh to lên hay nhỏ đi** (giải thích bằng $\lambda_g = \lambda_0 / \sqrt{\varepsilon_{reff}}$)?
- **(b)** Tại sao Gain ở băng 2.4 GHz của anten Liang 2015 vốn bị giới hạn thấp (`~1–2 dBic`) **ngay cả khi đã đổi sang đế Rogers ít suy hao**? Nếu muốn nâng Gain lên **`~4–5 dBic`** (phát tập trung về 1 phía) thì phải thay đổi cấu trúc theo hướng nào?

---
*Chúc bạn bứt phá đạt 10/10 và chính thức tốt nghiệp Bài 07!*
