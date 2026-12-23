# NHẬT KÝ DẠY & SỬA LỖI — BÀI 09: MÔ PHỎNG 3D EM ANSYS HFSS & TỰ ĐỘNG HÓA

> **Mục tiêu:** Đạt **10/10** chuẩn kỹ sư mô phỏng EM RF/Anten tại Tập đoàn Viettel (từ con số 0).

---

## 1. Kết quả Vòng 1 — **8.50 / 10.0 (CHƯA PASS — cần bổ sung 3 bí kíp nâng cao)**

Học sinh nắm cực kỳ vững cả 5 câu nền tảng HFSS (FEM, Adaptive Meshing, AirBox, Wave Port, De-embedding, Integration Line, debug Liang 2015), tuy nhiên mất điểm ở **3 lỗ hổng kỹ sư cao cấp**:

| STT | Lỗ hổng phát hiện ở Vòng 1 | Điểm trừ | Bản chất kỹ thuật cần vá |
|:---:|---|:---:|---|
| 1 | Chưa tính ra số chính xác **$y_{0,\text{mới}}$** ở Câu 3(b) & chưa biết **bẫy `Solve Inside` trên đồng 3D** | `-0.50đ` | Cần biết suy ngược $R_0 = R_{\text{in}}(y_0)/\cos^2(\pi y_0 / L)$ rồi tính $y_{0,\text{mới}} = \frac{L_{\text{mới}}}{\pi}\arccos(\sqrt{50/R_0})$ (chế độ Radian!). Phân biệt 3 cách gán đồng `35 µm`: `2D Perfect E` vs **`2D Finite Conductivity`** (chuẩn vàng!) vs `3D Copper + TẮT Solve Inside` ($\delta \approx 0.87\ \mu\text{m}$ @ `5.8 GHz`). |
| 2 | Chưa nắm **`Symmetry Plane` (Perfect E / Perfect H)** giảm 50–75% RAM & khi nào dùng **`PML`** | `-0.50đ` | `Perfect H` (song song $\vec{E}$), `Perfect E` (vuông góc $\vec{E}$), chỉnh `Impedance Multiplier` khi cắt qua Port. Dùng `PML` khi soi búp phụ sâu ($<-25\text{ dB}$), mảng pha quét góc rộng ($>45^\circ$), hoặc thu gọn `AirPad` còn $\approx \lambda_0/8$. |
| 3 | Chưa phân biệt bẫy **`GainTotal` vs `RealizedGainTotal`** & **`Driven Modal` vs `Driven Terminal`** | `-0.50đ` | `GainTotal` $= e_{cd}D_0$ (CHƯA trừ $1-|\Gamma|^2$!); `RealizedGainTotal` mới khớp đo phòng câm. `Driven Modal` (mode trường, Waveguide/Horn) vs `Driven Terminal` (điện áp/dòng đầu cực, PCB/vi sai/nhiều cổng). |

---

## 2. Các nâng cấp giáo trình & học liệu đã thực hiện (Chuẩn bị Vòng 2)

