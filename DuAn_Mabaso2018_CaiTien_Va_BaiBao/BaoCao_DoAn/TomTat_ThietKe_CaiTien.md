---
title: Tóm tắt kỹ thuật — Thiết kế cải tiến ăng-ten patch băng kép DGS phủ kín Bluetooth và WLAN 5.8 GHz
school: TÓM TẮT KẾT QUẢ NGHIÊN CỨU & MÔ PHỎNG
faculty: Kỹ thuật Anten & Siêu cao tần
authors: Nhóm nghiên cứu Anten & RF
advisor: Bộ môn Kỹ thuật Siêu cao tần & Anten
city: Hà Nội
year: 2026
doc_type: TÓM TẮT KỸ THUẬT THIẾT KẾ CẢI TIẾN
---

# Mục tiêu và điểm nổi bật của thiết kế cải tiến

Trên nền bài báo gốc M. Mabaso & P. Kumar (*IJMOT*, Sept. 2018) chỉ phủ **7.8%** Bluetooth và **50.3%** WLAN 5.8 GHz (tái dựng HFSS V11: 17.3% và 0.0%), bản thiết kế cải tiến trên đế **FR-4 thương mại 1.6 mm** giữ nguyên diện tích bo mạch **50 × 50 mm**, thu nhỏ patch **-11.6%** (23.5 × 23.5 mm), xoay khe elip Slot C 90° và tinh chỉnh vị trí Slot B tại **YB = -5.97 mm**, đạt phủ kín **100.0%** cả hai chuẩn ISM với biên dự phòng cân đối hai đầu Bluetooth (**+11.78 / +11.82 MHz**).

Table: Tóm tắt vượt trội của bản cải tiến so với bài báo gốc và bản tái dựng V11
| Chỉ số chính | Bài báo gốc (CST / VNA) | Bản tái dựng (V11) | Bản cải tiến (Đề xuất) |
|---|---|---|---|
| Phủ Bluetooth 2.400–2.4835 | 7.8% (hụt) | 17.3% (hụt) | **100.0% (+11.78 / +11.82 MHz)** |
| Phủ WLAN 5.725–5.875 | 50.3% (hụt) | 0.0% (hụt) | **100.0% (+14.65 / +22.13 MHz)** |
| f₁ / f₂ (GHz) | 2.365 / 5.881 | 2.370 / 5.510 (f₃=6.260) | **2.440 / 5.800 (2 đỉnh sạch)** |
| BW₁ / BW₂ (-10 dB) (MHz) | 82.9 / 162.1 | 87.6 / 163.7 | **107.09 / 186.78** |
| Peak Realized Gain (dBi) | Không báo cáo | 3.57 / 5.16 | **3.65 / 6.02** |
| Hiệu suất bức xạ η_rad (%) | 82.5–83.2 / 88.9 (CST) | 67.36 / 55.33 | **69.36 / 64.79 (FR-4); 92.43 / 95.69 (RO4003C)** |
| XPD tại đỉnh E-plane (dB) | Không báo cáo | 24.85 / 29.86 | **30.33 / 36.18** |

![So sánh hình học và mặt cắt đứng giữa bản tái dựng V11 và bản cải tiến](figs/fig01_so_sanh_hinh_hoc.png){width=14.6}

# Bằng chứng mô phỏng toàn sóng HFSS 2020 R1

1. **Tiến hóa thiết kế (Ant.1 → Ant.2 → Ant.3):** Cặp khe Slot A + B kéo giảm Δf₁ = -460 MHz nhờ sóng chậm; khe elip Slot C xoay 90° tinh chỉnh đưa cả hai băng đạt phủ 100.0%.
2. **Điều khiển tách kênh:** Quét vị trí YB dịch f₁ theo độ nhạy ≈70 MHz/mm trong khi giữ f₂ cố định tại 5.80–5.81 GHz.
3. **Đối chứng đế cao tần Rogers RO4003C:** Nâng hiệu suất bức xạ η_rad từ 69.36% / 64.79% lên **92.43% / 95.69%** (Realized Gain đạt **5.03 / 7.68 dBi**).

![Quá trình tiến hóa thiết kế (Design Evolution): Ant.1 → Ant.2 → Ant.3](figs/fig02_design_evolution.png){width=12.6}

![So sánh |S11|: Bản tái dựng V11 vs Bản cải tiến phủ kín 100% hai chuẩn ISM](figs/fig04_so_sanh_S11.png){width=14.6}

![Giản đồ bức xạ cực Co-pol vs Cross-pol (Realized Gain, dBi) tại 2.44 GHz và 5.80 GHz](figs/fig07_pattern_copol_xpol.png){width=11.8}

![Phân tích dung sai εᵣ của FR-4 và đối chứng nâng cấp Rogers RO4003C](figs/fig08_tolerance_er_va_RO4003C.png){width=14.6}
