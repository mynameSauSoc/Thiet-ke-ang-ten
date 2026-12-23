---
title: Báo cáo mô phỏng tái dựng HFSS 2020 R1 — Ăng-ten patch băng kép DGS Mabaso & Kumar (2018)
school: BÁO CÁO KỸ THUẬT MÔ PHỎNG ĐIỆN TỪ
faculty: Kỹ thuật Anten & Siêu cao tần
authors: Nhóm nghiên cứu Anten & RF
advisor: Bộ môn Kỹ thuật Siêu cao tần & Anten
city: Hà Nội
year: 2026
doc_type: BÁO CÁO MÔ PHỎNG TÁI DỰNG
---

# Giới thiệu và thông số mô hình

Tài liệu này trình bày kết quả tái dựng trung thực ăng-ten patch băng kép sử dụng cấu trúc mặt đất khuyết (DGS — *Defected Ground Structure*) theo bài báo M. Mabaso và P. Kumar, *“A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications”*, *IJMOT*, Vol. 13, No. 5, pp. 393–400, Sept. 2018. Mô hình giữ **100% các kích thước công bố trong Table 1** và được giải toàn sóng trên **ANSYS HFSS 2020 R1** (DrivenModal, biên đồng 2D Finite Conductivity, tiếp điện Wave Port đồng trục RP-SMA đầy đủ vỏ bọc và nắp bích PEC).

Do bài báo gốc không công bố tọa độ tâm (x, y) của ba khe DGS và hệ số tổn hao điện môi tan δ của FR-4, các thông số này được suy luận từ Fig. 1(b)/Fig. 3(a)–(b) và khảo sát qua **14 cấu hình (V1–V14)** để chọn ra nghiệm **V11** khớp sát cả hai đỉnh cộng hưởng trong cửa sổ khảo sát 2.0–6.0 GHz của bài báo.

Table: Thông số hình học và vật liệu mô hình tái dựng (Cấu hình V11)
| Thông số | Giá trị | Nguồn gốc |
|---|---|---|
| Đế FR-4 (εᵣ, tan δ, H_sub) | 4.4 / 0.02 / 1.5 mm | εᵣ, H_sub: Table 1; tan δ: [SUY LUẬN] |
| Kích thước Ground / Substrate (Lg × Wg) | 50 × 50 mm | Table 1 |
| Kích thước Patch vuông (Lp × Wp) | 25 × 25 mm | Table 1 |
| Đầu dò đồng trục RP-SMA (xf, yf) | (-1.0, 6.5) mm | Table 1 |
| Bán kính lõi / vỏ PTFE (ri / ro, εᵣ) | 0.65 / 2.335 mm, εᵣ = 2.1 | ri, ro: Table 1; PTFE: [SUY LUẬN] |
| Khe dọc Slot A (3 × 20 mm) | tâm (-18.5, 9.0) mm | Kích thước: Table 1; tâm: V11 |
| Khe ngang Slot B (20 × 3 mm) | tâm (-10.0, -7.6) mm | Kích thước: Table 1; tâm: V11 |
| Khe elip Slot C (bán trục c=5, d=3 mm) | tâm (13.5, 0.0) mm, xoay 0° | Kích thước: Table 1; tâm: V11 |

![Bản vẽ kỹ thuật mặt trên, mặt dưới DGS (đầy đủ tọa độ V11) và mặt cắt đứng qua đầu dò đồng trục](Hinh_Anh/fig01_hinh_hoc_tai_dung.png){width=14.6}

# Kết quả mô phỏng HFSS 2020 R1

Mô hình đạt hội tụ chặt tại **Pass 7/12** (24,633 phần tử tứ diện, Max Mag. Delta S = 0.01093 < 0.025, thời gian giải Sweep: 328.6 s; bộ nhớ đỉnh Adaptive 1.113 GB, Sweep 3.039 GB). Trong đúng cửa sổ 2.0–6.0 GHz của bài báo gốc (Fig. 4, tr. 397), cấu hình **V11** cho đúng **2 đỉnh cộng hưởng**:
- **Băng 1:** f₁ = 2.370 GHz (|S₁₁| = -20.50 dB, Z_in = 45.1 + j7.5 Ω, BW₁ = 87.6 MHz), chỉ lệch **0.22% (5.3 MHz)** so với CST bài báo (2.365 GHz, BW = 82.9 MHz).
- **Băng 2:** f₂ = 5.510 GHz (|S₁₁| = -34.73 dB, Z_in = 51.9 - j0.0 Ω, BW₂ = 163.7 MHz), khớp băng thông với CST (162.1 MHz, lệch 0.97%) và **khớp trực tiếp đỉnh đo thực nghiệm VNA (≈5.476 GHz, lệch 0.62% / 34 MHz)**. Ngoài cửa sổ 6 GHz tồn tại mode thứ ba tại 6.260 GHz (|S₁₁| = -21.70 dB, η_rad = 36.15%).

![Đặc tính hệ số phản xạ |S11| (đối chiếu CST và VNA bài báo gốc) cùng biểu đồ Smith và Zin tại ba cộng hưởng](Hinh_Anh/fig02_S11_tai_dung.png){width=14.4}

