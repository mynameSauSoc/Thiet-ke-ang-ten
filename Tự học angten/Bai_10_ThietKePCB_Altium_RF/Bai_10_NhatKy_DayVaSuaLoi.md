# NHẬT KÝ DẠY & SỬA LỖI — BÀI 10: THIẾT KẾ MẠCH PCB ĂNG-TEN THỰC TẾ TRÊN ALTIUM DESIGNER

---

## Vòng 1 — Đánh giá của Giáo viên Trưởng
- **Điểm Vòng 1:** **`8.50 / 10.0`** — **CHƯA PASS** *(chưa đạt chuẩn 10/10 Kỹ sư PCB RF Viettel 20 triệu)*
- **Điểm mạnh học sinh đã nắm vững:**
  - Quy trình 7 bước chuyển đổi `HFSS → DXF (mm 1:1) → Altium Region → RF Rules → DRC 0 Errors → Gerber RS-274X + Viewer`.
  - Via Stitching ($s_{\text{via}} \le \lambda_g/10$), chuyển tiếp đầu nối SMA cạnh mạch (`GND Cutout` + `Taper`), mạng $\Pi$ `0402` & `Keep-Out Zone`.
  - Cách ghép thông minh Panel `100 × 100 mm` tối ưu ngân sách `1 triệu VNĐ`.

---

## 3 Lỗ hổng Layout PCB RF Đắt Giá Phát Hiện ở Vòng 1

| STT | Mức trừ | Lỗ hổng cụ thể | Giải pháp sửa lỗi đã bổ sung |
| :---: | :---: | :--- | :--- |
| **1** | `-0.50đ` | **Chưa biết tự tính $\varepsilon_{reff}$ từ pha $\angle S_{21}$ của Thru Line & Bẫy mạ vàng `ENIG` chứa Niken sắt từ:** Ở `5.8 GHz` độ sâu da $\delta \approx 0.87\ \mu\text{m}$ khiến dòng RF xuyên qua vàng `0.05 µm` và chảy ngay trong lớp đệm Niken (`3–6 µm`, $\rho \approx 4\times$ đồng, vật liệu sắt từ) làm tăng vọt suy hao. Chưa nắm công thức đảo pha unwrapped của `Thru Line` để suy ra $\varepsilon_{reff}$ & suy hao `dB/cm`. | Băm nhỏ 3 bước giải thích Skin Depth + so sánh `ENIG` vs `Immersion Silver / OSP` trong Mục 8.1; đưa quy trình 2 bước tính $\varepsilon_{reff}$ & `dB/cm` kèm ví dụ kiểm chứng Python (`L = 30 mm, Δf = 1 GHz, |Δφ| = 66° → εreff = 3.36, α = 0.18 dB/cm`) trong Mục 8.4; minh họa trực quan ở Panel 1 & Panel 4 của `fix10_...png`. |
| **2** | `-0.50đ` | **Bẫy `Thermal Relief` (4 nan mảnh) trên Altium:** Mặc định Altium nối pad `GND` bằng 4 nan mảnh sinh cảm kháng ký sinh $+j10\text{–}18\ \Omega$ ở `5.8 GHz`, phá nát điểm mass của tụ/cuộn cảm song song mạng $\Pi$ `0402` và chân vỏ SMA. | Bổ sung ví dụ cảm kháng $X_L = 2\pi f L$ ($0.3\text{–}0.5\text{ nH} \implies +j10.9\text{ đến }+j18.2\ \Omega$ @ `5.8 GHz`) + hướng dẫn chính xác menu Altium (`Design → Rules → Plane → Polygon Connect Style → Direct Connect`) ở Mục 8.2; minh họa trực quan tại Panel 2 của `fix10_...png`. |
| **3** | `-0.50đ` | **Lỗi cắt đứt đường hồi tiếp mặt đất (`Return Path Split`):** Dòng hồi tiếp RF bám sát ngay bên dưới đường `50 Ω` trên lớp `L2 GND`. Nếu đường tín hiệu số (`SPI`/`I2C`) cắt ngang `L2 GND` → dòng hồi tiếp buộc chạy vòng lớn → tăng cảm nối tiếp, hỏng `S11` và phát nhiễu EMI cực mạnh. | Bổ sung giải thích cơ chế vật lý + luật giữ liền mạch `L2 GND` (`≥ 3W` mỗi bên đường RF) ở Mục 8.3; minh họa so sánh `L2 GND liền` vs `L2 GND bị rãnh cắt` tại Panel 3 của `fix10_...png`. |

---

