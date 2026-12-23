# BÀI KIỂM TRA SỐ 10 — THIẾT KẾ MẠCH PCB ĂNG-TEN THỰC TẾ TRÊN ALTIUM DESIGNER
### *(Thời gian làm bài: 45 phút | Thang điểm: 10.0 điểm | Tự làm độc lập không mở giáo trình)*

---

> **Quy định trình bày:**
> - Ghi rõ từng bước tính toán, công thức áp dụng, bước đổi đơn vị và đơn vị của kết quả cuối cùng.
> - Với câu lý thuyết và chẩn đoán lỗi, giải thích rõ **bản chất vật lý** và **thao tác cụ thể trên Altium Designer**.

---

### Câu 1 (1.5 điểm) — Quy trình HFSS → Altium Designer & Lỗi bản vẽ
Trình bày quy trình chuyển hình học ăng-ten từ **HFSS** sang **Altium Designer** để đảm bảo sai lệch kích thước `< 0.05 mm`, và chỉ rõ **3 lỗi chết người** khi **Import DXF & đổ đồng Polygon Pour** có thể phá hỏng ăng-ten PCB ngay từ bản vẽ.

---

### Câu 2 (2.0 điểm) — Tính khoảng cách Via Stitching & So sánh Microstrip / CPWG
Một bo mạch RF 4 lớp làm việc ở băng tần tối đa **$f_{\max} = 6\text{ GHz}$** dùng đế FR-4 ($\varepsilon_r = 4.4$, xấp xỉ $\varepsilon_{reff} \approx 3.4$).
- **(a)** Tính bước sóng dẫn sóng $\lambda_g$ (mm) và khoảng cách tối đa cho phép giữa 2 via khâu mass (**$s_{\text{via}} \le \lambda_g / 10$** và mức khuyến nghị **$\lambda_g / 20$**, đơn vị mm). *(Cho $c = 3 \times 10^8\text{ m/s}$.)*
- **(b)** Nêu **2 ưu điểm vượt trội** của đường truyền **CPWG 50 Ω** so với **Microstrip 2 lớp** ($h = 1.6\text{ mm}$) khi nối vào linh kiện dán `0402`.

---

### Câu 3 (2.5 điểm) — Chẩn đoán lỗi chuyển tiếp SMA & Lớp sơn phủ Solder Mask
- **(a)** Trên bo 4 lớp (lớp điện môi trên cùng $h_1 = 0.20\text{ mm}$, đường `50 Ω` rộng $0.35\text{ mm}$), kỹ sư gắn đầu nối **SMA cạnh mạch (Edge-Launch)** có pad chân giữa rộng $1.4\text{ mm}$ đặt thẳng lên trên mặt mass lớp `L2`. Tại sao khi đo trên máy VNA ở $5\text{ GHz}$ thấy **$S_{11}$ bị tụt xấu** dù ăng-ten phía sau tốt? Nêu **2 thao tác layout trên Altium** để khắc phục triệt để.
- **(b)** Tại sao với ăng-ten **Microstrip Patch** ở tần số cao (như $5.8\text{ GHz}$ hoặc $24\text{ GHz}$), kỹ sư thường **bỏ phủ lớp sơn xanh (Solder Mask Opening)** trên mặt miếng Patch?

---

### Câu 4 (2.0 điểm) — Quy tắc bố trí Mạng $\Pi$ 0402 & Vùng cấm đồng Keep-Out Zone
- **(a)** Tại sao trên bo RF dải $2.4\text{–}5.8\text{ GHz}$, mạng phối hợp $\Pi$ nên dùng kích thước **`0402`** thay vì **`1206`**, và các pad nối tiếp/song song phải đặt **càng sát nhau & sát chân ăng-ten càng tốt**?
- **(b)** Trên mạch gắn ăng-ten **PCB IFA 2.4 GHz**, kỹ sư lỡ quên không đặt `Polygon Pour Cutout` ở lớp `Bottom` phía dưới nhánh IFA — điều gì xảy ra với sóng Wi-Fi và tại sao?

---

### Câu 5 (2.0 điểm) — Phỏng vấn thực chiến Viettel (20 triệu): Thiết kế Panel 100×100 mm & Đo kiểm chứng đế FR-4
Khi ghép 3 ăng-ten lên cùng 1 tấm **Panel `100 × 100 mm`** đặt gia công FR-4 giá rẻ, tại sao kỹ sư trưởng lại khuyên **nhất định phải chừa 1 góc nhỏ vẽ thêm một "Đoạn đường truyền 50 Ω thẳng có 2 đầu SMA" (Thru Test Coupon)**? Bạn sẽ dùng nó trên máy VNA để kiểm tra chính xác **2 thông số thực tế sống còn nào** của lô mạch vừa in?

---
*— Hết — Chúc bạn hoàn thành bài kiểm tra thật chắc chắn!*