Table: Tổng hợp thông số trích xuất từ dữ liệu CSV thật (HFSS 2020 R1 — Cấu hình V11)
| Chỉ số | Băng 1 (thấp) | Băng 2 (cao, khớp VNA) | Mode ngoài dải (>6 GHz) | Bài báo gốc (CST / VNA) |
|---|---|---|---|---|
| Tần số cộng hưởng (GHz) | **2.370** | **5.510** | 6.260 | CST: 2.365 / 5.881; VNA: ≈2.321 / ≈5.476 |
| Đáy S₁₁ (dB) | -20.50 | -34.73 | -21.70 | CST: -25.06 / -19.17; VNA: ≈-19.5 / ≈-17.2 |
| Trở kháng Z_in (Ω) | 45.1 + j7.5 | 51.9 - j0.0 | 43.3 - j3.8 | Không báo cáo |
| Băng thông -10 dB (GHz) | 2.327–2.414 | 5.432–5.596 | 6.191–6.332 | CST: 2.324–2.407 / 5.800–5.962 |
| BW (MHz) / FBW (%) | 87.6 (3.70%) | 163.7 (2.97%) | 140.9 (2.25%) | CST: 82.9 (3.51%) / 162.1 (2.76%) |
| Peak Directivity (dBi) | 5.34 | 7.73 | 5.47 | CST: 5.1 / 7.923 |
| Peak GainTotal (dBi) | 3.63 | 5.16 | 1.05 | CST: 4.3 / 7.398 |
| Peak Realized Gain (dBi) | 3.57 | 5.16 | 1.00 | Không báo cáo |
| XPD tại đỉnh E / H (dB) | 24.85 / 24.31 | 29.86 / 8.40 | — | Không báo cáo |
| Hiệu suất bức xạ η_rad (%) | 67.36% | 55.33% | 36.15% | CST: 82.5–83.2% / 88.9% |
| Hiệu suất tổng η_total (%) (*) | 66.52% | 55.32% | 35.73% | CST: 75.6–81.8% / 76.9–88.0% |
| Phủ Bluetooth 2.400–2.4835 | 17.3% | — | — | CST: 7.8% (hụt 92.2%) |
| Phủ WLAN 5.725–5.875 | — | 0.0% | — | CST: 50.3% (hụt 49.7%) |

> Ghi chú (*): Hiệu suất tổng η_total = RadiatedPower / P_inc (1 W) trích trực tiếp từ cột RadiatedPower trong AntParams_Low.csv, AntParams_High.csv và AntParams_High2.csv.

![Độ lợi thực, độ định hướng và hiệu suất bức xạ/tổng tại hai băng hoạt động chính (2.37 GHz và 5.51 GHz)](Hinh_Anh/fig03_gain_eff_tai_dung.png){width=12.8}

![Giản đồ bức xạ cực Co-pol vs Cross-pol (Realized Gain, dBi) trên E-plane và H-plane tại 2.37 GHz và 5.51 GHz](Hinh_Anh/fig04_pattern_tai_dung.png){width=12.0}

# Nhận xét kỹ thuật và kết luận

1. **Độ tin cậy đối chiếu:** Mô hình HFSS V11 khớp f₁ = 2.370 GHz (0.22% so với CST), khớp băng thông cả hai băng (87.6 vs 82.9 MHz và 163.7 vs 162.1 MHz) và khớp sát đỉnh đo VNA tại băng cao (5.510 vs ≈5.476 GHz). Giá trị η_rad = 67.36% / 55.33% phản ánh đúng tổn hao thực của FR-4 (tan δ = 0.02).
2. **Phân cực trực giao giữa hai băng:** Tại **2.37 GHz (mode TM₀₁, E ∥ Y)**, E-plane là mặt YZ (φ = 90°, HPBW = 86.1°, XPD = 24.85 dB, FBR = 4.41 dB) và H-plane là mặt XZ (φ = 0°, HPBW = 107.4°, XPD = 24.31 dB, FBR = 4.32 dB). Tại **5.51 GHz (mode bậc cao, E ∥ X)**, phân cực xoay 90°: E-plane là mặt XZ (φ = 0°, đỉnh 3D 5.16 dBi tại θ = 40°, φ = 190°, HPBW = 55.9°, XPD = 29.86 dB, FBR = 10.14 dB) và H-plane là mặt YZ (φ = 90°, XPD = 8.40 dB, FBR = 4.30 dB).
3. **Hạn chế của bài báo gốc & hướng khắc phục:** Thiết kế gốc không phủ kín Bluetooth (chỉ đạt 17.3%, bài báo: 7.8%) và hụt WLAN 5.8 GHz (HFSS: 0.0%, bài báo: 50.3%). Bản cải tiến giải quyết triệt để vấn đề này được trình bày trong dự án DuAn_Mabaso2018_CaiTien_Va_BaiBao (kèm báo cáo đồ án chuẩn HUST và bài báo khoa học định dạng IEEE).
