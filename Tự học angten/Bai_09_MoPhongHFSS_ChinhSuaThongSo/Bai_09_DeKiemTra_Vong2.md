# BÀI KIỂM TRA SỐ 09 (VÒNG 2 — NÂNG CAO CHUẨN KỸ SƯ EM VIETTEL)

> **Thời gian làm bài gợi ý:** 35 phút | **Thang điểm:** 10.0 điểm | **Hình thức:** Tự luận thực chiến (tự tư duy 100%, ghi rõ công thức, đơn vị và chế độ góc Radian/Degree khi bấm máy).

---

### Câu 1 (3.0 điểm — Tính chính xác 1-shot $L_{\text{mới}}$ & $y_{0,\text{mới}}$)
Quay lại ca lâm sàng Microstrip Patch ở Vòng 1: kích thước cũ **$L = 28.8\text{ mm}$**, độ sâu rãnh inset **$y_0 = 8.0\text{ mm}$** cho kết quả mô phỏng **$f_{\text{sim}} = 2.56\text{ GHz}$** và điện trở đọc trên Smith Chart **$R_{\text{in}}(y_0) = 115\ \Omega$**. Sau Bước 1, bạn đã tính được **$L_{\text{mới}} = 30.09\text{ mm}$** (để kéo cộng hưởng về đúng $f_{\text{target}} = 2.45\text{ GHz}$).
- **(a)** (1.5đ) Suy ngược điện trở mép cạnh Patch **$R_0$ (đơn vị $\Omega$)** từ công thức $R_{\text{in}}(y_0) = R_0 \cos^2(\pi y_0 / L)$ *(chú ý chế độ **Radian**!)*.
- **(b)** (1.5đ) Tính giá trị độ sâu rãnh inset tối ưu **$y_{0,\text{mới}}$ (đơn vị mm)** ứng với chiều dài **$L_{\text{mới}} = 30.09\text{ mm}$** để kéo $R_{\text{in}}$ về đúng **$50\ \Omega$** ngay trong 1 lần chạy kế tiếp!

---

### Câu 2 (2.5 điểm — Tối ưu RAM bằng `Symmetry Plane` & Bẫy `Solve Inside` trên đồng 3D)
Bạn cần mô phỏng một **Dipole $\lambda/2$ đặt dọc theo trục $z$** (điện trường $\vec{E}$ hướng dọc trục $z$, cấu trúc đối xứng hoàn toàn qua **mặt phẳng $xy$** và **mặt phẳng $xz$**) trên laptop **8 GB RAM**:
- **(a)** (1.25đ) Mặt phẳng **$xy$** (cắt ngang vuông góc trục Dipole và vuông góc $\vec{E}$) phải gán ranh giới đối xứng **`Perfect E`** hay **`Perfect H`**? Còn mặt phẳng **$xz$** (chứa trục Dipole và song song $\vec{E}$) phải gán **`Perfect E`** hay **`Perfect H`**? Nếu cắt bằng cả 2 mặt phẳng này thì thể tích mô phỏng giảm đi **mấy lần**? *(Lưu ý nhắc ngắn gọn cách xử lý `Impedance Multiplier` nếu mặt cắt đi qua cổng!)*
- **(b)** (1.25đ) Một sinh viên vẽ khối đồng Patch **3D dày $35\ \mu\text{m}$** ở tần số **$5.8\text{ GHz}$** rồi tích chọn **`Solve Inside`** cho khối đồng khiến HFSS treo cứng vì tràn RAM! Hãy giải thích **tại sao** (liên hệ **độ sâu da Skin Depth $\delta$** ở $5.8\text{ GHz}$) và đề xuất **cách gán vật liệu đồng tối ưu nhất** (vừa tính đủ tổn hao đồng, vừa siêu nhẹ RAM)!

---

### Câu 3 (2.5 điểm — Bẫy `GainTotal` vs `RealizedGainTotal` & Chọn `PML`)
- **(a)** (1.5đ) Một anten trên HFSS hiển thị **`Directivity = 7.0 dBi`**, **hiệu suất bức xạ `e_cd = 80%`**, và tại tần số khảo sát đo được **`|S11| = -4.0 dB`**. Hãy tính chính xác hai chỉ số mà HFSS xuất ra:
  1. **`GainTotal` (dBi)**
  2. **`RealizedGainTotal` (dBi)**
  *(Nêu rõ bạn phải chọn chỉ số nào khi mang anten vào **phòng câm đo thực tế**!)*
- **(b)** (1.0đ) Trong tình huống nào bạn bắt buộc phải thay `Radiation Boundary` bằng **`PML` (Perfectly Matched Layer)** dù tốn thêm chút RAM? Nêu **2 tình huống cụ thể**!

---

### Câu 4 (2.0 điểm — Phỏng vấn Viettel: `Driven Modal` vs `Driven Terminal` & Tự động hóa Python)
- **(a)** (1.0đ) Phân biệt ngắn gọn khi nào nên dùng **`Driven Modal`** và khi nào ưu tiên **`Driven Terminal`** trong ANSYS HFSS.
- **(b)** (1.0đ) Tại sao các tập đoàn công nghệ lớn như **Viettel High Tech** đánh giá cực cao ứng viên biết viết **script Python tự động hóa HFSS + phân tích dữ liệu CSV** thay vì chỉ bấm chuột GUI? Nêu **2 lợi ích định lượng rõ ràng** trong quy trình R&D!