1. **Vẽ thêm hình PNG gỡ rối 4 panel (đã kiểm tra thị giác sạch 100% qua `read_file`):**
   - `images/fix09_tinh_y0_symmetry_PML_va_2D_3D_copper.png`
     - Panel 1: Minh họa cắt 1/4 Patch bằng `Perfect H` (// $\vec{E}$) + `Perfect E` ($\perp \vec{E}$) giảm 50–75% RAM + lưu ý `Impedance Multiplier`.
     - Panel 2: So sánh 3 cách gán lớp đồng `35 µm` + cảnh báo Skin Depth $\delta = 1.35\ \mu\text{m}$ (`2.4 GHz`) / `0.87 µm` (`5.8 GHz`).
     - Panel 3: Bảng `Radiation` vs `PML` + biểu đồ thanh ví dụ số `GainTotal = 5.79 dBi` vs `RealizedGainTotal = 2.77 dBi` khi $S_{11} = -3\text{ dB}$ (lệch `3.02 dB`).
     - Panel 4: Sơ đồ 2 bước tính `y0_mới` trong 1 phát chạy kèm ví dụ số Patch 5.5 GHz RO4003C (`R0 = 210.9 Ω → y0_mới = 5.05 mm`).
2. **Cập nhật giáo trình `Bai_09_GiaoTrinh.md`:**
   - Bổ sung trọn vẹn **Phần 8: "🩹 Góc Gỡ Rối & 3 Bí Kíp Cao Thủ HFSS"** kèm hình gỡ rối, bảng so sánh, công thức Skin Depth, ví dụ Python mẫu (số liệu tách biệt với đề Vòng 2) và 2 bài tập mồi.
3. **Soạn đề kiểm tra Vòng 2 (KHÔNG ĐÁP ÁN, thang 10.0 điểm):**
   - `Bai_09_DeKiemTra_Vong2.md` — 4 câu nâng cao kiểm tra thẳng vào đúng 3 lỗ hổng trên (3.0 + 2.5 + 2.5 + 2.0đ).

---

## 3. Kết quả Vòng 2 — **10.0 / 10.0 (PASS KHÔNG TÌ VẾT ✅)**

| Câu | Điểm | Nội dung học sinh làm chuẩn xác |
|:---:|:---:|---|
| **Câu 1** | **3.0 / 3.0** | Tính chuẩn 1-shot bằng chế độ **Radian**: suy ngược $R_0 = 278.33\ \Omega \implies y_{0,\text{mới}} = 10.85\text{ mm}$ trên $L_{\text{mới}} = 30.09\text{ mm}$. |
| **Câu 2** | **2.5 / 2.5** | Dipole trục $z$: mặt $xy$ = `Perfect E`, mặt $xz$ = `Perfect H` (giảm **4× thể tích / ~75% RAM**, chỉnh `Impedance Multiplier = 2` cho H / `0.5` cho E); giải thích chuẩn bẫy `Solve Inside` ($\delta = 0.87\ \mu\text{m}$ @ `5.8 GHz` nhỏ hơn 40× lá đồng `35 µm`) → chọn **2D `Finite Conductivity (Copper 35 µm + Surface Roughness)`**. |
| **Câu 3** | **2.5 / 2.5** | Tính chính xác **`GainTotal = 6.03 dBi`** vs **`RealizedGainTotal = 3.83 dBi`** (khẳng định đo phòng câm khớp `RealizedGainTotal`); nêu đúng 2 tình huống buộc dùng **`PML`**. |
| **Câu 4** | **2.0 / 2.0** | Phân biệt rạch ròi **`Driven Modal`** vs **`Driven Terminal`** + 2 lợi ích định lượng của tự động hóa IronPython/CSV trong R&D Viettel. |

## 4. 4 bài học khắc cốt rút ra từ Bài 09
1. **Không đoán mò khi chỉnh Patch:** Kết hợp $L_{\text{mới}} \approx L \cdot (f_{\text{sim}}/f_{\text{target}})$ với suy ngược $R_0 \to y_{0,\text{mới}}$ (ở chế độ Radian!) để đánh trúng tâm $f_0$ và $50\ \Omega$ ngay trong 1 lần chạy.
2. **Bảo vệ RAM 8 GB đúng cách:** Dùng `Symmetry Plane` (giảm 50–75% RAM), tuyệt đối **TẮT `Solve Inside`** trên đồng 3D (ưu tiên `2D Finite Conductivity`), `MaxLength = 1.2–1.5 mm` thay vì `0.5 mm`, `AirPad` sát $\lambda_0/4$ ở $f_{\min}$, `f_sol` ở $f_{\max}$.
3. **Đọc đúng số liệu trước khi xuất Gerber:** Phải hội tụ $\Delta S \le 0.02$ (tối thiểu 2 pass), đọc **`RealizedGainTotal`** (không phải `GainTotal`), dùng **`Discrete`** cho `AR(f)/Gain(f)`, và bật **De-embedding** khi đo $Z_{\text{patch}}$ trên Smith Chart.
4. **Chuẩn tự động hóa HFSS 2020 R1:** Lưu file `.py`/`.aedt` trong thư mục ASCII không dấu, dùng IronPython 2.7 gốc (không `pyaedt`, không f-string, không biến 1 ký tự `R/h`), xuất `.csv` để hậu xử lý bằng Python!

> **Trạng thái cuối:** **✅ HOÀN THÀNH 10/10 — ĐÓNG PHIÊN BÀI 09!**
