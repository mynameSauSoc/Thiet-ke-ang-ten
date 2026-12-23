# NHẬT KÝ DẠY VÀ SỬA LỖI — BÀI 08: TRUYỀN SÓNG, FRESNEL, VEDENSKI, ĐỐI LƯU, ĐIỆN LY & LINK BUDGET

## 1. Kết quả đánh giá Vòng 1
- **Điểm Vòng 1:** **8.50 / 10.0** — **CHƯA PASS** (chưa đạt chuẩn 10/10 Kỹ sư RF/Viễn thông Viettel 20 triệu).
- **Điểm mạnh:** Học sinh giải cực chuẩn cả 5 câu cơ bản, **không sai bất kỳ đơn vị nào** (kể cả bẫy `80.8 N_e / f²`, đổi `km ↔ m` trong Vedenski/Fresnel, và `dBm/FSPL/MDS/Margin`).

## 2. Phân tích 3 lỗ hổng thực chiến (Vòng 1)

| # | Lỗ hổng | Điểm trừ | Bản chất cần vá |
|---|---|:---:|---|
| 1 | **Quên Độ cong Trái Đất (Earth Bulge) & Chiều cao hiệu dụng $h_1', h_2'$** | −0.50đ | Tuyến vi ba dài ($10\text{–}40\text{ km}$) phải cộng độ lồi $h_{\text{lồi}} = \dfrac{l_1 l_2}{2ka} = \dfrac{l_{1,\text{km}} l_{2,\text{km}}}{12.74\,k}$ [m] ($k = 4/3$) vào vật cản trước khi tính $h_2$. Trong Vedenski mặt đất cong phải thay $h_1, h_2$ bằng $h_1' = h_1 - \delta h_1,\; h_2' = h_2 - \delta h_2$ với $A_1 C = r\frac{h_1}{h_1+h_2}$, $B_1 C = r\frac{h_2}{h_1+h_2}$, $\delta h = \frac{d^2}{2ka}$. |
| 2 | **Giải ngược $R_{\max}$ từ Link Budget & Liên thông $E_h$ (RMS) $\to P_r$ (dBm)** | −0.50đ | Thiếu $\Delta M$ dB $\implies R_{\max} = R \cdot 10^{-\Delta M/20}$; ưu tiên cứu tuyến UAV ngay tại **Trạm mặt đất** ($G_{rx}$, LNA sát anten giảm $L_{rx}$/$NF$, giảm băng thông $B$) để không tốn pin/tải bay. Đổi từ $E_h$ sang $P_r$: $W_i = \frac{E_h^2}{120\pi}$ (**KHÔNG chia 2** vì $E_h$ đã là RMS!) rồi nhân $A_{em,r} = \frac{\lambda^2}{4\pi} G_r$. |
| 3 | **Faraday Rotation vệ tinh & 2 Đỉnh Hấp thụ Khí quyển** | −0.50đ | Sóng LP xuyên điện ly + từ trường $\vec{B}_0$ bị xoắn góc $\Delta\Omega \propto \frac{\int N_e B_\parallel ds}{f^2}$ gây mất sóng $\implies$ vệ tinh (GPS, VinaSat, Starlink) chuộng **CP** ($PLF = 1$). Nắm đồ thị hấp thụ khí quyển ($1\text{–}100\text{ GHz}$): cửa sổ vàng ($<15$, $35$, $94\text{ GHz}$) vs 2 đỉnh **$22.2\text{ GHz}$ ($H_2O \sim 0.2\text{ dB/km}$)** và **$60\text{ GHz}$ ($O_2 \sim 15\text{ dB/km}$ — chống nghe lén LPI!)**. |

## 3. Bản nâng cấp đã hoàn tất (chuẩn bị cho Vòng 2)
1. **Hình ảnh gỡ rối mới (đã kiểm tra thị giác bằng `read_file`, DPI 170, sạch 100% không đè chữ/lộ đáp án):**
   - `images/fix08_do_cong_trai_dat_faraday_va_cuu_tuyen.png` gồm 4 panel:
     - *Panel 1:* Hình học bụng Trái Đất lồi $h_{\text{lồi}}$ đẩy đồi chọc thủng $0.6 F_1$ + công thức $h_1', h_2'$ (lấy ví dụ $20\text{ km}$, KHÔNG trùng số $24\text{ km}$ của đề Vòng 2).
     - *Panel 2:* Faraday Rotation so sánh trực quan LP (bị xoắn, mất sóng) vs CP (miễn nhiễm 100%, $PLF = 1$).
     - *Panel 3:* Đồ thị log-log suy hao khí quyển $1\text{–}100\text{ GHz}$ (ITU-R P.676 mực nước biển), đánh dấu rõ $22.2\text{ GHz}$ ($H_2O$), $60\text{ GHz}$ ($O_2 \approx 15\text{ dB/km}$) và các cửa sổ truyền tốt.
     - *Panel 4:* Cầu nối $E_h$ (RMS) $\to W_i \to A_{em,r} \to P_r$ (dBm) kèm cảnh báo RMS vs Đỉnh + 4 đòn bẩy cứu Link Budget UAV ở Trạm mặt đất.
2. **Cập nhật giáo trình `Bai_08_GiaoTrinh.md`:**
   - Bổ sung trọn vẹn **Mục 8: "🩹 Góc Gỡ Rối & 3 Bài Toán Thực Chiến Viễn Thông Viettel"**, chèn `./images/fix08_do_cong_trai_dat_faraday_va_cuu_tuyen.png`.
   - Thêm **2 ví dụ mẫu kiểm chứng bằng Python** (khác hoàn toàn số liệu đề Vòng 2): VD gỡ rối A (Fresnel 5 GHz / 20 km + Vedenski mặt đất cong 200 MHz / 18 km đổi sang $P_r$) & VD gỡ rối B (giải ngược $R_{\max}$ từ $8\text{ km}$, thiếu $4.5\text{ dB}$).
