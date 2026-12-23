# ĐỀ KIỂM TRA BÀI 06: ANTEN MẢNG, NHÂN ĐỒ THỊ, QUÉT BÚP SÓNG, GRATING LOBE & MẢNG PHA 5G/RADAR

> **Hình thức:** Tự luận + Tính toán kỹ thuật (giải trình rõ từng bước, ghi đầy đủ công thức, đơn vị và kết luận).  
> **Thời gian gợi ý:** 45–60 phút.  
> **Thang điểm:** 10.0 điểm (5 câu).  
> **Quy định:** Không mở giáo trình khi đang làm bài. Được phép dùng máy tính cầm tay (lấy $c = 3 \times 10^8\text{ m/s}$).

---

## Câu 1 (1.5 điểm) — Nguyên lý Nhân đồ thị & Đặc tính Mảng tuyến tính đều
1. Hãy giải thích bằng hình ảnh (hoặc ví dụ đời thường dễ hiểu) **Nguyên lý Nhân đồ thị phương hướng**: $E_{\text{tổng}}(\theta, \phi) = E_{\text{phần tử}}(\theta, \phi) \times AF(\theta, \phi)$. Khi nào công thức nhân đồ thị này **không** được phép áp dụng trực tiếp?
2. Trong 1 chu kỳ $2\pi$ của biến pha tổng $\psi$, một mảng tuyến tính đều gồm **$N = 8$ phần tử** có mấy búp sóng chính và mấy búp sóng phụ?
3. Khi tăng số phần tử $N$ từ **4 lên 16** (giữ nguyên khoảng cách $d = \lambda/2$ và tiếp điện đồng biên, đồng pha), **độ rộng búp chính (HPBW)** và **mức búp phụ đầu tiên (SLL)** thay đổi như thế nào?

---

## Câu 2 (2.0 điểm) — Mảng 2 phần tử phát 1 chiều (Cardioid)
Xét một mảng tuyến tính gồm **2 phần tử đẳng hướng** đặt dọc theo **trục $z$**, khoảng cách giữa hai phần tử là **$d = \lambda/4$**, dòng điện cấp vào đồng biên và có độ lệch pha tiến **$\alpha = -\pi/2$ ($-90^\circ$)**.

- **(a)** Viết biểu thức tổng lệch pha $\psi(\theta)$ và hàm hệ số mảng chuẩn hóa $|f(\theta)| = \left|\cos(\psi/2)\right|$.
- **(b)** Trong phạm vi $0^\circ \le \theta \le 180^\circ$, hãy tìm hướng bức xạ cực đại ($\theta_{\max}$) và hướng triệt tiêu hoàn toàn ($\theta_{\text{null}}$). Mô tả ngắn gọn hình dạng đồ thị bức xạ của mảng này.

---

## Câu 3 (2.5 điểm) — Quét búp sóng & Chống Grating Lobe cho Radar Viettel
Một hệ thống Radar sử dụng mảng tuyến tính đều **$N = 10$ phần tử** đặt dọc theo **trục $z$**, hoạt động tại tần số **$f = 10\text{ GHz}$**, với khoảng cách giữa hai phần tử liền kề là **$d = 15\text{ mm}$**.

- **(a)** Tính bước sóng $\lambda$ (mm) và tỉ số khoảng cách điện $d/\lambda$.
- **(b)** Để lái búp sóng chính từ hướng Broadside ($\theta_0 = 90^\circ$) lệch lên hướng **$\theta_0 = 60^\circ$** (tức góc quét $30^\circ$ so với pháp tuyến mảng), cần cấp độ lệch pha $\alpha$ giữa hai phần tử liền kề bằng bao nhiêu **độ** và bao nhiêu **radian**?
- **(c)** Nếu kỹ sư muốn quét búp sóng rộng tới **$\pm 45^\circ$** quanh pháp tuyến Broadside mà **tuyệt đối không xuất hiện búp sóng giả (Grating Lobe)**, khoảng cách tối đa $d_{\max}$ cho phép ở $10\text{ GHz}$ là bao nhiêu **mm**? Khoảng cách $d = 15\text{ mm}$ hiện tại có an toàn hay không? Giải thích ngắn gọn.

---

## Câu 4 (2.0 điểm) — Mảng phẳng 2D cho trạm gốc 5G
Một trạm gốc 5G sử dụng **mảng phẳng hình vuông $4 \times 4$** (tổng cộng 16 phần tử đặt trong **mặt phẳng $xy$**), với khoảng cách theo hai trục là **$d_x = d_y = 0.5\lambda$**.

Để hướng búp sóng chính về góc cầu **$(\theta_0 = 30^\circ,\; \phi_0 = 45^\circ)$**, hãy tính:
- Độ lệch pha cần cấp giữa các phần tử liền kề theo trục $x$ ($\alpha_x$, tính theo **độ** và **radian**).
- Độ lệch pha cần cấp giữa các phần tử liền kề theo trục $y$ ($\alpha_y$, tính theo **độ** và **radian**).

---

## Câu 5 (2.0 điểm) — Phỏng vấn Kỹ sư 5G / Radar Viettel (mức lương 20 triệu)
- **(a)** Một Radar cảnh giới dùng mảng tuyến tính 16 phần tử **tiếp điện đều (Uniform)** hay bị hiện tượng *"báo mục tiêu giả"* do tín hiệu nhiễu mạnh chui vào qua búp sóng phụ. Kỹ sư trưởng đề xuất chuyển sang phân bố biên độ **Dolph–Chebyshev** để ép SLL xuống sâu hơn (ví dụ $-30\text{ dB}$). Hỏi: khi thực hiện thay đổi này (giữ nguyên số phần tử và khoảng cách), kỹ sư **bắt buộc phải đánh đổi 2 tham số quan trọng nào**?
- **(b)** Tại sao các trạm gốc **5G mmWave (28 GHz)** ngoài thực tế lại ưu tiên chọn kiến trúc **Hybrid Phased Array (mảng pha lai)** thay vì **Full-Digital Phased Array (mảng pha số hoàn toàn)**?

---

*Chúc bạn làm bài tự tin, chính xác và rõ ràng! Hoàn thành xong hãy gửi bài làm để Giáo sư chấm điểm chi tiết từng bước.*
