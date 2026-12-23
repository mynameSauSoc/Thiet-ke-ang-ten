# BÀI KIỂM TRA VÒNG 1 — BÀI 12
## Hệ thống 5G Massive MIMO / Radar AESA / Vệ tinh & Chiến lược CV – Phỏng vấn Viettel 20 triệu

- **Thời gian làm bài gợi ý:** 45 – 60 phút
- **Tổng điểm:** **10.0 điểm**
- **Hình thức:** Tự luận + tính toán kỹ thuật + mô phỏng trả lời phỏng vấn (ghi rõ công thức, đơn vị, các bước chuyển đổi `dB ↔ tuyến tính` và bước trung gian; tự lực hoàn thành 100%, không mở giáo trình khi làm bài).
- **Hằng số tham chiếu:** Nhiệt độ chuẩn $T_0 = 290\text{ K}$, $c_0 = 2.99792458 \times 10^8\ \text{m/s}$, $Z_0 = 50\ \Omega$.

---

### Câu 1 (2.5 điểm) — Kiến trúc 5G Massive MIMO / Radar AESA & Nhiễu chuỗi thu Friis
1. **(1.0 điểm)** Hãy trình bày ngắn gọn sự khác nhau về **cấu trúc phần cứng, ưu/nhược điểm và ứng dụng tiêu biểu** của **3 kiến trúc Beamforming: `Analog`, `Digital` và `Hybrid`**. Giải thích vì sao trong hệ thống **5G Massive MIMO (`64T64R`)** và **mmWave `28 GHz`**, người ta thường lựa chọn kiến trúc **Hybrid** thay vì gắn `N` bộ `DAC/ADC` độc lập hoặc chỉ dùng `1` chuỗi RF duy nhất.
2. **(1.5 điểm)** Xét một chuỗi thu của module `TRM` trong trạm **5G `n78` (`3.5 GHz`)** ở nhiệt độ phòng $T_0 = 290\text{ K}$, gồm 3 tầng nối tiếp:
   - **Tầng 1 (Kịch bản A):** `T/R Switch + bộ lọc + đoạn đường dẫn` có tổng suy hao **$L_1 = 2.4\text{ dB}$**.
   - **Tầng 2:** Khuếch đại tạp âm thấp **`LNA`** có độ lợi **$G_2 = 18.0\text{ dB}$**, hệ số nhiễu **$NF_2 = 1.5\text{ dB}$**.
   - **Tầng 3:** Khối `Downconverter / Mixer` có hệ số nhiễu **$NF_3 = 10.5\text{ dB}$**.

   Hãy tính:
   - **(a)** Hệ số nhiễu tổng $F_{\text{tot}}$ (tuyến tính) và $NF_{\text{tot}}$ (`dB`) cho **Kịch bản A** ($L_1 = 2.4\text{ dB}$ đặt trước `LNA`).
   - **(b)** **Kịch bản B:** Kỹ sư RF tối ưu mạch để giảm suy hao phía trước `LNA` xuống còn **$L_1' = 0.6\text{ dB}$** (giữ nguyên `LNA` và `Mixer`). Tính $NF_{\text{tot}}$ (`dB`) mới và độ cải thiện so với Kịch bản A.
   - **(c)** **Kịch bản C:** Giả sử khối suy hao thụ động **$L = 2.4\text{ dB}$** được chuyển ra đứng **ngay sau `LNA`** (thứ tự mới: `LNA → L = 2.4 dB → Mixer`). Tính $NF_{\text{tot}}$ (`dB`) và rút ra kết luận kỹ thuật về vị trí đặt `LNA` trong module `TRM`.

---

### Câu 2 (3.0 điểm) — Tính toán chuẩn kỹ sư MIMO 2×2 băng 5G `n78` (`3.50 GHz`)
Một ăng-ten **MIMO 2 cổng đối xứng** hoạt động tại tần số **$f_0 = 3.50\text{ GHz}$** có bộ tham số tán xạ đo được trên VNA như sau:
$$S_{11} = S_{22} = 0.20\angle(-120^\circ), \qquad S_{21} = S_{12} = 0.14\angle(+60^\circ)$$

