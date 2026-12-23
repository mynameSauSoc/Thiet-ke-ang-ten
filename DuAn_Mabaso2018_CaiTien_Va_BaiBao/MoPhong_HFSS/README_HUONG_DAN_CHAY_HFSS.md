# HƯỚNG DẪN MỞ VÀ CHẠY MÔ PHỎNG HFSS 2020 R1 — BẢN CẢI TIẾN (BẢN CẢI TIẾN)

Dự án này chứa mô hình **ăng-ten patch băng kép cấu trúc DGS cải tiến** (phủ kín 100% chuẩn Bluetooth `2.400–2.4835 GHz` và WLAN `5.725–5.875 GHz`, dùng đế FR-4 thương mại dày `1.6 mm`, sạch hài giả trong dải chặn `2.6–5.6 GHz`), đã được giải hội tụ thật trên **ANSYS Electronics Desktop / HFSS 2020 R1 (`AnsysEM 20.1`)**.

## 1. Danh mục file trong thư mục `MoPhong_CaiTien_HFSS/`
- `Mabaso2018_Improved.aedt`: File dự án HFSS 2020 R1 đã dựng sẵn hình học tham số hóa, vật liệu, biên `Finite Conductivity`, cổng `Wave Port`, Radiation Box `AirBox` và thiết lập hội tụ/quét tần.
- `mabaso2018_improved_hfss2020r1.py`: Script IronPython 2.7 gốc dùng để tái tạo tự động toàn bộ dự án từ con số 0 (thuần ASCII, không dùng `pyaedt`).
- Các file dữ liệu CSV xuất trực tiếp từ HFSS:
  - `S11_dB.csv`, `Smith_S11.csv`, `Zin_ReIm.csv` (`re(Z(1,1))`, `im(Z(1,1))`)
  - `AntParams_Low.csv`, `AntParams_High.csv` (`RadiationEfficiency`, `PeakDirectivity`, `PeakGain`, `PeakRealizedGain`, `AcceptedPower`, `RadiatedPower`)
  - `Bore_Low.csv`, `Bore_High.csv` (bức xạ hướng thẳng góc `θ = 0°, φ = 0°`)
  - `Pattern_Low.csv` (`2.44 GHz`), `Pattern_High.csv` (`5.80 GHz`) gồm cả `GainTotal`, `RealizedGainTotal`, **`RealizedGainPhi` và `RealizedGainTheta`** (để vẽ Co-pol vs Cross-pol)
  - `Gain3D_Low.csv`, `Gain3D_High.csv` (khảo sát góc cực đại 3D $(\theta_{\max}, \phi_{\max})$ trên `Sphere_3D`)
- Nhật ký hội tụ & tài nguyên: `conv.txt`, `mesh.txt`, `profile.txt`.
- Đối chứng vật liệu & nghiên cứu tham số (`studies_va_RO4003C/` — đúng 16 file hiện hữu):
  - *Design Evolution*: `Evo_Ant1_Plain_S11.csv` (patch trơn), `Evo_Ant2_SlotAB_S11.csv` (`+Slot A, B`)
  - *Parametric Sweep*: quét `Y_slotB` (`Param_YB_m54_S11.csv`, `Param_YB_m58_S11.csv`, `Param_YB_m59_S11.csv`, `Param_YB_m64_S11.csv`) và quét `Lp = Wp` (`Param_Lp_225_S11.csv`, `Param_Lp_245_S11.csv`)
  - *Dung sai `εr`*: `Tol_er43_S11.csv` (`εr = 4.3`), `Tol_er45_S11.csv` (`εr = 4.5`)
  - *Đối chứng cao tần `Rogers RO4003C`* (`εr = 3.55, tan δ = 0.0027, H = 1.524 mm`): `RO_Lp262_S11.csv` (mẫu chốt `Lp = 26.2 mm`), `RO_Lp268_S11.csv` (mẫu dò thứ hai `Lp = 26.8 mm`, `f₁ = 2.400 / f₂ = 5.710 GHz`), `AntParams_RO_244.csv`, `AntParams_RO_584.csv`, `Mabaso2018_RO4003C_2pt.aedt`, `ro4003c_full_2pt.py`.

## 2. Cách 1 — Mở xem nhanh file `.aedt` đã giải (khuyên dùng)
1. Mở **ANSYS Electronics Desktop 2020 R1** (hoặc phiên bản mới hơn).
2. Chọn **`File → Open...`** → trỏ tới `Mabaso2018_Improved.aedt`.
3. Ở cây dự án bên trái (`Project Manager`), mở rộng **`Mabaso2018_Improved_improved`**:
   - Xem mô hình 3D, `Boundaries` (`Cond_Metals`, `Rad1`), `Excitations` (`P1`).
   - Mở rộng **`Results`** để xem trực tiếp đồ thị `S11_dB`, `Smith_S11`, `Zin_ReIm`, `Pattern_Low`, `Pattern_High` và bảng `AntParams`.

## 3. Cách 2 — Chạy lại từ Script IronPython 2.7
1. Mở **ANSYS Electronics Desktop 2020 R1**.
2. Kiểm tra đường dẫn `WORK_DIR` ở đầu file `mabaso2018_improved_hfss2020r1.py` (mặc định `D:/HFSS_Sim/Mabaso2018/improved`, sửa nếu đặt ở ổ đĩa khác — **lưu ý không dùng dấu tiếng Việt hay dấu cách trong đường dẫn!**).
3. Nếu **chỉ muốn kiểm tra hình học 3D (Visual Check)** mà không chạy mô phỏng tốn thời gian: đổi `RUN_SIMULATION = True` thành **`RUN_SIMULATION = False`**.
4. Vào menu **`Tools → Run Script...`**, chọn `mabaso2018_improved_hfss2020r1.py` → nhấn **Open**.
5. Hoặc chạy ẩn qua dòng lệnh (Windows CMD / PowerShell):
   ```powershell
   & "C:\Program Files\AnsysEM\AnsysEM20.1\Win64\ansysedt.exe" -iconic -logfile hfss_run.log -RunScriptAndExit "D:\HFSS_Sim\Mabaso2018\improved\mabaso2018_improved_hfss2020r1.py"
   ```

## 4. Yêu cầu cấu hình máy tính
- Phần mềm: ANSYS Electronics Desktop / HFSS 2020 R1 trở lên.
- RAM tối thiểu: **8 GB** (thiết kế tối ưu hóa với biên đồng 2D `Finite Conductivity`, `BasisOrder = 1`; đỉnh bộ nhớ thực đo từ `profile.txt`: **Adaptive Meshing `1.121 GB`**, **Sweep `3.563 GB`** — an toàn `< 3.6 GB RAM` cho máy 8 GB).
- Thời gian giải toàn bộ (`Adaptive + Interpolating + 2 Discrete Sweeps`): khoảng **5–7 phút** tùy CPU.
