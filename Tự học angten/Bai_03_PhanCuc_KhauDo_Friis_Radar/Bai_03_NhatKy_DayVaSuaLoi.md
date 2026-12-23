# NHẬT KÝ DẠY HỌC & SỬA LỖI — BÀI 03

> **Chủ đề:** Phân cực (LP/CP/AR/PLF/XPD), Băng thông, Chiều dài & Khẩu độ hiệu dụng, Phương trình Friis & Radar
> **Mục tiêu:** Đạt chuẩn 10/10 kỹ sư RF/Anten Tập đoàn Viettel (không sót bẫy phỏng vấn sâu)

---

## VÒNG 1 — Đánh giá ban đầu: **8.50 / 10.0 (CHƯA PASS)**

### Kết quả đạt được
- Học sinh tính chuẩn **100%** cả 5 câu cơ bản của `Bai_03_DeKiemTra.md` (LP/CP/EP, PLF, Overlapped BW, Friis 2 cách dB & tuyến tính, Radar $1/R^4$, và phản biện cơ bản vụ không khí hút sóng trong chân không).

### 3 Lỗ hổng cực sâu bị phát hiện (tổng −1.50đ)
| # | Bẫy phỏng vấn Viettel | Điểm trừ | Mô tả lỗi / Kiến thức bị thiếu |
|---|---|---|---|
| **1** | **Phản xạ đảo tay CP & Chỉ số XPD** | **−0.50đ** | Chưa nắm cơ chế sóng **RHCP** phản xạ 1 lần trên mặt phẳng kim loại / giọt mưa hình cầu đổi thành **LHCP** (nên Radar CP khử nhiễu mưa siêu tốt). Chưa nắm công thức quy đổi $AR \leftrightarrow XPD$: $r = 10^{AR_{\text{dB}}/20}$, $XPD_{\text{dB}} = 20\log_{10}\!\left(\frac{r+1}{r-1}\right)$ (mốc `AR = 1.73 dB → XPD ≈ 20 dB` trong bài Liang 2015). |
| **2** | **Cố định Gain ($1/f^2$) vs Cố định Chảo ($f^2$) & Tối ưu Radar bằng chảo** | **−0.50đ** | Chỉ mới nắm chiều cố định $G_t, G_r$ ($P_r \propto 1/f^2$). Chưa đảo ngược được sang trường hợp cố định 2 chảo parabol ($P_r/P_t = \frac{A_{et}A_{er}}{\lambda^2 R^2} \propto f^2 \Rightarrow$ ×2 tần số lại **TĂNG +6 dB**!). Trong Radar, chưa nắm cách tối ưu thực tế không tăng $P_t$ ×16 mà tăng **$G$ lên ×4 (+6 dB)** hoặc tăng **đường kính chảo $d$ lên ×2** ($P_r \propto G^2 \propto d^4$). |
| **3** | **Liên thông trường → mạch thu RF ($l_e \to V_{oc} \to P_T$)** | **−0.50đ** | Chưa luyện bài tính nối từ cường độ điện trường đỉnh $|E_i|$ (V/m) → điện áp mạch hở đỉnh $|V_{oc}| = |E_i|\,|l_e|$ → công suất cực đại ra tải phối hợp liên hợp $P_T = \frac{|V_{oc}|^2}{8 R_{rad}}$ (phân biệt đỉnh vs RMS) → kiểm chéo lại $A_{em} = P_T / W_i$ và $D_0$. |

---

## BẢN NÂNG CẤP ĐÃ THỰC HIỆN (Chuẩn bị cho Vòng 2)

1. **Vẽ mới hình ảnh gỡ rối trực quan:**
   - File: `images/fix03_dao_tay_CP_va_chao_co_dinh_f2.png` (DPI 170, font `DejaVu Sans`, đã kiểm tra thị giác bằng `read_file` sạch lỗi đè chữ & glyph).
   - Nội dung gồm 4 khung đối chiếu: (1A) Radar RHCP phản xạ giọt mưa thành LHCP bị triệt tiêu; (1B) Đồ thị quy đổi `AR (dB) ↔ XPD (dB)` với 3 mốc `1.0 / 1.73 / 3.0 dB`; (2) Bảng đối lập Cố định Gain (−6 dB) vs Cố định Chảo (+6 dB) kèm mẹo tối ưu Radar bằng chảo $d$; (3) Sơ đồ mạch tương đương Thevenin nối $\vec{E}_i \to V_{oc} \to P_T \to A_{em}$.
2. **Nâng cấp Giáo trình `Bai_03_GiaoTrinh.md`:**
   - Bổ sung trọn vẹn mục **`## 9. 🩹 Góc Gỡ Rối & 3 Bẫy Phỏng Vấn Cực Sâu Viettel (Nâng cấp sau Vòng 1)`**, nhúng hình `fix03` và thêm **3 ví dụ mẫu mới đã kiểm chứng bằng Python** (Ví dụ 9.1 XPD từ $AR = 1.50\text{ dB}$; Ví dụ 9.2 Hai chảo $0.8\text{ m}$ ở 5 vs 10 GHz; Ví dụ 9.3 Dipole $\lambda/2$ tại 300 MHz kiểm chéo về $D_0 = 2.16\text{ dBi}$).
