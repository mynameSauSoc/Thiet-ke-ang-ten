# NHẬT KÝ DẠY & SỬA LỖI — BÀI 12
## Hệ thống 5G Massive MIMO / Radar AESA / Vệ tinh & Chiến lược CV – Phỏng vấn Viettel 20 triệu

---

### 1. Tổng kết Vòng 1
- **Điểm Vòng 1 (`Bai_12_DeKiemTra.md`):** **`8.50 / 10.0`** *(Chưa pass — cần khóa chặt 3 vũ khí cấp hệ thống & thực chiến mảng pha để đạt 10/10 chuẩn Viettel).*
- **Điểm mạnh nổi bật:**
  - Tính chính xác 100% chuỗi thu **Friis Noise Figure** qua cả 3 kịch bản (`A / B / C`).
  - Tính chuẩn **`ECC_S`**, **`DG`**, **`TARC(0°, 180°)`** và chỉ rõ tình huống `TARC(180°) = -9.37 dB` trượt ngưỡng `< -10 dB`.
  - Viết lại **CV 1 trang Viettel 20 triệu** và **Portfolio 5 trang** định lượng rõ ràng, sắc nét.
  - Trả lời trôi chảy, bám sát cấu trúc 4 bước **`STAR-RF`**.

### 2. Chẩn đoán 3 lỗ hổng cốt lõi cần gỡ rối
| # | Mức trừ | Lỗ hổng phát hiện | Biện pháp nâng cấp của TA |
| :-: | :---: | :--- | :--- |
| **1** | `-0.50đ` | Thiếu 3 công thức quyền lực cấp hệ thống: **Độ nhạy máy thu (`S_min` / `MDS`)** (+ hệ số tầm phủ $10^{\Delta/20}$), **`EIRP` mảng chủ động (`20 log10 N`)**, và hệ số phẩm chất **`G/T`**. | Bổ sung **Mục 8.1** trong `Bai_12_GiaoTrinh.md` + Panel 1 của `fix12_...png`, kèm ví dụ số kiểm chứng Python tách bạch hoàn toàn với đề Vòng 2. |
| **2** | `-0.50đ` | Học sinh chưa hình dung rõ quy trình dựng **`Unit-Cell (Master/Slave + Floquet Port)` trên HFSS 2020 R1** (gồm `De-embed`, `TE00/TM00`, `Scan Blindness`) và chưa có **Ma trận chọn nhanh `Decoupling`** theo $s/\lambda_0$ và ràng buộc `GND`. | Bổ sung **Mục 8.2** + Panel 2 (sơ đồ 3D isometric + đồ thị `Active S11(θ)` có đỉnh `Scan Blindness`) & Panel 3 (bảng ma trận + thước đo $s/\lambda_0$). |
| **3** | `-0.50đ` | Chưa có công cụ kiểm chứng nhanh lỗi bấm máy bằng cận trên toán học **`ECC_S,max`** và kỹ thuật ứng xử **"3 giây xoay trục trung thực"** khi gặp câu hỏi ngoài tủ phỏng vấn. | Bổ sung **Mục 8.3** + Panel 4 của `fix12_...png`, chứng minh trực diện ví dụ Vòng 1 (`0.00221 < 0.008` → sai kép). |

### 3. Hồ sơ học liệu đã nâng cấp (chuẩn bị Vòng 2)
- **Ảnh gỡ rối mới (170 DPI, `DejaVu Sans`, kiểm tra thị giác đạt chuẩn 10/10):**
  `./images/fix12_DoNhay_EIRP_GT_UnitCellHFSS_va_MaTranDecoupling.png`
- **Giáo trình đã cập nhật:** `Bai_12_GiaoTrinh.md` (bổ sung trọn **Mục 8: 🩹 Góc Gỡ Rối & 3 Vũ Khí Cấp Hệ Thống Đánh Gục Hội Đồng Viettel**).
- **Đề kiểm tra Vòng 2 (tách bạch 100%, không đáp án):** `Bai_12_DeKiemTra_Vong2.md` (`10.0` điểm, 4 câu đánh thẳng vào 3 lỗ hổng trên).