3. **Tạo đề kiểm tra Vòng 2 (`Bai_08_DeKiemTra_Vong2.md`):**
   - 4 câu mới, thang **10.0 điểm**, **không đáp án / không gợi ý lộ kết quả**:
     - Câu 1 (2.5đ): Fresnel $7\text{ GHz}$ / $24\text{ km}$ có xét $h_{\text{lồi}}$ ($k = 4/3$).
     - Câu 2 (2.5đ): Vedenski mặt đất cong ($a_{td} = 8500\text{ km}$) $300\text{ MHz}$ / $15\text{ km}$ + đổi $E_h'$ (RMS) $\to P_r$ (W & dBm).
     - Câu 3 (2.5đ): Giải ngược $R_{\max}$ & 3 giải pháp định lượng cứu tuyến UAV ở Trạm mặt đất (không tốn pin).
     - Câu 4 (2.5đ): Phỏng vấn Faraday Rotation (CP vs LP) & 2 đỉnh $22.2 / 60\text{ GHz}$.

## 4. Kết quả Vòng 2 — **10.0 / 10.0 (PASS KHÔNG TÌ VẾT!)**
- **Câu 1 (2.5 / 2.5đ):** Fresnel $7\text{ GHz} / 24\text{ km}$ có xét độ cong Trái Đất ($k = 4/3$): $h_{\text{lồi}} = 8.48\text{ m}$, $F_1 = 16.04\text{ m}$, $\Delta h = 9.62\text{ m}$, $h_2 = 66.20\text{ m}$ (nếu quên $h_{\text{lồi}}$ sẽ xây cột thu thấp hụt tới **$16.96\text{ m}$**!).
- **Câu 2 (2.5 / 2.5đ):** Vedenski mặt đất cong ($a_{td} = 8{,}500\text{ km}$): $A_1 C = 10.38\text{ km}$, $B_1 C = 4.62\text{ km}$, $h_1' = 29.66\text{ m}$, $h_2' = 14.75\text{ m}$, $E_h' = 8.47\text{ mV/m}$. Chuyển đổi chuẩn từ **RMS (không chia 2)**: $W_i = 1.91\times 10^{-7}\text{ W/m}^2$, $A_{em,r} = 0.1308\text{ m}^2$, $P_r = 2.49\times 10^{-8}\text{ W} = \mathbf{-46.04\text{ dBm}}$.
- **Câu 3 (2.5 / 2.5đ):** Giải ngược cự ly bay an toàn tối đa $R_{\max} = \mathbf{3.53\text{ km}}$ và đề xuất đúng **3 giải pháp định lượng** cứu tuyến UAV ngay tại Trạm mặt đất (không tốn pin / không tăng tải UAV!).
- **Câu 4 (2.5 / 2.5đ):** Giải thích sắc bén **Faraday Rotation** (CP vs LP cho vệ tinh) và 2 đỉnh hấp thụ khí quyển **$22.2\text{ GHz}$ ($H_2O$)** / **$60\text{ GHz}$ ($O_2 \sim 15\text{ dB/km}$, LPI chống nghe lén + tái sử dụng tần số siêu dày)**.

## 5. 4 bài học khắc cốt ghi tâm sau Bài 08
1. **Đừng bao giờ bỏ quên độ cong Trái Đất trên tuyến dài:** Cả Fresnel ($h_{\text{lồi}} = \frac{l_{1,\text{km}}l_{2,\text{km}}}{12.74\,k}$) lẫn Vedenski ($h_1', h_2'$ qua điểm phản xạ $C$) đều chịu ảnh hưởng mạnh của Trái Đất cong ($k = 4/3, a_{td} \approx 8{,}500\text{ km}$).
2. **Tỉnh táo với 2 bẫy đơn vị/đính chính kinh điển:**
   - Công thức điện ly: $N_e$ [e/m³] đi với $f$ [Hz] (hoặc $N_e$ [e/cm³] đi với $f$ [kHz]); **KHÔNG** trộn $\text{e/cm}^3$ với $\text{Hz}$!
   - Đính chính Slide ET3280 Ch.8 tr.19: bán kính cong tia sóng đối lưu chuẩn là **$R = 25{,}000\text{ km}$** (không phải `2500 km`).
3. **Bẫy RMS vs Đỉnh khi nối $E_h \to P_r$:** Cường độ trường hiệu dụng $E_h$ (Vedenski / ET3280) tính mật độ công suất $W_i = \frac{E_h^2}{120\pi}$ (**KHÔNG chia 2**!); chỉ biên độ đỉnh $E_0$ mới chia 2.
4. **Tư duy hệ thống kiểu Viettel khi cứu Link Budget:** Luôn kiểm tra giải ngược $R_{\max} = R\cdot 10^{-\Delta M/20}$ và ưu tiên nâng cấp phía **Trạm mặt đất** ($G_{rx}$, LNA sát anten hạ $L_{rx}/NF$, giảm $B$) trước khi động vào pin/tải bay UAV. Đồng thời dùng **CP** chống Faraday cho vệ tinh và tận dụng đỉnh **$60\text{ GHz}$ ($O_2 \sim 15\text{ dB/km}$)** cho liên kết ngắn bảo mật cao (LPI)!