3. **Soạn mới Đề kiểm tra Vòng 2 (`Bai_03_DeKiemTra_Vong2.md`):**
   - Thang 10.0 điểm (4 câu × 2.5đ), **KHÔNG chứa đáp án**, đánh thẳng vào cả 3 bẫy phỏng vấn sâu bằng bộ số liệu hoàn toàn mới.

---

## VÒNG 2 — Kết quả: **10.0 / 10.0 ✅ PASS KHÔNG TÌ VẾT!**

| Câu | Nội dung kiểm tra | Điểm | Kết quả học sinh |
| :---: | :--- | :---: | :--- |
| **1** | Cố định chảo `1.2 m / 60%`, `20 km`, `1 W` (6 vs 12 GHz) | **2.5 / 2.5** | $A_e = 0.6786\text{ m}^2$; $P_r = -33.37\text{ dBm}$ @ 6 GHz và $-27.35\text{ dBm}$ @ 12 GHz; giải thích sắc nét $+12.04 - 6.02 = +6.02\text{ dB}$. |
| **2** | Phản xạ đảo tay CP (khử mưa) & quy đổi $AR \leftrightarrow XPD$ | **2.5 / 2.5** | Giải thích chuẩn RHCP phản xạ 1 lần giọt mưa → LHCP bị triệt tiêu (còn phản xạ chẵn lần trên máy bay giữ RHCP); `AR = 2.0 dB → r = 1.2589 → XPD = 18.82 dB` và mốc `AR = 3 dB → XPD = 15.34 dB`. |
| **3** | Nâng tầm Radar Monostatic ×2 giữ nguyên $P_t$ | **2.5 / 2.5** | Tăng Gain $G$ lên $4\times$ (`+6.02 dB`), tăng đường kính chảo parabol $d$ từ `1.0 m → 2.0 m` (vì $P_r \propto G^2 \propto d^4$). |
| **4** | Liên thông $E_i \to V_{oc} \to P_T \to W_i \to A_{em} \to D_0$ | **2.5 / 2.5** | $|E_i| = 10\text{ mV/m} \to |V_{oc}| = 1.50\text{ mV} \to P_T = 3.853\text{ nW} \to W_i = 1.326\times 10^{-7}\text{ W/m}^2 \to A_{em} = 290.5\text{ cm}^2 \to D_0 = 1.653\ (2.18\text{ dBi})$. |

### 4 Bài học khắc cốt ghi tâm sau Bài 03 (Chuẩn phỏng vấn Viettel 20 triệu)
1. **Phản xạ đảo tay CP & XPD:** Sóng CP phản xạ **lẻ lần** (giọt mưa cầu, gương phẳng) luôn **đổi tay** (RHCP ↔ LHCP), giúp Radar CP lọc nhiễu mưa siêu tốt; **phản xạ chẵn lần** giữ nguyên tay phân cực. Độ sạch của phân cực tròn được định lượng qua $XPD_{\text{dB}} = 20\log_{10}\!\left(\frac{r+1}{r-1}\right)$ với $r = 10^{AR_{\text{dB}}/20}$ (`AR ≤ 3 dB ⇔ XPD ≥ 15.34 dB`; `AR = 1.73 dB ⇔ XPD ≈ 20 dB`).
2. **Đọc kỹ điều kiện "Cố định Gain" vs "Cố định Chảo" trong Friis:** Trong chân không **không** có không khí hút sóng; cố định Gain ($G_t, G_r$) → $P_r \propto 1/f^2$ (**−6 dB** khi ×2 $f$) vì lưới thu $A_{em}$ co lại; cố định chảo ($A_{et}, A_{er}$) → $P_r \propto f^2$ (**+6 dB** khi ×2 $f$) vì Gain 2 chảo tăng tổng cộng $+12\text{ dB}$ thắng FSPL $+6\text{ dB}$.
3. **Tối ưu Radar $1/R^4$ bằng anten thay vì nhồi $P_t$:** Tăng tầm phát hiện Radar gấp đôi tốn $P_t$ gấp **16 lần** (−12 dB) — quá đắt và nóng; giải pháp kỹ sư Viettel là tăng **Gain lên 4 lần (+6 dB)** hoặc tăng **đường kính chảo gấp đôi** ($P_r \propto G^2 \propto d^4$).
4. **Cầu nối trường ↔ mạch thu RF không bao giờ lệch hệ số 2:** Với biên độ **đỉnh** $|V_{oc}| = |E_i|\,|l_e|$ và anten không tổn hao phối hợp liên hợp ($Z_T = Z_A^*$), công suất cực đại ra tải luôn là $P_T = \frac{|V_{oc}|^2}{8 R_{rad}}$, khớp hoàn toàn ngược lại $A_{em} = P_T / W_i = \frac{\lambda^2}{4\pi}D_0$ (với $W_i = \frac{|E_i|^2}{2\eta_0}$).

- **Kết luận cuối Bài 03:** **✅ HOÀN THÀNH — 10.0 / 10.0 (Chuyển sang Bài 04: Smith Chart & Phối hợp trở kháng)**
