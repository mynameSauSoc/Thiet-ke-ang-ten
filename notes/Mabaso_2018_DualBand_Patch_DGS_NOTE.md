# 📡 GHI CHÚ PHÂN TÍCH BÀI BÁO ĂNG-TEN (Ghi chú 2 chiều)

> **Cách dùng:** Cột trái = *bài báo nói gì* (khách quan, có nhãn nguồn). Cột phải = *bạn nghĩ gì* (phản biện, kinh nghiệm mô phỏng, câu hỏi).
> Nhãn nguồn: `[P tr.N / Fig.X / Table N / Eq.N]` · `[TÍNH]` · `[ĐỌC ĐỒ THỊ ≈]` · `[SUY LUẬN]` · `[BÀI KHÔNG CHO]`

---

## 0. Thông tin chung

| Mục | Nội dung |
|---|---|
| Tiêu đề | A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications `[P tr.1]` |
| Tác giả / Năm | M. Mabaso và P. Kumar (University of KwaZulu-Natal, South Africa) / Tháng 9/2018 `[P tr.1]` |
| Tạp chí / Hội nghị | *International Journal of Microwave and Optical Technology (IJMOT)*, Vol. 13, No. 5, pp. 393–400 `[P tr.1–8]` |
| DOI / File | `IJMOT-2018-4-1537` · [A Dual Band Patch Antenna for Bluetooth and Wireless.pdf](file:///D:/Thiết%20kế%20ăng%20ten/A%20Dual%20Band%20Patch%20Antenna%20for%20Bluetooth%20and%20Wireless.pdf) |
| Loại ăng-ten | Microstrip Rectangular Patch Antenna (thực tế là patch vuông $25 \times 25\text{ mm}$) + Defected Ground Structure (DGS: 2 khe chữ nhật + 1 khe elip) + Coaxial Probe Feed `[P tr.1–3, Fig.1, Table 1]` |
| Phân cực | Phân cực tuyến tính — Linear Polarization (LP) `[SUY LUẬN từ cấu trúc đối xứng & không báo cáo AR; bài không ghi rõ]` |
| Ứng dụng | Bluetooth (2.4 GHz) và WLAN (5.8 GHz) `[P tr.1]` |
| Ngày đọc | 21/12/2026 |
| Trạng thái module | ☑ M1 ☐ M2 ☐ M3 ☐ M4 ☐ M5 |

---

## 1. Bản đồ tổng quan (Module 1)

**Tóm tắt 4 dòng**
1. *Vấn đề cũ:* Các thiết bị di động cần chạy nhiều chuẩn không dây (Bluetooth, WLAN...) nhưng dùng nhiều ăng-ten rời sẽ làm tăng kích thước, chi phí, độ phức tạp và gây tương hỗ (coupling) làm giảm hiệu năng; trong khi các cách chỉnh sửa ăng-ten đơn băng trước đó (nhiều lớp stacked patch, chốt nối đất shorting pin chỉ đạt tỷ số tần số ~1.5:1...) khó đáp ứng tốt hoặc phức tạp `[P tr.1]`.
2. *Giải pháp mới:* Dùng một ăng-ten vi dải patch hình vuông ($25 \times 25\text{ mm}$) tiếp điện bằng đầu dò đồng trục (coaxial probe) trên đế FR-4 giá rẻ, kết hợp khoét **Defected Ground Structure (DGS)** dưới mặt phẳng đất gồm 2 khe chữ nhật (Slot A, Slot B) để tạo cộng hưởng băng kép và 1 khe elip (Slot C) để mở rộng băng thông `[P tr.1–2, Fig.1]`.
3. *Kết quả chính:*
   - Tần số cộng hưởng mô phỏng: $f_1 = 2.3647\text{ GHz}$ ($S_{11} = -25.06\text{ dB}$) và $f_2 = 5.8806\text{ GHz}$ ($S_{11} = -19.17\text{ dB}$) `[P tr.4]` (tỷ số tần số $\approx 2.49:1$ `[TÍNH]`).
   - Băng thông trở kháng ($|S_{11}| < -10\text{ dB}$): băng 1 = $82.93\text{ MHz}$ ($2.3236\text{–}2.4065\text{ GHz}$, **FBW = 3.51%** `[TÍNH]`); băng 2 = $162.12\text{ MHz}$ ($5.7995\text{–}5.9616\text{ GHz}$, **FBW = 2.76%** `[TÍNH]`) `[P tr.4–5]`.
   - Độ lợi đỉnh (Max. Gain) & Định hướng đỉnh (Max. Directivity): băng 2.4 GHz là $4.3\text{ dB}$ / $5.1\text{ dBi}$; băng 5.8 GHz đạt đỉnh $7.398\text{ dB}$ / $7.923\text{ dBi}$ `[P tr.1, tr.5, tr.7 Table 4]`.
   - Hiệu suất bức xạ / tổng tối đa (mô phỏng): $\eta_{\text{rad}} = 88.90\%$ (5.8 GHz) và $\eta_{\text{total}} = 87.99\%$ (5.9 GHz) `[P tr.6, Table 3]`.
   - Kích thước vật lý & kích thước điện (tại $f_1 = 2.3647\text{ GHz}$, $\lambda_0 = 126.78\text{ mm}$ `[TÍNH]`):
     - Toàn mạch (Ground/Substrate): $50 \times 50 \times 1.5\text{ mm}$ = **$0.394\lambda_0 \times 0.394\lambda_0 \times 0.012\lambda_0$** ($ka = 1.753$) `[TÍNH]`.
     - Mặt patch: $25 \times 25\text{ mm}$ = **$0.197\lambda_0 \times 0.197\lambda_0$** `[TÍNH]`.
4. *Giá trị ứng dụng:* Phục vụ thiết bị không dây nhỏ gọn, giá rẻ cho hai băng ISM phổ biến: Bluetooth (2.4 GHz) và WLAN (5.8 GHz) `[P tr.1–2]`.

**Xương sống lập luận:** Khoét 2 khe chữ nhật (Slot A, B) + 1 khe elip (Slot C) dưới mặt đất (DGS) của patch vuông $25 \times 25\text{ mm}$ → tạo hiệu ứng sóng chậm & mạch cộng hưởng $RLC$ song song nối tiếp trên đường truyền → vừa hạ tần số cộng hưởng xuống 2.4 GHz (nhỏ gọn hóa patch) vừa kích hoạt thêm băng 5.8 GHz và mở rộng băng thông → chứng minh bằng $S_{11}$ mô phỏng & đo đạc (Fig. 4), giản đồ bức xạ (Fig. 5–6), Gain/Directivity (Fig. 7) và bảng so sánh (Table 4).

**Từ khóa kỹ thuật (đầu vào Module 2):**
- *Cấu trúc:* Microstrip patch antenna, Coaxial probe feed, FR-4 substrate, Defected Ground Structure (DGS), Rectangular strip slot, Elliptical slot, RP-SMA connector.
- *Hiện tượng vật lý:* Dual-band resonance (cộng hưởng băng kép), Fringing fields (trường rìa), Effective dielectric constant ($\varepsilon_{\text{reff}}$), Slow-wave effect (hiệu ứng sóng chậm), Equivalent RLC circuit, Harmonics (hài bậc cao).
- *Chỉ số hiệu năng:* Return loss ($S_{11}$), Impedance bandwidth (IMBW), Gain vs. Directivity, Radiation efficiency vs. Total efficiency, 3-dB beamwidth, Side lobe level (SLL), E-plane / H-plane radiation pattern.
- *Đo đạc:* Fabrication tolerance (sai số gia công), Drilling bit diameter (đường kính mũi khoan SMA), Dielectric & connector loss.

---

## 2. Ghi chú 2 chiều theo từng mục bài báo

| 📘 TÓM TẮT KỸ THUẬT (bài báo nói gì) | 🧠 PHẢN BIỆN & KINH NGHIỆM MÔ PHỎNG (tôi nghĩ gì) |
|---|---|
| **Introduction** `[P tr.1–2]` — Nêu ưu điểm patch, nhu cầu đa băng, nhược điểm dùng nhiều ăng-ten (coupling, kích thước), điểm qua các kỹ thuật băng kép và giới thiệu DGS. | Khá ngắn gọn; nhiều trích dẫn tự dẫn của tác giả P. Kumar (`[3,5,7,8,11]`). Chưa nêu rõ tại sao chọn tổ hợp đúng 2 khe chữ nhật + 1 khe elip. |
| **II. The Proposed Design** `[P tr.2–4]` — Đế FR-4 ($\varepsilon_r=4.4, h=1.5\text{ mm}$), ground $50\times 50\text{ mm}$, patch $25\times 25\text{ mm}$, probe tại $(-1, 6.5)\text{ mm}$, 3 khe DGS (A, B, C). Đưa 5 công thức Transmission Line Model (Eq. 1–5) và mạch tương đương DGS (Fig. 2). | ⚠️ **Cảnh báo tái dựng (Module 3):** Bài cho kích thước khe ($20\times 3\text{ mm}$ và elip $5\times 3\text{ mm}$) nhưng **KHÔNG cho tọa độ chính xác vị trí 3 khe Slot A, B, C** và không ghi $\tan\delta$ của FR-4! |
| **Operating principle / Design evolution** | ❌ **Thiếu hẳn mục Design Evolution và Parametric Study** (dù Kết luận có nhắc đã làm parametric analysis). Không có đồ thị so sánh khi có/không có Slot A, B, C và không có hình phân bố dòng bề mặt. |
| **III. Results and Discussion** `[P tr.4–7]` — $S_{11}$ mô phỏng vs đo (Fig. 4), giản đồ E/H tại 2.4 & 5.8 GHz (Fig. 5–6, Table 2), Gain/Directivity (Fig. 7), hiệu suất (Table 3). | ⚠️ **Soi kỹ Fig. 4:** Băng 2.4 GHz mô phỏng chỉ phủ đến $2.4065\text{ GHz}$ (trong khi chuẩn Bluetooth là $2.400\text{–}2.4835\text{ GHz}$!). Băng 5.8 GHz đường đo bị tụt mạnh xuống ~5.48 GHz `[ĐỌC ĐỒ THỊ ≈]` — lệch hơn 300 MHz nhưng tác giả gọi là "little shift". |
| **Comparison Table (Table 4)** `[P tr.7]` — So sánh Patch area, Fabrication, tần số, Gain, Directivity với 8 bài `[7,14,17–22]`. | ⚠️ Bảng chỉ so diện tích **Patch** ($25\times 25\text{ mm}$) chứ không so tổng diện tích Ground ($50\times 50\text{ mm}$), chưa quy đổi theo $\lambda_0$, và không có cột Băng thông (BW). |
| **IV. Conclusion** `[P tr.7]` — Khẳng định đạt mục tiêu Bluetooth/WLAN, đề xuất hướng tương lai là ăng-ten tái cấu hình tần số (frequency reconfigurable). | Kết luận hơi lạc quan so với độ lệch đo đạc thực tế ở Fig. 4; sẽ mổ xẻ sâu ở Module 4. |

---

## 3. Khái niệm đã học (Module 2)
*(Chưa thực hiện — chờ qua cổng kiểm tra Module 1)*

## 4. Simulation Blueprint (Module 3)
*(Chưa thực hiện)*

## 5. Phản biện (Module 4)
*(Chưa thực hiện)*

## 6. Ngân hàng câu tiếng Anh (Module 5)
*(Chưa thực hiện)*