1. **(1.5 điểm)** Hãy tính đầy đủ các bước (chỉ rõ dạng số phức/góc pha trung gian):
   - Biên độ $|S_{11}|$ (`dB`) và $|S_{21}|$ (`dB`).
   - Hệ số tương quan bao **`ECC_S`** (tạm giả sử điều kiện áp dụng công thức được thỏa mãn).
   - Độ lợi phân tập **`DG`** (`dB`).
   - Hệ số phản xạ chủ động tổng **`TARC`** (giá trị tuyến tính và **`dB`**) tại **2 góc lệch pha kích thích: $\theta = 0^\circ$ và $\theta = 180^\circ$**. Nhận xét xem mẫu ăng-ten này có đạt chuẩn phát đồng thời `< -10 dB` ở cả 2 trạng thái pha hay không.
2. **(0.75 điểm)** Nêu rõ **điều kiện áp dụng (cái bẫy chí mạng)** khi dùng công thức **`ECC_S`** từ tham số `S`. Nếu mẫu ăng-ten không thỏa điều kiện đó thì kỹ sư RF bắt buộc phải tính **`ECC`** bằng đại lượng nào?
3. **(0.75 điểm)** Đề xuất **4 kỹ thuật giảm ghép hỗ cảm (*Decoupling*)** thực chiến trong ăng-ten MIMO 5G / mảng pha, nêu ngắn gọn **cơ chế vật lý cốt lõi** và **1 lưu ý/đánh đổi** của mỗi kỹ thuật.

---

### Câu 3 (2.0 điểm) — Chiến lược CV 1 trang & Portfolio 5 trang Viettel 20 triệu
1. **(1.2 điểm)** Dưới đây là 3 gạch đầu dòng trích từ một CV kiểu "sinh viên đại trà":
   - *(1) "Biết dùng phần mềm HFSS để vẽ và mô phỏng anten patch."*
   - *(2) "Biết vẽ mạch PCB trên Altium và đã từng đo máy VNA."*
   - *(3) "Biết lập trình Python cơ bản để tính toán và vẽ đồ thị."*

   Hãy **viết lại cả 3 gạch đầu dòng trên** thành **3 gạch đầu dòng chuẩn Kỹ sư RF Viettel 20 triệu** (đảm bảo tính định lượng cụ thể, gắn với chỉ số kỹ thuật, vật liệu/quy trình thực tế và kết quả đối chiếu `Sim vs Meas` của bộ dự án sinh viên HUST `< 1 triệu VNĐ`).
2. **(0.8 điểm)** Liệt kê cấu trúc **Portfolio 5 trang PDF** (mỗi trang nêu rõ: *Tiêu đề trang + các bằng chứng kỹ thuật/hình ảnh/số liệu bắt buộc phải đưa vào*) sao cho Trưởng phòng RF Viettel chỉ cần lướt 60 giây là thấy rõ năng lực làm việc thực chiến.

---

### Câu 4 (2.5 điểm) — Xử lý 3 câu hỏi xoáy phỏng vấn Viettel (VHT) theo khung `STAR-RF`
Hãy viết câu trả lời phỏng vấn súc tích, đúng tinh thần **4 bước `STAR-RF`** (*Kết luận thẳng → Bản chất vật lý → Con số định lượng → Bằng chứng Lab thật / Hành động kỹ sư*) cho cả 3 tình huống sau:

1. **(0.8 điểm)** *"Tại sao các trạm phát 5G `3.5 GHz` ngoài thực tế gần như bắt buộc dùng mảng phần tử **phân cực chéo `±45°`** thay vì đặt thẳng đứng và nằm ngang `0°/90°`?"*
2. **(0.9 điểm)** *"Một ứng viên mang đến buổi phỏng vấn một mẫu ăng-ten MIMO 2 cổng có `|S11| = -15 dB`, `|S21| = -18 dB`, nhưng hiệu suất bức xạ đo được chỉ **`35%`**. Ứng viên đó tự hào bấm máy ra `ECC_S = 0.008` rồi kết luận ăng-ten đạt chuẩn MIMO tuyệt vời. Bạn sẽ phản biện ứng viên đó như thế nào?"*
3. **(0.8 điểm)** *"Nếu ngày mai được nhận vào nhóm Anten & RF của Viettel và giao phụ trách mới hoàn toàn một dự án **mảng ăng-ten `4×4`** phục vụ thu/phát băng cao tần, hãy mô tả **quy trình khép kín từng bước** của bạn từ tờ yêu cầu kỹ thuật (`Spec`) cho đến khi ký nghiệm thu đo kiểm tại phòng Lab."*

---
*Chúc bạn bình tĩnh, lập luận sắc bén và thể hiện đúng đẳng cấp Kỹ sư Anten & RF Viettel 20 triệu!*