### 4. Kết quả Vòng 2 (`Bai_12_DeKiemTra_Vong2.md`) — **`10.0 / 10.0` ✅ (PASS không tì vết!)**
- **Câu 1 (3.0 / 3.0):** Tính chuẩn xác cả 3 thông số cấp hệ thống: $S_{\min} = -79.80\text{ dBm} \to -82.80\text{ dBm}$ (giảm `NF` `3.0 dB` tăng tầm phủ không gian tự do `1.4125×` = **`+41.25%`**); $\text{EIRP} = \mathbf{83.66\text{ dBm}} \approx \mathbf{232.53\text{ kW}}$ kèm giải thích rõ `20 log10(N)` (mảng chủ động mỗi phần tử 1 PA) vs `10 log10(N)` (mảng thụ động 1 PA chung); $T_{\text{rx}} = 191.28\text{ K}$, $T_{\text{sys}} = 236.28\text{ K}$, $G/T = \mathbf{12.27\text{ dB/K}}$.
- **Câu 2 (2.5 / 2.5):** Trình bày mạch lạc đủ 4 bước dựng `Unit-Cell (Master/Slave + Floquet Port ≥ λ₀/2 + De-embed + TE00/TM00)` trên HFSS 2020 R1, giải thích chính xác đỉnh `Scan Blindness` do cộng hưởng sóng bề mặt và 2 cách chữa cụ thể.
- **Câu 3 (2.5 / 2.5):** Chọn chuẩn tuyệt đối cả 3 bài toán `Decoupling` thực tế (`Neutralization Line` cho `0.04λ₀`, `EBG Wall` cho `0.22λ₀` cấm hở `GND`, `Phân cực chéo ±45°` cho BTS 5G) kèm giải thích vật lý và đánh đổi.
- **Câu 4 (2.0 / 2.0):** Kiểm chứng chuẩn cận trên **`ECC_S,max = 0.00457`** (lật tẩy số liệu `0.015` bất hợp lệ gấp **`3.28×`**!) và viết kịch bản 4 nhịp **"3 giây xoay trục trung thực"** rất bản lĩnh (đề xuất bảng tra LUT pha–nhiệt trên FPGA + liên hệ kinh nghiệm đo `Thru Line 40 mm`).

### 5. 4 bài học khắc cốt ghi tâm của Bài 12
1. **Quy luật vàng chuỗi thu/phát cấp hệ thống:** Trong chuỗi thu, **`1 dB` suy hao đứng TRƯỚC `LNA` = `+1.0 dB NF_tot`** (giảm `Δ dB` kéo tầm phủ lên `10^(Δ/20)`); trong mảng phát chủ động, mỗi phần tử có 1 PA riêng nên **`EIRP` nhân `+20 log10(N)`** chứ không phải `+10 log10(N)`; với vệ tinh/Radar dùng **`G/T = G_rx − 10 log10(T_sys)`** (tính `T_rx` bằng `F` tuyến tính!).
2. **MIMO 5G không bao giờ tin mù 1 chỉ số:** Phải kiểm đồng thời `|S21| < -20 dB`, `TARC < -10 dB` **ở mọi góc pha $\theta$** (vì góc `180°` dễ trượt ngưỡng!), và **`ECC_S` chỉ đúng khi $\eta > 85\%$** (kiểm lỗi bấm máy nhanh bằng bất đẳng thức tam giác `ECC_S,max`).
3. **Mô phỏng mảng & chọn đúng thuốc `Decoupling`:** Thành thạo `Unit-Cell (Master/Slave + Floquet Port ≥ λ₀/2 + De-embed + TE00/TM00)` để bắt **`Scan Blindness`** trên `Active S11(θ)`. Chọn đúng kỹ thuật tách ghép theo `s/λ₀` & ràng buộc `GND` (`<0.05λ₀` → `Neutralization`, `0.05–0.15λ₀` được hở GND → `DGS`, `0.15–0.35λ₀` cấm hở GND → `EBG Wall`, BTS 5G trùng tâm → `±45°`).
4. **Bản lĩnh CV & Phỏng vấn Viettel 20 triệu:** Đóng gói tài sản thật `< 1 triệu VNĐ` (Liang 2015 `RO4003C` + IronPython + Altium Panel `100×100 mm` + Thru Line `ε_reff` + VNA SOLT/`0402` + `rf_toolkit.py`) thành **CV 1 trang định lượng + Portfolio 5 trang**, trả lời theo khung **`STAR-RF`**, và gặp câu ngoài tủ thì áp dụng **"3 giây xoay trục trung thực"** — tuyệt đối không bịa số!

### 6. Trạng thái hiện tại
- ✅ **HOÀN THÀNH (`10.0 / 10.0` không tì vết)** — Sẵn sàng bước vào **Bài 13: SÁT HẠCH TỐT NGHIỆP Kỹ sư Anten & Truyền sóng Tập đoàn Viettel (Mức lương 20 Triệu)**!
