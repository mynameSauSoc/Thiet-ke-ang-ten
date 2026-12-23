# ĐỀ KIỂM TRA VÒNG 2 — BÀI 06: THỰC CHIẾN MẢNG PHA 5G / RADAR VIETTEL
*(Khắc phục 3 lỗ hổng Vòng 1: Giải góc Grating Lobe, Scan Loss, Beam Squint vs. TTD & Nhẩm nhanh Mảng phẳng)*

> **Hình thức:** Tự luận + Tính toán kỹ thuật (trình bày rõ từng bước, công thức, đơn vị và kết luận).  
> **Thời gian gợi ý:** 40–50 phút.  
> **Thang điểm:** 10.0 điểm (4 câu × 2.5 điểm).  
> **Quy định:** Không mở giáo trình khi làm bài. Được phép dùng máy tính cầm tay (lấy $c = 3 \times 10^8\text{ m/s}$).

---

## Câu 1 (2.5 điểm) — Giải chính xác góc mọc Grating Lobe & Scan Loss
Một mảng tuyến tính đều gồm **$N = 12$ phần tử đẳng hướng**, đặt với khoảng cách hơi rộng **$d = 0.8\lambda$**, được lái búp sóng chính tới góc **$\theta_0 = +40^\circ$** (đo từ pháp tuyến Broadside).

- **(a)** Kiểm tra xem mảng có bị dính búp sóng giả (**Grating Lobe**) hay không? Nếu có, hãy giải chính xác **góc $\theta_{GL}$** (theo độ) nơi búp sóng giả mọc lên!
- **(b)** Tính độ rộng búp sóng chính ở hướng Broadside ($HPBW_0 \approx \dfrac{50.8^\circ}{Nd/\lambda}$), ước lượng độ rộng búp sóng chính sau khi quét tới góc $40^\circ$ ($HPBW_0/\cos 40^\circ$), và tính mức suy giảm **Scan Loss** lý tưởng ($10\log_{10}(\cos 40^\circ)$, tính bằng dB).

---

## Câu 2 (2.5 điểm) — Hiện tượng Beam Squint & True Time Delay (TTD) cho Radar băng rộng Viettel
Một Radar băng X có tần số tâm **$f_0 = 10\text{ GHz}$**, băng thông hoạt động **$2\text{ GHz}$** (từ **$9\text{ GHz}$** đến **$11\text{ GHz}$**), khoảng cách giữa hai phần tử liền kề là **$d = 15\text{ mm}$** (tương ứng $0.5\lambda_0$ tại $10\text{ GHz}$). Radar đang lái búp sóng chính về góc **$\theta_0 = 30^\circ$** bằng mạch **Phase Shifter cố định pha $\alpha$** tính tại tần số tâm $10\text{ GHz}$.

- **(a)** Tính góc hướng búp sóng chính thực tế $\theta(f)$ tại hai biên tần **$f_{\min} = 9\text{ GHz}$** và **$f_{\max} = 11\text{ GHz}$**. Mỗi biên tần bị lệch bao nhiêu độ so với góc mục tiêu $30^\circ$?
- **(b)** Để triệt tiêu hoàn toàn hiện tượng Beam Squint trên cả băng $9\text{–}11\text{ GHz}$, kỹ sư thay mạch Phase Shifter bằng mạch **True Time Delay (TTD)**. Hãy tính độ trễ thời gian **$\Delta\tau$** giữa hai phần tử liền kề (tính theo **picosecond — ps**).

---

## Câu 3 (2.5 điểm) — Nhẩm nhanh Thiết kế Mảng phẳng 5G & Bộ dịch pha số
Một kỹ sư RF của Viettel thiết kế mảng phẳng **$8 \times 8$** phần tử Patch cho trạm gốc 5G. Biết mỗi phần tử Patch có độ lợi **$G_e = 6.5\text{ dBi}$**, khoảng cách theo hai trục là **$d_x = d_y = 0.5\lambda$**, và mạng chia công suất kèm bộ dịch pha có tổng tổn hao **$\text{Loss}_{\text{feed}} = 2.5\text{ dB}$**.

- **(a)** Ước lượng độ lợi thực tế của cả mảng **$G_{\text{array}}$ (dBi)** ở hướng Broadside.
- **(b)** Ước lượng độ rộng búp sóng nửa công suất (**$HPBW$**) của mảng ở hướng Broadside trong cả hai mặt phẳng $xz$ và $yz$.
- **(c)** Nếu mảng sử dụng **bộ dịch pha số 5-bit**, bước nhảy pha nhỏ nhất $\Delta\alpha$ bằng bao nhiêu **độ**?

---

## Câu 4 (2.5 điểm) — Phỏng vấn Thực chiến Kỹ sư RF/Anten 20 triệu
Khi quét búp sóng của mảng phẳng $8 \times 8$ nói trên ra tới góc nghiêng lớn **$\theta_0 = 60^\circ$**, ngoài thực tế độ lợi mảng thường **tụt mạnh hơn rất nhiều so với mức Scan Loss hình học lý tưởng $-3\text{ dB}$ ($\cos 60^\circ$)**.

Hãy giải thích rõ ít nhất **2 nguyên nhân vật lý thực tế** dẫn tới hiện tượng sụt giảm mạnh hơn $-3\text{ dB}$ này!

---

*Chúc bạn bứt phá đạt trọn 10/10 ở Vòng 2! Gửi bài làm để Giáo sư nghiệm thu.*
