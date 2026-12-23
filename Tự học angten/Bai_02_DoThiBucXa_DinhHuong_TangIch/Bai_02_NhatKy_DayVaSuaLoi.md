# 📓 NHẬT KÝ DẠY, CHẤM BÀI & SỬA LỖI — BÀI 02

> **Môn học:** Tự học Anten & Truyền sóng (lộ trình Kỹ sư RF/Anten chuẩn Viettel 20 triệu)  
> **Bài học:** Bài 02 — Đồ thị bức xạ, 3 Vùng trường, Hệ số định hướng (Directivity), Tăng ích (Gain) & Nguyên lý nghịch đảo  
> **Thư mục:** `D:\Thiết kế ăng ten\Tự học angten\Bai_02_DoThiBucXa_DinhHuong_TangIch\`

---

## 1. Kết quả Vòng 1
- **Điểm Vòng 1:** **8.50 / 10.0** — **CHƯA PASS** *(yêu cầu 10/10 mới mở khóa Bài 03)*.
- **Điểm mạnh đã ghi nhận:** Học sinh giải đúng **100% phép tính cơ bản** ở cả 5 câu Vòng 1 (`W_rad` vs `U`, chứng minh `20log|E| ≡ 10log P`, tính `R_far` phòng đo, tích phân Dipol điện `sin²θ`, tính `D₀` VinaSat-2 theo mô hình đỉnh phẳng, tam giác `D₀ → G₀ → G_realized` và phản biện bảo toàn năng lượng).

---

## 2. Ba lỗ hổng thực chiến Giáo viên Trưởng phát hiện ở Vòng 1

| STT | Câu / Phần bị trừ | Lỗ hổng cụ thể | Bản chất kỹ sư Viettel cần đạt |
| :-: | :--- | :--- | :--- |
| 1 | **Câu 2 (-0.50đ)** | Khi giảm tần số xuống `1.41 GHz` (`λ = 21.3 cm`), chưa tự kiểm tra điều kiện phụ `R ≫ D` (`6/0.8 = 7.5`) và `R ≫ λ` (`6/0.213 = 28.1`). Chưa nêu giải pháp phòng đo công nghiệp mà chỉ nói "giảm tần số". | Ở Viettel **không thể** bảo khách hạ radar `10 GHz` xuống `1.4 GHz`! Phải nắm 2 giải pháp công nghiệp: **(a) Quét trường gần Near-Field Scanner + FFT** và **(b) Buồng đo thu gọn CATR** (gương parabol chuẩn trực tạo mặt sóng phẳng gọn trong `5–6 m`). |
| 2 | **Câu 4 & 5 (-0.50đ)** | Chưa phân biệt **búp lý tưởng đỉnh phẳng (Flat-top)** vs **búp thật (`-3 dB` + tràn rìa + búp phụ)**; chưa nắm quy tắc nhẩm **`+3 dB`** khi chuyển anten phát 2 chiều sang 1 chiều (liên hệ Liang 2015). | Với VinaSat-2, nếu vùng phủ là `-3 dB` của mảng thật thì `D₀ ≈ 32,400 / (θ₁θ₂) ≈ 3,373 ≈ 35.28 dBi` (thấp hơn `~2.1 dB` so với đỉnh phẳng `37.38 dBi`). Khi chặn sóng phía sau bằng mặt phản xạ (`Ω_A` giảm 2 lần) → `D₀` tăng 2 lần = **`+3.01 dB`**. |
| 3 | **Sát hạch bổ sung (-0.50đ)** | Chưa kiểm tra giới hạn **khi nào Nguyên lý nghịch đảo bị phá vỡ** và phép đổi chuẩn **`dBi ↔ dBd`**. | Riêng anten thụ động vẫn nghịch đảo (**Đúng**), nhưng **cả cụm có Ferrite Circulator + PA/LNA** thì **KHÔNG nghịch đảo**! Và nhớ chuẩn `dBi = dBd + 2.15 dB` (vì Dipole `λ/2` lý tưởng = `2.15 dBi`). |

---

## 3. Các nâng cấp giáo trình & hình ảnh đã triển khai để gỡ rối

1. **Vẽ thêm hình gỡ rối `images/fix02_phong_do_CATR_va_3dB_phat1chieu.png` (DPI 170, font DejaVu Sans, đã kiểm tra thị giác vòng 2 qua `read_file` sạch 100%):**
   - Nửa trái: So sánh trực quan 3 phương pháp đo anten lớn — (A) Phòng đo xa thẳng (`42.7 m`, không khả thi), (B) Quét trường gần `Near-Field + FFT`, (C) Buồng đo thu gọn `CATR` dùng gương parabol chuẩn trực gọn trong `~6 m`.
   - Nửa phải: (2) Quy tắc **`+3 dB`** gom phát 2 chiều → 1 chiều (liên hệ Liang 2015); (3) So sánh **búp phẳng lý tưởng `37.38 dBi`** vs **búp thật `-3 dB` + búp phụ `35.28 dBi`**; (4) Sơ đồ **Anten thụ động vs Ferrite Circulator + PA/LNA** phá vỡ nghịch đảo & hộp đổi `dBi = dBd + 2.15 dB`.
2. **Nâng cấp `Bai_02_GiaoTrinh.md`:** Bổ sung **Phần 10: 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến Viettel (Sửa 3 lỗ hổng Vòng 1)** — băm nhỏ từng bước, nhúng trực tiếp hình `fix02`, kèm 3 bài tập mồi dễ → khá.
3. **Soạn mới `Bai_02_DeKiemTra_Vong2.md`:** Đề Vòng 2 thang **10.0 điểm** (4 câu × 2.5đ), **KHÔNG chứa đáp án**, đánh thẳng vào cả 3 lỗ hổng Vòng 1 (Radar băng X `1.2 m / 9.5 GHz`, anten 2 chiều kiểu Liang 2015 + mặt phản xạ + `dBd`, vệ tinh LEO `550 km / 80 km` Flat-top vs `32,400`, và hệ thống Radar có `Ferrite Circulator + PA/LNA`).

---

## 4. Kết quả Vòng 2 — PASS TUYỆT ĐỐI 10.0 / 10.0! ✅

- **Điểm Vòng 2:** **10.0 / 10.0 — PASS KHÔNG TÌ VẾT** *(chính thức mở khóa Bài 03!)*.
- **Đánh giá chi tiết từng câu:**
  - **Câu 1 (2.5 / 2.5):** Tính chuẩn $\lambda = 3.158\text{ cm}$, $R_{far} = 91.20\text{ m}$ (kiểm đầy đủ 2 điều kiện phụ $R/D = 76$, $R/\lambda = 2{,}888$); trình bày sắc nét nguyên lý **Near-Field Scanner + FFT** và **buồng đo thu gọn CATR** ngay trong phòng `8 m` mà không cần hạ tần số radar.
  - **Câu 2 (2.5 / 2.5):** Tính chuẩn $G_0 = 0.28\text{ dBi}$ ($-1.87\text{ dBd}$), $G_{\text{realized}} = -0.18\text{ dBi}$; giải thích xuất sắc quy tắc **`+3.01 dB`** ($D_0' = 5.51\text{ dBi}$, $G_{\text{realized}}' = 2.83\text{ dBi}$) khi thêm mặt phản xạ gom phát 2 chiều → 1 chiều nhờ $\Omega_A$ giảm một nửa.
  - **Câu 3 (2.5 / 2.5):** Tính chuẩn bài vệ tinh LEO `550 km / 80 km`: đỉnh phẳng $D_0 = 756.25$ ($28.79\text{ dBi}$) vs mảng thật $D_{0,\text{thật}} = 466.48$ ($26.69\text{ dBi}$); giải thích rõ mức lệch `−2.1 dB` do tràn rìa `-3 dB` và búp phụ.
  - **Câu 4 (2.5 / 2.5):** Phân tách rạch ròi **khối anten thụ động** (tuân thủ Nguyên lý nghịch đảo) vs **cả cụm gắn `Ferrite Circulator + PA/LNA`** (phá vỡ nghịch đảo do vật liệu từ dị hướng và mạch tích cực một chiều).

## 5. Bốn bài học khắc cốt mang sang Bài 03 & Phỏng vấn Viettel
1. **Không bao giờ chỉ tính mỗi `2D²/λ`:** luôn kiểm `R ≫ D`, `R ≫ λ`, và chọn đúng giải pháp công nghiệp (**Near-Field FFT** / **CATR**) thay vì hạ tần số.
2. **Phân biệt mô hình đỉnh phẳng vs búp thật:** vùng phủ `-3 dB` của anten thật luôn bị hụt khoảng `~2 dB` so với mô hình hộp phẳng lý tưởng (`4π/Ω_A`) do tràn rìa và búp phụ.
3. **Thuộc lòng hai phép nhẩm siêu tốc:** gom 2 chiều → 1 chiều bằng mặt phản xạ = **`+3.01 dB`**; đổi chuẩn **`dBi = dBd + 2.15 dB`**.
4. **Ranh giới Nguyên lý nghịch đảo:** đúng cho bản thân anten kim loại thụ động, **sai** ngay khi ghép `Ferrite Circulator`, `Isolator`, `PA` hoặc `LNA`!

- **Trạng thái bài học:** ✅ **ĐÃ ĐÓNG PHIÊN BÀI 02 — HOÀN THÀNH 10.0 / 10.0.**
