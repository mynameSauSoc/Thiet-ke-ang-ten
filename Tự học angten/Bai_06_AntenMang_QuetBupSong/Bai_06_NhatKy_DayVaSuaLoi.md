# NHẬT KÝ DẠY HỌC & SỬA LỖI — BÀI 06 (ANTEN MẢNG & MẢNG PHA 5G/RADAR)

> **Thư mục bài học:** `D:\Thiết kế ăng ten\Tự học angten\Bai_06_AntenMang_QuetBupSong\`  
> **Mục tiêu đạt chuẩn:** Kỹ sư RF/Anten 5G & Radar Viettel (mức lương 20 triệu), xuất phát từ con số 0.

---

## 📊 TỔNG HỢP KẾT QUẢ CÁC VÒNG KIỂM TRA

| Vòng | Đề kiểm tra | Điểm số | Trạng thái | Ghi chú chính |
| :---: | :--- | :---: | :---: | :--- |
| **Vòng 1** | `Bai_06_DeKiemTra.md` (5 câu) | **8.50 / 10.0** | ⚠️ **CHƯA PASS** | Nắm vững nền tảng, nhưng thiếu 3 kỹ năng thực chiến mảng pha Viettel |
| **Vòng 2** | `Bai_06_DeKiemTra_Vong2.md` (4 câu) | **10.0 / 10.0** | ✅ **PASS KHÔNG TÌ VẾT** | Giải chuẩn GL, Scan Loss, Beam Squint/TTD, mảng 8×8, 5-bit & 2 nguyên nhân thực tế ngoài $\cos\theta_0$ |

---

## 🔍 PHÂN TÍCH 3 LỖ HỔNG VÒNG 1 (TỪ ĐÁNH GIÁ GIÁO VIÊN TRƯỞNG)

1. **Lỗ hổng 1 (−0.50đ) — Chưa tự giải góc mọc Grating Lobe $\theta_{GL}$ & Hiện tượng Scan Loss ($\cos\theta_0$):**
   - Mới dừng ở bước kiểm tra điều kiện $d < d_{\max}$, chưa giải trực tiếp $\sin\theta_{GL} = \sin\theta_0 + m\frac{\lambda}{d}$ ($m = \pm 1$, kiểm tra $|\sin\theta_{GL}| \le 1$).
   - Chưa giải thích bằng hình học **khẩu độ hình chiếu** $L_{\text{proj}} = L\cos\theta_0$ vì sao khi quét góc lớn thì búp chính giãn theo $1/\cos\theta_0$ và Gain tụt theo $\cos\theta_0$ (Scan Loss: tại $60^\circ$ mất $-3.01\text{ dB}$).

2. **Lỗ hổng 2 (−0.50đ) — Lệch búp theo tần số (Beam Squint) & Giải pháp True Time Delay (TTD):**
   - Chưa nắm công thức trượt góc búp khi dùng Phase Shifter cố định pha: $\sin\theta(f) = \frac{f_0}{f}\sin\theta_0$.
   - Chưa biết giải pháp chuẩn Radar băng rộng Viettel: dùng **TTD** ($\Delta\tau = \frac{d\sin\theta_0}{c}$) để $\alpha(f) = -2\pi f\Delta\tau$ tự điều chỉnh theo tần số $f$, khóa cứng búp chính trên toàn băng.

3. **Lỗ hổng 3 (−0.50đ) — Nhẩm nhanh HPBW, Gain mảng & Bộ dịch pha số $b$-bit:**
   - Thiếu 3 công thức nhẩm nhanh dùng hàng ngày khi họp thiết kế:
     - $HPBW_0 \approx \dfrac{50.8^\circ}{N d/\lambda}$ (với $d = 0.5\lambda$: $\approx \dfrac{101.6^\circ}{N}$).
     - $G_{\text{array}}(\text{dBi}) \approx G_e + 10\log_{10}(N_{\text{tổng}}) - \text{Loss}_{\text{feed}}$.
     - Độ phân giải bộ dịch pha số $b$-bit: $\Delta\alpha = 360^\circ / 2^b$.

---

## 🛠️ HỒ SƠ NÂNG CẤP GIÁO TRÌNH & HÌNH ẢNH GỠ RỐI (ĐÃ HOÀN TẤT)

- **Ảnh gỡ rối mới (170 DPI, kiểm chứng NumPy & kiểm tra thị giác bằng `read_file` sạch 100%):**
  - `images/fix06_scan_loss_beam_squint_va_giai_GL.png`:
    - Panel 1 (trái): Sơ đồ hình học khẩu độ chiếu $L_{\text{proj}} = L\cos\theta_0$ + đường cong Scan Loss $10\log_{10}(\cos\theta_0)$ (`0°..75°`).
    - Panel 2 (phải): Mô phỏng NumPy mảng $N=16, d=15\text{ mm}, \theta_0=40^\circ$ ở `9 / 10 / 11 GHz` — so sánh trực quan **Phase Shifter bị Beam Squint** (`45.6° / 40.0° / 35.8°`, trượt `9.8°`) vs **TTD khóa cứng đúng `40.0°`** ($\Delta\tau = 32.14\text{ ps}$).
    - Panel 3 (dưới): 3 thẻ công thức tra nhanh (Giải góc GL, Nhẩm nhanh HPBW/Gain, Bộ dịch pha số 3/4/6-bit & Beam Squint/TTD).
- **Cập nhật `Bai_06_GiaoTrinh.md`:**
  - Bổ sung **Mục 9: 🩹 Góc Gỡ Rối & 3 Vũ Khí Mảng Pha Thực Chiến Viettel** (băm nhỏ từng bước + 2 ví dụ mẫu mới **VD4 & VD5** kiểm chứng Python, số liệu độc lập hoàn toàn với đề Vòng 2).
- **Tạo đề phục thù `Bai_06_DeKiemTra_Vong2.md`:**
  - Thang 10.0 điểm (4 câu × 2.5đ), **KHÔNG đáp án**, bao phủ trọn vẹn cả 3 lỗ hổng + câu phỏng vấn giải thích tại sao thực tế ở $60^\circ$ Gain tụt mạnh hơn $-3\text{ dB}$.

---

## 🏆 KẾT QUẢ CHẤM ĐIỂM VÒNG 2 (**10.0 / 10.0 — PASS KHÔNG TÌ VẾT**)

| Câu | Nội dung kiểm tra | Kết quả học sinh | Điểm |
| :---: | :--- | :--- | :---: |
| **Câu 1** | Giải góc Grating Lobe & Scan Loss ($N=12, d=0.8\lambda, \theta_0=+40^\circ$) | Có dính GL tại $\theta_{GL} = -37.39^\circ$; $HPBW_0 = 5.29^\circ$, $HPBW(40^\circ) = 6.91^\circ$, Scan Loss $= -1.16\text{ dB}$ | **2.5 / 2.5** |
| **Câu 2** | Beam Squint & TTD Radar băng X ($f_0=10\text{ GHz}, 9\text{–}11\text{ GHz}, d=15\text{ mm}, \theta_0=30^\circ$) | $9\text{ GHz} \to 33.75^\circ$ ($+3.75^\circ$), $11\text{ GHz} \to 27.04^\circ$ ($-2.96^\circ$); TTD $\Delta\tau = 25.0\text{ ps}$ | **2.5 / 2.5** |
| **Câu 3** | Nhẩm nhanh mảng phẳng $8\times 8$ ($G_e=6.5\text{ dBi}, \text{Loss}=2.5\text{ dB}$, 5-bit) | $G_{\text{array}} = 22.06\text{ dBi}$, $HPBW = 12.70^\circ$ (cả $xz$ & $yz$), 5-bit $\Delta\alpha = 11.25^\circ$ | **2.5 / 2.5** |
| **Câu 4** | Phỏng vấn: vì sao ở $\theta_0=60^\circ$ Gain tụt mạnh hơn $-3\text{ dB}$? | Nêu sắc nét 2 nguyên nhân thực tế: **Element Pattern Roll-off $E_{\text{pt}}(60^\circ)$** và **Mutual Coupling / Active $S_{11}$ (Scan Blindness)** | **2.5 / 2.5** |

---

## 💡 4 BÀI HỌC KHẮC CỐT TỪ BÀI 06 (MANG ĐI PHỎNG VẤN VIETTEL!)

1. **Không bao giờ dừng ở "có dính Grating Lobe không":** phải bấm ngay $\sin\theta_{GL} = \sin\theta_0 + m\lambda/d$ ($m=\pm 1$), kiểm tra $|\sin\theta_{GL}| \le 1$ để biết chính xác búp giả mọc ở góc nào!
2. **Hiểu hình học khẩu độ chiếu $L_{\text{proj}} = L\cos\theta_0$:** quét càng nghiêng, búp càng rộng ($HPBW_0/\cos\theta_0$), Gain càng sụt ($10\log_{10}\cos\theta_0$), và ngoài đời còn tụt mạnh hơn vì **Element Pattern Roll-off** + **Active $S_{11}$ / Scan Blindness**!
3. **Radar/5G băng rộng bắt buộc kiểm tra Beam Squint:** Phase Shifter cố định $\alpha$ làm búp sóng trượt theo $\sin\theta(f) = \frac{f_0}{f}\sin\theta_0$; muốn khóa cứng búp trên toàn băng phải thay bằng **True Time Delay (TTD)** với $\Delta\tau = d\sin\theta_0 / c$.
4. **3 phím tắt họp thiết kế trong 10 giây:** $HPBW_0 \approx \frac{50.8^\circ}{Nd/\lambda}$ ($101.6^\circ/N$ khi $d=0.5\lambda$); $G_{\text{array}} \approx G_e + 10\log_{10}N_{\text{tổng}} - \text{Loss}_{\text{feed}}$; bộ dịch pha số $b$-bit có bước $\Delta\alpha = 360^\circ/2^b$.

> **Trạng thái cuối:** ✅ **HOÀN THÀNH BÀI 06 — 10.0 / 10.0 (ĐÓNG PHIÊN)**
