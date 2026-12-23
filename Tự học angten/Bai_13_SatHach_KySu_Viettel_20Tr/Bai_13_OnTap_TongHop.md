# BÀI 13 — ÔN TẬP TỔNG HỢP TRƯỚC GIỜ G
## ★ Kỳ Sát Hạch Tốt Nghiệp Kỹ Sư Anten & Truyền Sóng — Chuẩn Tập Đoàn Viettel (20 Triệu/Tháng) ★

> **Chặng cuối cùng của hành trình từ con số 0 đến Kỹ sư RF/Anten thực chiến!**
> Trước khi bước vào **90 phút Sát hạch Tốt nghiệp** (`De_Sat_Hach_Viettel_20Tr.md`, thang **`10.0/10.0`**), hãy dành 15–20 phút nhìn lại toàn bộ bức tranh 12 bài học qua 2 tấm áp-phích phòng Lab dưới đây.

---

## 1. Áp-phích #1 — Bản đồ Tổng hợp Công thức Vàng 12 Bài học

![Bản đồ Tổng hợp Công thức Vàng 12 Bài học Anten và Truyền sóng](./images/fig01_ban_do_tong_hop_cong_thuc_12_bai.png)

**Cách dùng áp-phích hiệu quả trước giờ thi:**
- Đừng học vẹt từng công thức rời rạc — hãy đọc theo **3 dải ngang**:
  - **Hàng 1 (Bài 01–04):** *"Năng lượng sóng đi từ nguồn vào ăng-ten và phóng ra ngoài như thế nào?"* → `Γ, S₁₁, e_cd, e_r, e₀` → `D, G, R_ff` → `AR, XPD, PLF, Friis, Radar R⁴` → `Đồ thị Smith & L-match / Open-Stub`.
  - **Hàng 2 (Bài 05–08):** *"Dựng hình ăng-ten thật và đưa sóng vượt hàng chục km ra thực địa"* → `Dipole / Monopole / Ảnh PEC vs AMC` → `Mảng pha, d_max, β, TTD` → `7 họ ăng-ten (Patch, Helical, Yagi, Horn WR-90, IFA, Liang 2015)` → `Fresnel 60%, h_lồi, Vedenski, Faraday CP`.
  - **Hàng 3 (Bài 09–12):** *"Từ file mô phỏng đến bo mạch thật trên bàn VNA và hệ thống 5G/Radar công nghiệp"* → `HFSS 2020 R1 & IronPython` → `PCB RF Altium, CPWG, Direct Connect, tránh ENIG, Thru Line` → `VNA SOLT, Port Extension, Gain S₂₁, Dummy Load Q_L, IFBW` → `Friis NF, S_min, EIRP mảng chủ động, ECC_S,max & TARC`.

---

## 2. Áp-phích #2 — Quy trình Khép kín 7 Giai đoạn & 10 Cái Bẫy Chết Người

![Quy trình Khép kín 7 Giai đoạn Kỹ sư Anten và RF Viettel 20 Triệu kèm 10 cái bẫy chết người](./images/fig02_quy_trinh_khep_kin_ky_su_viettel_20tr.png)

---

## 3. Bản đồ Liên kết Logic Giữa 12 Bài Học

```
[TẦNG 1: VẬT LÝ & NỀN TẢNG — Bài 01 → 04]
   Dòng điện xoay chiều & Trở kháng Z_A (Bài 01)
        ↓  Bức xạ không gian 3D & Vùng trường xa 2D²/λ₀
   Đồ thị bức xạ D, G, HPBW, dBi ↔ dBd (Bài 02)
        ↓  Hướng quay vector điện trường & Cân bằng công suất
   Phân cực AR/XPD/PLF, Khẩu độ A_em, Friis & Radar R⁴ (Bài 03)
        ↓  Đưa năng lượng từ nguồn 50 Ω vào tải phức Z_A ít hao nhất
   Đồ thị Smith, L-match, λ/4 & Open-Stub > 5 GHz (Bài 04)

[TẦNG 2: CẤU TRÚC ANTEN, MẢNG & TRUYỀN SÓNG — Bài 05 → 08]
   Dipole λ/2, Monopole λ/4, Lý thuyết Ảnh PEC vs AMC (Bài 05)
        ↓  Ghép nhiều phần tử để lái chùm tia điện tử
   Mảng pha AESA: d_max, β, Scan Loss, TTD vs Beam Squint (Bài 06)
        ↓  Chọn đúng họ ăng-ten cho đúng bài toán thực tế
   Patch RO4003, Helical, Yagi, Horn WR-90, IFA, Liang 2015 (Bài 07)
        ↓  Phát sóng thật ngoài trời & xuyên khí quyển/điện ly
   Fresnel r₁ (60%), h_lồi (k=4/3), Vedenski 2-tia, Faraday (Bài 08)

[TẦNG 3: KỸ SƯ THỰC CHIẾN TỪ FILE ĐẾN ĐO ĐẠC — Bài 09 → 11]
   Mô phỏng 3D HFSS 2020 R1 + IronPython + Symmetry + 2D Finite Cond (Bài 09)
        ↓  Xuất DXF 1:1 đưa sang thiết kế mạch in RF
   Altium PCB RF, Panel 100×100 mm, CPWG, Direct Connect, Thru Line (Bài 10)
        ↓  Đặt xưởng, hàn SMA/0402, mang lên bàn đo kiểm chứng
   VNA SOLT, Port Extension (Δt 1 chiều), S₂₁ Gain, Dummy Load Q_L (Bài 11)

[TẦNG 4: HỆ THỐNG CÔNG NGHIỆP & PHỎNG VẤN VIETTEL — Bài 12]
   5G Massive MIMO (64T64R) / Radar AESA / Vệ tinh
   Friis NF → S_min | EIRP mảng chủ động (20log₁₀N) | ECC_S,max & TARC
   CV 1 trang + Portfolio 5 trang + Phản xạ phỏng vấn STAR-RF
        ↓
   ★ BÀI 13: SÁT HẠCH TỐT NGHIỆP 10.0/10.0 ★
```