## Hồ sơ nâng cấp đã hoàn tất sau Vòng 1
1. **Hình ảnh gỡ rối mới (đã kiểm tra thị giác bằng `read_file`, 0 lỗi font, 0 đè chữ):**
   - `images/fix10_ENIG_DirectConnect_ReturnPath_va_ThruCalc.png` (DPI 170, font `DejaVu Sans`, 4 panel trực quan: `ENIG vs Silver/OSP`, `Thermal Relief vs Direct Connect`, `Return Path Split`, `Công thức 2 bước Thru Line`).
2. **Giáo trình đã cập nhật:**
   - `Bai_10_GiaoTrinh.md` — bổ sung **`## 8. 🩹 Góc Gỡ Rối & 3 Bí Kíp Layout PCB RF Đắt Giá`**, chèn hình `fix10_...png` và ví dụ tính mẫu độc lập (không trùng số liệu đề Vòng 2).
3. **Đề kiểm tra Vòng 2 (tách bạch, KHÔNG đáp án, thang 10.0 điểm):**
   - `Bai_10_DeKiemTra_Vong2.md` — 4 câu mới tập trung kiểm tra dứt điểm cả 3 lỗ hổng trên + câu phỏng vấn thực chiến checklist trước khi gửi Gerber.

---

## Vòng 2 — Kết quả Kiểm tra lại (`10.0 / 10.0` — **PASS KHÔNG TÌ VẾT ✅**)
- **Điểm Vòng 2:** **`10.0 / 10.0`** — **HOÀN THÀNH XUẤT SẮC**
- **Chi tiết chấm điểm từng câu:**
  - **Câu 1 (3.0/3.0):** Tính chuẩn từ `Thru Line 50 mm` trên VNA: $\varepsilon_{reff} = 3.24$, suy hao $\alpha = 0.25\text{ dB/cm}$, kết luận chính xác tần số cộng hưởng $f_0$ đo thật **tụt xuống thấp hơn** so với mô phỏng vì $\varepsilon_{reff,\text{thực}} = 3.24 > 3.20$.
  - **Câu 2 (2.5/2.5):** Giải mã sắc bén bẫy mạ vàng **`ENIG`** ($\delta = 0.87\ \mu\text{m}$ @ `5.8 GHz` xuyên qua lớp vàng `0.05 µm`, chảy ngay trong lớp **Niken sắt từ `3–6 µm`** gây tổn hao lớn); đề xuất đúng 2 lớp mạ chuẩn RF **`Immersion Silver`** và **`OSP`**.
  - **Câu 3 (2.5/2.5):** Tính đúng cảm kháng ký sinh $X_L = 14.58\ \Omega$ @ `5.8 GHz` của **`Thermal Relief`** (4 nan mảnh, $L = 0.4\text{ nH}$) → đổi sang **`Direct Connect`** đúng đường dẫn menu Altium + `T → G → A` repour; giải thích sâu **`Return Path Split`** cắt ngang `L2 GND` biến rãnh cắt thành ăng-ten khe phát EMI.
  - **Câu 4 (2.0/2.0):** Liệt kê đầy đủ **4 hạng mục kiểm tra sống còn** trong Gerber Viewer & thông số đặt hàng xưởng (`Stackup`, kích thước chân kẹp SMA, lớp sơn xanh Solder Mask, Drill/Clearance).

---

## 4 Bài học khắc cốt ghi tâm của Bài 10
1. **Không sai lệch bản vẽ:** `HFSS → DXF (mm 1:1) → Region → Ctrl+M` (đặc biệt không quên `Bottom_GND`/khe `DGS` và `Keep-Out` mọi lớp cho IFA/Liang 2015).
2. **Đường truyền & chuyển tiếp chuẩn RF:** `CPWG 50 Ω` + góc `45°`/bo cong + **`GND Cutout` dưới pad SMA + `Taper`** + **`Direct Connect`** (`T → G → A`) + giữ liền mạch **`L2 GND`** (không tạo `Return Path Split`) + `Via Stitching` ($s_{\text{via}} \le \lambda_g/10$).
3. **Bẫy vật liệu & lớp mạ:** Tránh **`ENIG`** cho mạch cao tần `> 5 GHz` (vì Niken sắt từ chắn lớp Skin Depth $\delta < 1\ \mu\text{m}$) → chọn **`Immersion Silver`** hoặc **`OSP`**; cân nhắc mở sơn xanh **`Solder Mask Opening`** trên mặt Patch cao tần.
4. **Thực nghiệm tiết kiệm:** Ghép `Panel 100 × 100 mm` gọn trong **1 triệu VNĐ** và **luôn đặt kèm 1 đoạn `Thru Line 50 Ω`** để tự giải $\varepsilon_{reff}$ & suy hao `dB/cm` thực tế của lô FR-4 xưởng giao!