---

## 4. Checklist 10 Điểm Tự Rà Trước Khi Mở Đề Thi

Hãy đọc lướt và tự gật đầu khi đã chắc chắn nắm vững từng mục:

- [ ] **Bài 01:** Phân biệt rạch ròi `e_cd` vs `e_r` vs `e₀`, và hiểu tại sao phối hợp liên hợp đạt truyền công suất tối đa nhưng hiệu suất nguồn chỉ `50%` còn `e_r = 100%`.
- [ ] **Bài 02–03:** Thuộc nằm lòng `R_ff = 2D²/λ₀`, quy tắc đảo chiều `RHCP ↔ LHCP` khi phản xạ 1 lần trên mặt dẫn / hạt mưa tròn, và `PLF` giữa `CP ↔ LP`.
- [ ] **Bài 04:** Nắm vững la bàn 4 hướng trên đồ thị Smith (`z` dùng vòng `r` khi nối tiếp; `y` dùng vòng `g` khi song song) và luôn kiểm tra lại `Z_in` ngược về `50 + j0 Ω`.
- [ ] **Bài 05:** Dùng Lý thuyết Ảnh giải thích nhanh `PEC (−180°)` vs `AMC/EBG (0°)` và cách triệt dòng vỏ cáp đồng trục (`Common-Mode Shield Current`) khi đo Monopole PCB nhỏ.
- [ ] **Bài 06:** Thuộc `d_max = λ₀/(1 + sin|θ_max|)` tại `f_max`, dấu âm của `β = −k·d·sinθ₀`, `Scan Loss`, và phân biệt `Phase Shifter (Beam Squint)` vs `True Time Delay (TTD)`.
- [ ] **Bài 07:** Nhớ trình tự tính Patch theo Balanis (`W → ε_reff → ΔL → L_eff → L`), luôn kiểm tra `1 < ε_reff < ε_r`, và tính đúng tần số cắt `TE₁₀` của ống dẫn sóng chữ nhật.
- [ ] **Bài 08:** Đổi đơn vị cẩn thận giữa `km`, `m`, `mm` khi tính `r₁`, `0.6·r₁` và độ lồi Trái Đất `h_lồi` (`k = 4/3`, `R_E = 6371 km`).
- [ ] **Bài 09–10:** Phân biệt `GainTotal` vs `RealizedGainTotal`, lý do cấm `Solve Inside` trên đồng `35 µm`, tính `ε_reff` từ độ trượt pha `Thru Line`, và quy tắc `ENIG` + `Thermal Relief` trên mạch `> 5 GHz`.
- [ ] **Bài 11–12:** Công thức đo Gain 2-ăng-ten `S₂₁`, bẫy `Dummy Load` (`R_loss = ωL/Q_L`), quy tắc `IFBW`, chuỗi nhiễu Friis `F_tot` → `S_min`, `EIRP` mảng chủ động (`20log₁₀N`), và cận trên `ECC_S,max`.

---

## 5. Quy Chế Làm Bài Sát Hạch Tốt Nghiệp

| Hạng mục | Quy định |
| :--- | :--- |
| **Tên đề thi** | [`De_Sat_Hach_Viettel_20Tr.md`](./De_Sat_Hach_Viettel_20Tr.md) |
| **Cấu trúc & Thang điểm** | **10 câu tự luận tổng hợp** × `1.0 điểm/câu` = **`10.0 điểm`** |
| **Thời gian làm bài** | **90 phút** *(trung bình ~9 phút/câu — nên chừa 10 phút cuối soát đơn vị & dấu)* |
| **Chuẩn tốt nghiệp Viettel 20Tr** | Đạt tối thiểu **`8.5 / 10.0`** để cấp chứng chỉ; mục tiêu xuất sắc **`10.0 / 10.0`** |
| **Dụng cụ được phép** | Máy tính bỏ túi khoa học *(không tra cứu lời giải, không xem lại giáo trình trong lúc làm)* |
| **Nguyên tắc chấm điểm** | Chấm chặt từng **công thức chuẩn**, **bước thay số**, **đơn vị**, **ý nghĩa vật lý** và **giới hạn áp dụng**. Bỏ đơn vị hoặc nhầm dấu âm/dương đều bị trừ điểm. |

> **Lời khuyên của Giáo sư trước giờ G:**
> Kỹ sư Viettel **không chấm người thuộc vẹt**, họ chấm người **hiểu bản chất vật lý, biết tự kiểm lỗi đơn vị và không sập bẫy thực chiến**! Hãy hít thở sâu, mở [`De_Sat_Hach_Viettel_20Tr.md`](./De_Sat_Hach_Viettel_20Tr.md) và chinh phục cột mốc cuối cùng của khóa học!
